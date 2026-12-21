import pandas as pd

xl = pd.ExcelFile("data/raw/otieno_orders.xlsx")
print("Sheets:", xl.sheet_names)

raw = pd.read_excel(xl, sheet_name="Orders", skiprows=2)
print("Shape:", raw.shape)
print(raw.head(3).to_string())

print("\n--- AUDIT ---")
def audit(df):
    print("Fully blank rows:    ", df.isna().all(axis=1).sum())
    print("Duplicate rows:      ", df.dropna(how="all").duplicated().sum())
    print("Missing county:      ", df["County"].isna().sum() - df.isna().all(axis=1).sum())
    print("County spellings:    ", df["County"].nunique())
    print("Price stored as text:", df["Unit Price"].apply(lambda v: isinstance(v, str)).sum())
    print("Negative quantities: ", (pd.to_numeric(df["Qty"], errors="coerce") < 0).sum())

audit(raw)

print("\n--- CLEANING ---")
decisions = []
def log(step, rows_before, rows_after, why):
    decisions.append({"step": step, "rows_before": rows_before, "rows_after": rows_after, "why": why})

def clean(df):
    n = len(df)
    df = df.dropna(how="all")
    log("Drop blank rows", n, len(df), "Empty spacer rows in the Excel file"); n = len(df)

    df = df.drop_duplicates()
    log("Drop exact duplicates", n, len(df), "Same order entered twice"); n = len(df)

    df.columns = ["order_date", "order_no", "customer", "county", "product", "qty", "unit_price"]
    fixes = {"nrb": "nairobi", "msa": "mombasa", "ksm": "kisumu"}
    df["county"] = (df["county"].str.strip().str.lower().replace(fixes).str.title()
                    .fillna("Unknown"))
    log("Standardise county", n, len(df), "17 spellings reduced to 10 counties; blanks set to Unknown")

    df["unit_price"] = (df["unit_price"].astype(str)
                        .str.replace("KES", "", regex=False)
                        .str.replace(",", "", regex=False)
                        .str.strip().astype(float))
    df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True)
    df["order_no"] = df["order_no"].astype(int)
    df["is_return"] = df["qty"] < 0
    df["revenue"] = df["qty"] * df["unit_price"]
    log("Convert types, flag returns", n, len(df), "Prices to numbers; returns kept and flagged")
    return df

clean_df = clean(raw.copy())
print(pd.DataFrame(decisions).to_string(index=False))
print(clean_df.head(3).to_string())


print("\n--- VALIDATE ---")
print("Rows:", len(clean_df))
print("Orders:", clean_df["order_no"].nunique())
print("Customers:", clean_df["customer"].nunique())
print("Date range:", clean_df["order_date"].min().date(), "to", clean_df["order_date"].max().date())
print(f"Net revenue: KES {clean_df['revenue'].sum():,.0f}")
print("Counties:", sorted(clean_df["county"].unique()))

assert clean_df["order_no"].is_unique, "Duplicate order numbers remain"

clean_df.to_csv("data/clean/orders_clean.csv", index=False)
pd.DataFrame(decisions).to_csv("data/clean/cleaning_log.csv", index=False)
print("\nSaved: data/clean/orders_clean.csv")
print("Saved: data/clean/cleaning_log.csv")