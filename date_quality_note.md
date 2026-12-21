# Data Quality Note: Otieno Wholesale, Aug to Sep 2026

Source: otieno_orders.xlsx, sheet "Orders", received Monday. Original kept unchanged in data/raw/.
Rows received: 185. Rows analysed: 174.

Removed: 5 blank rows, 6 duplicate orders.
Corrected: county names standardised (17 spellings to 10 counties); 63 prices converted from text like "KES 6,100" to numbers.
Kept but flagged: 3 returns (negative quantity, is_return = True); 4 orders with no county, labelled Unknown.

Validated totals:
- Total orders: 174
- Active customers: 29
- Net revenue after returns: KES 9,294,500
- Date range: 2026-08-01 to 2026-09-30

Confirmed with client: order count, customer count and net revenue to be confirmed before analysis.
Limits: two months of data only. Seasonal patterns cannot be ruled out.