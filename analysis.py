import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean/orders_clean.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.strftime("%b")

monthly = df.pivot_table(index="customer", columns="month", values="revenue",
                         aggfunc="sum", fill_value=0)[["Aug", "Sep"]]

def status(row):
    if row["Aug"] > 0 and row["Sep"] == 0:
        return "Lapsed"
    if row["Aug"] > 0 and row["Sep"] < 0.5 * row["Aug"]:
        return "Declining"
    return "Active"

monthly["status"] = monthly.apply(status, axis=1)
print(monthly["status"].value_counts().to_string())
print(monthly.head(10).to_string())


print("\n--- RISK IN SHILLINGS ---")
at_risk = monthly[monthly["status"] != "Active"].sort_values("Aug", ascending=False)
aug_total = monthly["Aug"].sum()
risk_value = at_risk["Aug"].sum() - at_risk["Sep"].sum()

print(f"Customers at risk: {len(at_risk)} of {len(monthly)}")
print(f"August revenue from them: KES {at_risk['Aug'].sum():,.0f} ({at_risk['Aug'].sum()/aug_total:.0%} of August)")
print(f"Monthly revenue lost if none return: KES {risk_value:,.0f}")
print(at_risk.head(5).to_string())

last = df.groupby("customer")["order_date"].max().dt.date.rename("last_order")
county = df.groupby("customer")["county"].agg(lambda s: s.mode()[0]).rename("county")
export = at_risk.join([last, county]).reset_index()
export.to_excel("output/at_risk_customers.xlsx", index=False)
print("\nSaved output/at_risk_customers.xlsx")


print("\n--- WHAT THE TOTAL HIDES ---")
sep_total = monthly["Sep"].sum()
print(f"Aug: KES {aug_total:,.0f} | Sep: KES {sep_total:,.0f} | change {sep_total/aug_total-1:+.1%}")

by_status = monthly.groupby("status")[["Aug", "Sep"]].sum()
by_status["change"] = by_status["Sep"] - by_status["Aug"]
print(by_status.to_string())

risk_by_county = export.groupby("county")["Aug"].sum().sort_values(ascending=False)
print("\nRisk by county:")
print(risk_by_county.head(4).to_string())

top3 = monthly["Sep"].nlargest(3)
print(f"\nTop 3 share of September: {top3.sum()/sep_total:.0%} ({', '.join(top3.index)})")


print("\n--- CHARTS ---")
# Chart 1: At-risk customers
fig, ax = plt.subplots(figsize=(9, 5))
colors = ["#c62828" if s == "Lapsed" else "#ef9a9a" for s in at_risk["status"]]
ax.barh(at_risk.index[::-1], at_risk["Aug"][::-1], color=colors[::-1])
ax.set_title(f"{len(at_risk)} customers at risk: KES {at_risk['Aug'].sum()/1e6:.1f}M of August revenue\nDark red = Lapsed. Light red = Declining.", loc="left")
ax.set_xlabel("August revenue (KES)")
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x/1e3:,.0f}K"))
for s in ["top", "right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig("charts/1_at_risk_customers.png", dpi=150); plt.close()
print("Saved charts/1_at_risk_customers.png")

# Chart 2: Risk by county
fig, ax = plt.subplots(figsize=(9, 5))
risk_by_county.sort_values().plot(kind="barh", ax=ax, color="#c62828")
ax.set_title("Eldoret carries the most revenue at risk", loc="left")
ax.set_xlabel("August revenue at risk (KES)")
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x/1e3:,.0f}K"))
for s in ["top", "right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig("charts/2_risk_by_county.png", dpi=150); plt.close()
print("Saved charts/2_risk_by_county.png")

# Chart 3: Aug vs Sep by status
fig, ax = plt.subplots(figsize=(9, 5))
by_status[["Aug", "Sep"]].plot(kind="bar", ax=ax, color=["#1565c0", "#ef9a9a"])
ax.set_title("Revenue fell 33.2% in September, driven by Declining customers", loc="left")
ax.set_ylabel("Revenue (KES)")
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M"))
plt.xticks(rotation=0)
for s in ["top", "right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig("charts/3_aug_vs_sep_by_status.png", dpi=150); plt.close()
print("Saved charts/3_aug_vs_sep_by_status.png")




