import numpy as np
import pandas as pd

try:
    import seaborn as sns
    df = sns.load_dataset("tips")
except Exception:
    df = pd.read_csv("tips.csv")

total_bill = df["total_bill"].to_numpy()
tip = df["tip"].to_numpy()

print("Missing total_bill:", np.isnan(total_bill).sum())
print("Missing tip:", np.isnan(tip).sum())

median_tip = np.nanmedian(tip)
df["tip"] = df["tip"].fillna(median_tip)
df["tip_pct"] = (df["tip"] / df["total_bill"]) * 100

print(df.sort_values("tip_pct", ascending=False)[["total_bill", "tip", "tip_pct"]].head(5))
