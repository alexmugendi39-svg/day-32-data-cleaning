import pandas as pd
import random
random.seed(42)

customers = [f"Customer {i}" for i in range(1, 30)]
customers[0] = "Kiprono Stores"
customers[1] = "Mutua Wholesale"

counties_clean = ["Nairobi","Mombasa","Kisumu","Nakuru","Kiambu","Machakos","Nyeri","Kericho","Bungoma","Eldoret"]
# 17 spellings
county_variants = ["Nairobi","NAIROBI","nrb","Nairobi ","Mombasa","msa","Kisumu","ksm","Nakuru","NAKURU","Kiambu","Machakos","Nyeri","Kericho","Bungoma","Eldoret","eldoret"]
products = ["Wheat Flour 2kg (bale)","Maize Flour 2kg (bale)","Sugar 1kg (bale)","Cooking Oil 5L"]
prices = [3200,2800,4500,6100]

rows = []
for i in range(174):
    price = random.choice(prices)
    # first 57 prices as text
    price_val = f"KES {price:,}" if i < 57 else price
    county = random.choice(county_variants)
    if i < 4:
        county = None  # missing county 4
    qty = random.choice([5,10,15,20])
    if i < 3:
        qty = -5  # returns 3
    rows.append({
        "Order Date": pd.Timestamp("2026-08-01") + pd.Timedelta(days=random.randint(0,60)),
        "Order No": 5000 + i,
        "Customer": random.choice(customers),
        "County": county,
        "Product": random.choice(products),
        "Qty": qty,
        "Unit Price": price_val
    })

df = pd.DataFrame(rows)
# add 6 duplicates
df = pd.concat([df, df.iloc[10:16]], ignore_index=True)
# add 5 blank rows
df = pd.concat([df, pd.DataFrame([{}]*5)], ignore_index=True)
df = df.sample(frac=1, random_state=1).reset_index(drop=True)

with pd.ExcelWriter("data/raw/otieno_orders.xlsx") as writer:
    # 2 title rows above header
    pd.DataFrame([["Otieno Wholesale Supplies"],["Orders Aug-Sep 2026"]]).to_excel(writer, sheet_name="Orders", index=False, header=False)
    df.to_excel(writer, sheet_name="Orders", index=False, startrow=2)
    pd.DataFrame([["Notes"],["Practice file"]]).to_excel(writer, sheet_name="Notes", index=False, header=False)

print("Created:", df.shape)