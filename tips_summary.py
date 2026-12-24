import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

try:
    import seaborn as sns

    df = sns.load_dataset("tips")
except Exception:
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    df = pd.read_csv(url)

# 1. NumPy array extraction
total_bill = df["total_bill"].to_numpy(dtype=float)
tip = df["tip"].to_numpy(dtype=float)

# 2. Missing-value detection & median tip imputation
missing_tips = int(np.isnan(tip).sum())
print("Missing tip values:", missing_tips)
if missing_tips > 0:
    median_tip = float(np.nanmedian(tip))
    tip = np.where(np.isnan(tip), median_tip, tip)
    df["tip"] = tip

# 3. Tip-percentage customer ranking
df["tip_pct"] = (df["tip"] / df["total_bill"]) * 100
ranked = df.sort_values("tip_pct", ascending=False)[["total_bill", "tip", "tip_pct"]]
print("\nTop 5 tippers by percentage:")
print(ranked.head(5).round(2).to_string(index=False))

# 4. Scatter plot of total_bill vs tip
plt.figure(figsize=(7, 4.5))
plt.scatter(total_bill, tip, alpha=0.7, edgecolors="none")
plt.title("Total Bill vs. Tip")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.tight_layout()
plt.savefig("tips_scatter.png", dpi=150)
plt.close()
print("\nSaved tips_scatter.png")
