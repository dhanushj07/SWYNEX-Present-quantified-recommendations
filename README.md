# SWYNEX Retail Profitability — Task 4: Present Quantified Recommendations

This repository completes **Task 4** of the SWYNEX Data Analyst Internship (simulated retail profitability project). It builds on the validated baseline from Tasks 1–3 to rank three margin-improvement actions, quantify their illustrative financial impact, and document all assumptions, decisions, and limitations.

> **Note:** All data used in this project is synthetic practice data supplied in `retail-sales-raw.csv`. No real customer, financial, or confidential records are included.

## Repository Contents
- `retail-sales-raw.csv` — Original supplied input (525 rows, 8 fields)
- `data-dictionary.csv` — Field definitions and synthetic data notes
- `validation.csv` — Completed validation log (normal, missing-input, and constraint-violation checks)
- `recommendations_analysis.py` — Python script used to clean data, compute baseline KPIs, and model scenarios
- `Decision-Memo.pdf` — Executive decision memo (decision requested, findings, 3 ranked actions, assumptions, risks, next steps)
- `Presentation.pdf` — 6-slide presentation deck summarizing the analysis and recommendations

## Tools & Workflow
- **Tools:** Python (`pandas`), PDF export
- **Data Cleaning:** Loaded 525 raw records → removed 25 exact duplicate rows → dropped 8 unique rows with missing `unit_price` → standardized `region` and `category` text casing → **492 clean records** (`2026-01-01` to `2026-05-30`).
- **Validation:** Verified three test cases in `validation.csv`:
  - **T01 (Normal input):** Recomputed Net Sales (`716,540.00`), Gross Profit (`214,994.48`), and Gross Margin (`30.00%`).
  - **T02 (Missing/empty input):** Flagged and excluded 8 unique missing `unit_price` rows so no `NaN` values enter totals.
  - **T03 (Constraint violation):** Confirmed zero clean rows violate `quantity > 0`, `unit_price > 0`, or `returned in {0, 1}`.

## Baseline KPIs (Observed)
| Metric | Observed Value |
| :--- | ---: |
| Gross Sales | 774,330.00 |
| Net Sales | 716,540.00 |
| Total Cost | 501,545.52 |
| Gross Profit | 214,994.48 |
| Gross Margin % | 30.00% |
| Return Rate | 8.13% (40 / 492 orders) |

## Three Ranked Margin Recommendations (Illustrative Estimates)
1. **Rank 1 — Cut Returns in Electronics & Accessories by 30%**
   - **Observed issue:** Electronics (10.69% returns) and Accessories (9.57% returns) drive 25 of 40 total returns (62.5%) and drag margin down to 28.37% and 27.44%.
   - **Estimated impact:** **+11,862.00** Net Sales & Gross Profit lift (30% of 39,540.00 returned gross sales).
2. **Rank 2 — Lift South Region Gross Margin by +4.0 Percentage Points**
   - **Observed issue:** South has the lowest margin (25.41% vs. 31.86% in West) and the second-highest return rate (9.48%).
   - **Estimated impact:** **+6,112.00** Gross Profit lift (4.0% × 152,800.00 South Net Sales).
3. **Rank 3 — Pilot +2.0% Price Uplift in Home & Office**
   - **Observed issue:** Home (31.84% margin, 6.25% returns) and Office (31.88% margin, 5.93% returns) show healthy demand and low return friction.
   - **Estimated impact:** **+7,563.00** Net Sales & Gross Profit lift (2.0% × 378,150.00 combined Net Sales).

## Key Assumptions & Limitations
- **Scenario estimates, not guarantees:** All lifts assume constant order volume (zero price elasticity / churn) and no added operational or restocking costs.
- **Sunk cost assumption:** Return-reduction estimates assume unit costs for returned orders are already captured in `Total Cost`.
- **Synthetic dataset:** Results apply only to the 492 clean rows in this practice case; no currency unit is defined in the data dictionary.
- **No external variables:** Competitor pricing, seasonality beyond Jan–May 2026, and marketing spend are not present in the dataset.

## How to Reproduce
1. Clone this repository and ensure `retail-sales-raw.csv` is in the same folder as the script.
2. Run:
   ```bash
   python recommendations_analysis.py
