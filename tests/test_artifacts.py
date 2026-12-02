"""Offline BI package regressions; no data rows, network, model execution or macros."""

from __future__ import annotations

import io
import json
from collections.abc import Iterator
from pathlib import Path
import posixpath
import subprocess
import unittest
import zipfile
from xml.etree.ElementTree import tostring

from defusedxml.ElementTree import fromstring

ROOT = Path(__file__).resolve().parents[1]
BASE = "7af91a7223f254d2db43299e00029ef3c5e3685f"
PBIX = "Dashboard .pbix"
PPTX = "Sales Report Presentation.pptx"
COUNT_CARD = "9c1ddbea02656a7c2cc9"
HOUR_CHART = "56d907f5d79e03b9badc"
BOOKMARK_SECTION = "998eeb55da11b2705d49"
CHANGED_SLIDES = {f"ppt/slides/slide{number}.xml" for number in range(4, 12)}
DRAWING_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def original_bytes(filename: str) -> bytes:
    """Read a pinned original Git blob without altering the checkout."""
    return subprocess.run(
        ["git", "show", f"{BASE}:{filename}"], cwd=ROOT, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
    ).stdout


def report_layout(package: zipfile.ZipFile) -> dict:
    """Decode the exposed visual definition without decoding the embedded data."""
    return json.loads(package.read("Report/Layout").decode("utf-16-le"))


def visual_map(layout: dict) -> dict:
    """Return existing visuals indexed by their stable IDs."""
    return {
        json.loads(visual["config"])["name"]: visual
        for section in layout["sections"] for visual in section["visualContainers"]
    }


def nodes(value: object) -> Iterator[dict]:
    """Visit nested JSON objects, including JSON-encoded visual command strings."""
    if isinstance(value, dict):
        yield value
        for item in value.values():
            yield from nodes(item)
    elif isinstance(value, list):
        for item in value:
            yield from nodes(item)
    elif isinstance(value, str) and value.startswith(("{", "[")):
        yield from nodes(json.loads(value))


