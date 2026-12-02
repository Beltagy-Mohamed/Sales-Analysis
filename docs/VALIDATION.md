# Sales report: units, lineage and native acceptance

## Precise package changes

Only `Report/Layout` in `Dashboard .pbix` changed. All 22 original members, including `DataModel`, `SecurityBindings`, settings, themes and images, remain present; every non-layout payload is unchanged. In the 104-member PPTX, only text in `ppt/slides/slide4.xml` through `slide11.xml` changed. Slide count, shapes, geometry, fonts, relationships, media and theme remain intact. The checks establish package preservation, not data rights or successful Power BI refresh.

### Corrected visual expressions (sanitized; not a complete model export)

| Visual ID / location | Before | After |
| --- | --- | --- |
| `9c1ddbea02656a7c2cc9` / Page 1 | `SUM(Hour)` labeled Sum Hours | Nonblank `Order ID` count (`Function: 5`) labeled Order lines; query reference `CountNonNull(Sales Data.Order ID)` |
| `56d907f5d79e03b9badc` / Quarter page | `SUM(Hour)` grouped by quarter | `SUM(Sales)` grouped by raw `Hour` column, ascending; title Revenue by order hour (0–23) |

The hourly chart subtitle says that clock hour is not duration and the timezone is unverified. The hourly category uses integer metadata; revenue retains the decimal type used by the existing revenue visual, not the old integer-hour format. Both prototype and execution queries, projections and transform expressions/metadata are checked. The existing saved bookmark's chart expressions were rebound to revenue/raw hour so it cannot restore the old sum or quarter hierarchy. Unrelated bookmark state and report filters were preserved. No sum/average/count of clock-hour labels remains in the layout's query representations.

Illustrative DAX semantics, **not newly installed model measures**:

```dax
Order Lines = COUNTA('Sales Data'[Order ID])
Revenue = SUM('Sales Data'[Sales])
-- Plot Revenue with 'Sales Data'[Hour] as the category, not as a summed value.
```

Non-sensitive conceptual fixture (not observed data): two authorized synthetic order lines at hours 9 and 10 with sales 10.50 and 20.25 should yield two nonblank-ID lines and revenue 10.50/20.25 by hour. The number 19 obtained by adding 9 + 10 is not 19 hours of work. Blank IDs, repeat IDs, invalid/null hours and missing hours need explicit handling in the native/source reconciliation. No fixture rows were inserted into the original model.

## Presentation evidence boundary

The deck's chart images are retained historical artifacts, not regenerated results. Slide 5 labels source/rights and refresh uncertainty. Slides 6–9 distinguish observed quantities/prices/line averages from untested explanations. Slide 10 labels the old hours chart **Rejected metric** and **Archived chart**; it cannot be used as operating-hours evidence. Slide 11 requests demand/cost/source checks rather than recommending longer opening hours. Keeping the archived chart is not an endorsement of its original unit or conclusion.

On December 2, 2026, installed Microsoft PowerPoint opened the 12-slide corrected deck read-only and exported slides 4–11 to ignored local validation images. Visual inspection found a wrapping title on slide 11; it was shortened and the affected slides re-rendered. No media were invented, no native chart was substituted for an unavailable result, and no screenshot or recording is represented as a fresh Power BI calculation.

## Recorded owner authorization and evidence boundary

On December 2, 2026, the owner expressly confirmed the right to publish the existing Employee and Sales artifacts, including personal/customer data if real (workspace `authorization-addendum.md`, existing-BI decision; also recorded in `spec.md`). That owner authorization is recorded; an owner publication decision is **not pending**. It is not independently verified dataset/media provenance, a license grant, proof of synthetic data, anonymization or a privacy certification. Currency, timezone and business-definition uncertainties remain unchanged. This does not authorize new customer-level extracts or extend the confirmation beyond the existing artifacts. The Sales PBIX and PPTX were not changed during this Builder correction.

## Native application checks and limits

Installed Power BI Desktop was located through its existing Windows application package (version `2.160.1151.0`); no Power BI SDK or system tool was installed. Onboarding/view-state UI automation did **not** establish that the corrected visuals rendered correctly. An initial ADODB aggregate-query attempt was blocked because the registered `MSOLAP` provider was unavailable; that optional provider was not installed.

A later smoke check used the already-installed managed ADOMD client with the final corrected PBIX's local native model-engine process. After waiting for that instance's single model catalog to load, boolean DAX checks confirmed that nonblank Order ID counts and Sales sums execute, and that the imported Hour minimum/maximum are within 0–23. Only boolean results were logged; no line/customer records or business totals were exported. No source refresh was requested. The validation instance was closed without saving; SHA-256 before/after confirmed the package was unchanged.

Thus **final native model loading and these narrow expression checks passed**, but **report visual reopening/rendering, successful source refresh, independently reconciled totals and refreshed figures are NOT verified**. A loaded imported model is not a full report-render, lineage, privacy or refresh pass. No full native visual acceptance should be inferred from a process/window title, engine listener, successful boolean query or CRC check.

### Required authorized reopen / refresh checklist

1. Retain the recorded owner authorization for the existing artifacts; separately establish source ownership/license evidence, real/synthetic status and address-privacy facts. Keep all test copies local and avoid cloud publication or new exports of customer-level values. Owner confirmation does not complete the engineering/review checks below.
2. Open the final corrected PBIX in Power BI Desktop. Record version, actual file path and absence/presence of repair/security-binding prompts. Preserve the original bindings; do not delete `SecurityBindings` to hide compatibility errors.
3. Inspect **Transform data → Data source settings** and the full Power Query steps. Obtain the actual authorized source files and redirect only the existing source connections. No raw sales source or portable path parameter is supplied here. Do not invent a filename, gateway, credentials or refresh schedule.
4. Confirm actual grain, schema/types, duplicate/blank Order IDs, date coverage, timezone, Hour range 0–23, missing hours, currency and quantity × price treatment. Inspect all DAX, relationships, filters, cost fields (if any) and refresh errors. Sanitized visual expressions above are not a full model lineage export.
5. Refresh from the approved input. Reconcile line counts, distinct orders, quantities, revenue and null handling independently under identical date/city/product filters. Compare the hourly chart to a separate grouping of authorized input; its sum should match the same-filter revenue total only when all included rows have valid hour categories. Check decimal amounts and ascending numeric hour order.
6. Use a separate scratch report and explicitly synthetic non-sensitive fixture for shareable checks. Include duplicate and blank IDs, hours 0/23, missing/null hours and fractional sales. Do not mix fabricated rows into the preserved model or call fixture results original business findings.
7. Inspect all four pages for visual/query errors, stale captions, interactions, Top-N filters, number formats and label/subtitle fit. The retained Quarter page name does not imply its corrected hourly chart is grouped by quarter.
8. Before coordinator publication, inspect the imported model, hidden columns, address-level maps and deck media; retain the recorded authorization without calling it independent rights/privacy certification. Separately review any new/minimized public copy. Record aggregate-only reconciliation, actual refresh time and remaining limitations. Fresh Critic confirmation is still required.

## Unresolved lineage / publication fields

Owner authorization to publish the existing artifacts, including personal/customer data if real, is confirmed December 2, 2026; it is not awaiting an owner decision. Original publisher/URL, acquisition date, independent dataset/media-rights or license evidence, real-versus-synthetic status, anonymization, complete query/model export, source paths, credentials and successful refresh date remain unknown or unverified. No independently proven rights, anonymization or business-result claim is implied. Public visibility alone is not a permission basis, and preserving the embedded model is not sanitization. Native report pages/interactions, source refresh and numerical reconciliation remain **NOT VERIFIED**.
