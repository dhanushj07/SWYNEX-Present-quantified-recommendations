"""
SWYNEX Retail Profitability — Task 4: Present Quantified Recommendations
Author: Dhanush J
Input : retail-sales-raw.csv (synthetic practice data, 525 rows, 8 fields)
Output: Console summary of data cleaning, validation checks, baseline KPIs,
category/region breakdowns, and three ranked margin scenarios.
"""

import pandas as pd

# 1. Load raw data

RAW_PATH = "retail-sales-raw.csv"
df_raw = pd.read_csv(RAW_PATH)
print(f"Raw rows loaded: {len(df_raw)}")

# 2. Clean & standardize

df_dedup = df_raw.drop_duplicates().copy()
dups_removed = len(df_raw) - len(df_dedup)

missing_price = df_dedup\["unit_price"\].isna().sum()
df = df_dedup.dropna(subset=\["unit_price"\]).copy()

df\["region"\] = df\["region"\].astype(str).str.strip().str.title()
df\["category"\] = df\["category"\].astype(str).str.strip().str.title()

print(f"Duplicates removed: {dups_removed}")
print(f"Missing unit_price removed (post-dedup): {missing_price}")
print(f"Clean rows: {len(df)}")

# 3. Compute derived sales & profit columns

df\["gross_sales"\] = df\["quantity"\] \* df\["unit_price"\]
df\["net_sales"\] = df\["gross_sales"\] \* (1 - df\["returned"\])
df\["total_cost"\] = df\["quantity"\] \* df\["unit_cost"\]
df\["gross_profit"\] = df\["net_sales"\] - df\["total_cost"\]

# 4. Baseline KPIs

gross_sales = df\["gross_sales"\].sum()
net_sales = df\["net_sales"\].sum()
total_cost = df\["total_cost"\].sum()
gross_profit = df\["gross_profit"\].sum()
gross_margin_pct = (gross_profit / net_sales) \* 100
returns_count = int(df\["returned"\].sum())
return_rate_pct = (returns_count / len(df)) \* 100

print("\\n--- Baseline KPIs (Observed) ---")
print(f"Gross Sales   : {gross_sales:,.2f}")
print(f"Net Sales     : {net_sales:,.2f}")
print(f"Total Cost    : {total_cost:,.2f}")
print(f"Gross Profit  : {gross_profit:,.2f}")
print(f"Gross Margin  : {gross_margin_pct:.2f}%")
print(f"Return Rate   : {return_rate_pct:.2f}% ({returns_count}/{len(df)})")

# 5. Category & Region Breakdowns

for group_col in \["category", "region"\]:
summary = (
df.groupby(group_col)
.agg(
orders=("order_id", "count"),
returns=("returned", "sum"),
gross_sales=("gross_sales", "sum"),
net_sales=("net_sales", "sum"),
gross_profit=("gross_profit", "sum"),
)
.reset_index()
)
summary\["return_rate_pct"\] = (summary\["returns"\] / summary\["orders"\]) \* 100
summary\["margin_pct"\] = (summary\["gross_profit"\] / summary\["net_sales"\]) \* 100
print(f"\\n--- Performance by {group_col.title()} ---")
print(summary.to_string(index=False))

# 6. Validation Checks (T01, T02, T03)

t01_pass = len(df) == 492 and round(net_sales, 2) == 716540.00
t02_pass = df\["unit_price"\].isna().sum() == 0
t03_violations = (
(df\["quantity"\] <= 0).sum()
+ (df\["unit_price"\] <= 0).sum()
+ (\~df\["returned"\].isin(\[0, 1\])).sum()
)
t03_pass = t03_violations == 0

print("\\n--- Validation Checks ---")
print(f"T01 Normal input          : {'PASS' if t01_pass else 'FAIL'}")
print(f"T02 Missing unit_price    : {'PASS' if t02_pass else 'FAIL'}")
print(f"T03 Constraint violations : {'PASS' if t03_pass else 'FAIL'} ({t03_violations} violations)")

# 7. Ranked Quantified Scenarios (Illustrative)

elec_acc = df\[df\["category"\].isin(\["Electronics", "Accessories"\])\]
returned_gross_elec_acc = (elec_acc\["gross_sales"\] - elec_acc\["net_sales"\]).sum()
rank1_lift = returned_gross_elec_acc \* 0.30

south_net_sales = df\[df\["region"\] == "South"\]\["net_sales"\].sum()
rank2_lift = south_net_sales \* 0.04

home_off_net_sales = df\[df\["category"\].isin(\["Home", "Office"\])\]\["net_sales"\].sum()
rank3_lift = home_off_net_sales \* 0.02

print("\\n--- Ranked Margin-Improvement Scenarios (Illustrative) ---")
print(f"Rank 1 (Cut Electronics & Accessories returns by 30%): +{rank1_lift:,.2f}")
print(f"Rank 2 (Lift South gross margin by +4.0 pts)         : +{rank2_lift:,.2f}")
print(f"Rank 3 (Pilot +2.0% price uplift on Home & Office)   : +{rank3_lift:,.2f}")
