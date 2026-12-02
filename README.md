# Sales Analysis

A Power BI portfolio report for descriptive sales, quantity and price comparisons by product, city and time. Revenue is not profit, and clock time is not working duration. This repository does not establish customer demographics, marketing return, business causality or a company-specific decline.

## Deliverables and status

- `Dashboard .pbix`: existing four-page report. The former **Sum Hours** card now counts nonblank Order ID rows as **Order lines**, not distinct orders. The former clock-hour-sum chart on the Quarter page now groups **SUM(Sales)** by the **Hour** category (0–23), sorted by hour. Design queries, execution queries and transform metadata were corrected together.
- `Sales Report Presentation.pptx`: existing 12-slide deck, with text corrections only. Goals and recommendations no longer assert profit, marketing return or causal effects. Slide 10 explicitly rejects the **archived invalid clock-hour-sum chart**; it is not a current result. Other chart images remain historical screenshots, not newly computed evidence.
- `tests/test_artifacts.py`: offline ZIP/CRC, XML, binding, metadata, member-preservation and presentation-relationship regressions.
- `docs/VALIDATION.md`: metric definitions, sanitized query expressions, provenance gaps and native acceptance steps.

Native model loading and boolean aggregate-expression smoke checks passed using the installed Power BI Desktop engine. **Report visual reopening/rendering, source refresh, independently reconciled totals and refreshed figures are NOT verified.** These narrow queries use the preserved imported snapshot, not a new source refresh. The imported `DataModel` and all non-layout PBIX members remain byte-identical to the original. See the validation document for the precise native-tool limits.

PowerPoint successfully opened the edited deck and exported slides 4–11 for local visual inspection. This validates that deck's native opening/rendering, **not** its historical numbers, Power BI calculations, data rights or source refresh. No new business result or interactive demo is claimed.

## Metric dictionary and grain

Intended grain: one sales order **line**, not necessarily one unique order, customer or time interval. `Order ID` can repeat across products; counting its nonblank rows is not a distinct-order count.

| Field / metric | Definition and unit | Interpretation limit |
| --- | --- | --- |
| `Order ID` / Order lines | Nonblank ID count (`Function: 5`, CountNonNull) | Missing IDs are excluded; duplicate IDs can represent multiple lines |
| `Order Date`, `Month`, `Hour` | Recorded order timestamp, month label and clock-hour category | Timezone, complete date coverage and extraction steps require source/model review |
| Revenue by order hour | `SUM('Sales Data'[Sales])` grouped by unsummed `'Sales Data'[Hour]` | Currency unverified; not opening hours, labor hours, exposure or a causal effect |
| `Quantity Ordered` | Units on an order line; sum gives units ordered | Not unique orders or profit |
| `Price Each` | Recorded unit price; average is an unweighted average of line prices | Not quantity-weighted realized price, margin or demand elasticity |
| `Sales` | Source sales amount; intended line calculation is quantity × unit price | Transformation, discounts/returns/tax and currency are not independently reconciled |
| Average sales by day of month | Average line `Sales` grouped by day-of-month label | Not total daily revenue or a continuous daily time series |
| `Product`, `City` | Source product and city categories | Not customer demographic attributes |
| `Purchase Address` | Address-level source field in an existing report map | Potentially sensitive; hidden visuals do not remove imported records |

The original README described USA technology sales for 2019 and a specific row count. Those are historical descriptions, **not independently refreshed coverage or count checks**. They are not repeated here as validated results. A treemap in the exposed layout uses **standard deviation of Sales**, despite a stale `Sum(...)` alias; it must not be interpreted as total revenue. Other untouched visuals/filters require review, not blanket certification.

## Sources, rights and publication gate

On December 2, 2026, the owner expressly confirmed the right to publish the existing Employee and Sales artifacts, including personal/customer data if real, as recorded in the workspace authorization addendum and spec. This owner decision is **not pending**; it is not independently verified provenance, a license grant, proof of synthetic data or a privacy certification. Original publisher/URL, acquisition date, independent dataset/media-license or permission evidence, real-versus-synthetic status and any anonymization process remain **unknown**. No claim that the data are Amazon's, synthetic, anonymized or freely redistributable is made. A repository/code license would not automatically cover the dataset, chart images or other presentation media.

Known chain: the PBIX layout binds to a table named `Sales Data`; the opaque imported model is embedded in `Dashboard .pbix`; the PPTX contains historical chart images. No raw source file is supplied in this checkout. The full Power Query/DAX/relationship definitions, original file paths, complete transformation lineage, refresh credentials and last successful refresh are not established by the report layout. See [the validation contract](docs/VALIDATION.md).

Address examples have been removed from this README. Existing imported data and media were preserved, **not sanitized or independently certified for rights/privacy**. Owner authorization for the existing artifacts is recorded; coordinator publication and fresh Critic confirmation remain separate gates. Inspect embedded records/media and separately review any new/minimized public copy. No person-level records or new original data extracts are needed to demonstrate the correction. Native report pages/interactions, refresh and numerical reconciliation remain unverified.

## Current work versus possible extensions

Current report definitions support descriptive revenue/quantity/price comparisons. Profit/margin analysis needs authorized cost, discount, tax and return inputs; staffing recommendations need actual exposure, shift and cost data. Retention, customer segmentation, forecasting, market-basket analysis and marketing attribution are not validated deliverables here. Seasonal and payday explanations are hypotheses requiring additional evidence, not findings from these charts.

## Reproduce the offline checks

Python 3.10+ and Git are required, including the pinned original commit in Git history. No Power BI SDK or Office installation is needed for these **package-only** checks:

```powershell
python -m venv .venv-bi
./.venv-bi/Scripts/python.exe -m pip install -r requirements-validation.txt
./.venv-bi/Scripts/python.exe -I -B -m unittest discover -s tests -v
```

Tests compare every package member with commit `7af91a7223f254d2db43299e00029ef3c5e3685f`. They parse XML with defusedxml, do not run macros or decode the model, and make no source/network requests. ZIP integrity is not a native reopen/refresh or numerical-reconciliation pass. Follow the [manual native checks](docs/VALIDATION.md) before interpreting the corrected visual.

## Author
Beltagy Mohamed

## Connect with me

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/beltagy-/)

[![Medium](https://img.shields.io/badge/Medium-12100E?style=for-the-badge&logo=medium&logoColor=white)](https://medium.com/@beltajy)