class SalesArtifactTests(unittest.TestCase):
    """Integration tests for the actual report and presentation containers."""

    def test_original_and_current_packages_have_valid_crc_and_safe_xml(self) -> None:
        for filename in (PBIX, PPTX):
            for raw in (original_bytes(filename), (ROOT / filename).read_bytes()):
                with self.subTest(filename=filename), zipfile.ZipFile(io.BytesIO(raw)) as package:
                    self.assertIsNone(package.testzip())
                    self.assertEqual(len(package.namelist()), len(set(package.namelist())))
                    for name in package.namelist():
                        if name.endswith((".xml", ".rels")):
                            self.assertIsNotNone(fromstring(package.read(name)))

    def test_packages_preserve_all_members_and_untouched_payloads(self) -> None:
        for filename, allowed in ((PBIX, {"Report/Layout"}), (PPTX, CHANGED_SLIDES)):
            with zipfile.ZipFile(io.BytesIO(original_bytes(filename))) as original:
                with zipfile.ZipFile(ROOT / filename) as current:
                    self.assertEqual(current.namelist(), original.namelist())
                    for name in original.namelist():
                        if name not in allowed:
                            self.assertTrue(current.read(name) == original.read(name), f"Changed member: {name}")

    def test_no_clock_hour_aggregation_remains_in_any_query_representation(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            layout = report_layout(package)
        invalid = [node["Aggregation"]["Function"] for node in nodes(layout)
                   if node.get("Aggregation", {}).get("Expression", {}).get("Column", {}).get("Property") == "Hour"]

        self.assertEqual(invalid, [], "Clock-hour labels must be categories, never summed as effort")

    def test_repurposed_card_counts_nonblank_order_lines_not_distinct_orders(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visual = visual_map(report_layout(package))[COUNT_CARD]
        config = json.loads(visual["config"])
        select = config["singleVisual"]["prototypeQuery"]["Select"][0]

        self.assertEqual(select["Aggregation"]["Expression"]["Column"]["Property"], "Order ID")
        self.assertEqual(select["Aggregation"]["Function"], 5)
        self.assertEqual(select["Name"], "CountNonNull(Sales Data.Order ID)")
        title = config["singleVisual"]["vcObjects"]["title"][0]["properties"]["text"]
        self.assertEqual(title["expr"]["Literal"]["Value"], "'Order lines'")
        query = json.loads(visual["query"])["Commands"][0]["SemanticQueryDataShapeCommand"]["Query"]
        self.assertEqual(query["Select"][0], select)
        transformed = json.loads(visual["dataTransforms"])["selects"][0]
        self.assertEqual(transformed["expr"]["Aggregation"]["Function"], 5)
        self.assertEqual(transformed["expr"]["Aggregation"]["Expression"]["Column"]["Property"], "Order ID")

    def test_repurposed_chart_groups_revenue_by_unsummed_clock_hour(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visual = visual_map(report_layout(package))[HOUR_CHART]
        config = json.loads(visual["config"])
        select = config["singleVisual"]["prototypeQuery"]["Select"]

        self.assertEqual(select[0]["Aggregation"]["Expression"]["Column"]["Property"], "Sales")
        self.assertEqual(select[0]["Aggregation"]["Function"], 0)
        self.assertEqual(select[1]["Column"]["Property"], "Hour")
        self.assertNotIn("HierarchyLevel", select[1])
        self.assertEqual(config["singleVisual"]["projections"]["Category"][0]["queryRef"], "Sales Data.Hour")
        query = json.loads(visual["query"])["Commands"][0]["SemanticQueryDataShapeCommand"]["Query"]
        self.assertEqual(query["Select"], select)
        self.assertEqual(query["OrderBy"][0]["Expression"]["Column"]["Property"], "Hour")
        self.assertEqual(query["OrderBy"][0]["Direction"], 1)
        transformed = json.loads(visual["dataTransforms"])["selects"]
        self.assertEqual(transformed[1]["expr"]["Column"]["Property"], "Hour")
        self.assertEqual(transformed[1]["type"], {"category": None, "underlyingType": 260})
        self.assertNotIn("Date Hierarchy", json.dumps(visual))

    def test_hourly_revenue_keeps_decimal_revenue_not_integer_hour_metadata(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visual = visual_map(report_layout(package))[HOUR_CHART]
        metadata = json.loads(visual["dataTransforms"])

        self.assertEqual(metadata["selects"][0]["type"], {"category": None, "underlyingType": 259})
        self.assertEqual(metadata["queryMetadata"]["Select"][0]["Type"], 1)
        self.assertNotIn("format", metadata["selects"][0])
        self.assertNotIn("Format", metadata["queryMetadata"]["Select"][0])

    def test_saved_bookmark_cannot_restore_the_old_hour_sum_or_quarter_category(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            config = json.loads(report_layout(package)["config"])
        state = config["bookmarks"][3]["explorationState"]["sections"][BOOKMARK_SECTION]["visualContainers"][HOUR_CHART]

        self.assertEqual(state["filters"]["byExpr"][0]["expression"]["Aggregation"]["Expression"]["Column"]["Property"], "Sales")
        self.assertEqual(state["filters"]["byExpr"][1]["expression"]["Column"]["Property"], "Hour")
        self.assertEqual(state["singleVisual"]["activeProjections"]["Category"][0]["Column"]["Property"], "Hour")
        self.assertNotIn("HierarchyLevel", json.dumps(state))

    def test_no_unrelated_report_content_or_geometry_changes(self) -> None:
        with zipfile.ZipFile(io.BytesIO(original_bytes(PBIX))) as original:
            before = report_layout(original)
        with zipfile.ZipFile(ROOT / PBIX) as current:
            after = report_layout(current)
        before_visuals, after_visuals = visual_map(before), visual_map(after)
        self.assertEqual(set(after_visuals), set(before_visuals))
        for name in (COUNT_CARD, HOUR_CHART):
            old_config = json.loads(before_visuals[name]["config"])
            new_config = json.loads(after_visuals[name]["config"])
            self.assertEqual(old_config["layouts"], new_config["layouts"])
            for field in ("config", "query", "dataTransforms"):
                before_visuals[name][field] = after_visuals[name][field]
        old_bookmarks, new_bookmarks = json.loads(before["config"]), json.loads(after["config"])
        old_state = old_bookmarks["bookmarks"][3]["explorationState"]["sections"][BOOKMARK_SECTION]["visualContainers"]
        new_state = new_bookmarks["bookmarks"][3]["explorationState"]["sections"][BOOKMARK_SECTION]["visualContainers"]
        old_state[HOUR_CHART] = new_state[HOUR_CHART]
        self.assertTrue(old_bookmarks == new_bookmarks, "Unrelated bookmark state changed")
        before["config"] = after["config"]
        self.assertTrue(before == after, "Unrelated report content changed")

    def test_presentation_replaces_causal_claims_with_limits_and_validation(self) -> None:
        with zipfile.ZipFile(ROOT / PPTX) as package:
            text = " ".join(
                element.text or "" for name in sorted(CHANGED_SLIDES)
                for element in fromstring(package.read(name)).iter(f"{DRAWING_NS}t")
            )
        for unsupported in ("directly proportional", "as the number of hours increases", "Amazon is experiencing", "due to discounts"):
            self.assertNotIn(unsupported, text)
        self.assertIn("clock-hour sums are not working hours", text)
        self.assertIn("cost", text)
        self.assertIn("source", text)

    def test_presentation_shape_geometry_and_theme_are_preserved(self) -> None:
        with zipfile.ZipFile(io.BytesIO(original_bytes(PPTX))) as original:
            with zipfile.ZipFile(ROOT / PPTX) as current:
                for name in CHANGED_SLIDES:
                    old_tree, new_tree = fromstring(original.read(name)), fromstring(current.read(name))
                    for tree in (old_tree, new_tree):
                        for element in tree.iter(f"{DRAWING_NS}t"):
                            element.text = "TEXT"
                    self.assertTrue(tostring(old_tree) == tostring(new_tree), f"Non-text slide change: {name}")

    def test_presentation_internal_relationship_targets_exist(self) -> None:
        with zipfile.ZipFile(ROOT / PPTX) as package:
            names = set(package.namelist())
            missing = []
            for name in names:
                if not name.endswith(".rels"):
                    continue
                base = posixpath.dirname(name).replace("/_rels", "")
                if name == "_rels/.rels":
                    base = ""
                for relationship in fromstring(package.read(name)):
                    if relationship.attrib.get("TargetMode") == "External":
                        continue
                    target = posixpath.normpath(posixpath.join(base, relationship.attrib["Target"]))
                    if target not in names:
                        missing.append(target)
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
