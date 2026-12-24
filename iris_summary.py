import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Load Iris dataset (uses seaborn's bundled dataset if online, otherwise falls back to sklearn)
try:
    import seaborn as sns

    df = sns.load_dataset("iris")
except Exception:
    from sklearn.datasets import load_iris

    raw = load_iris(as_frame=True)
    df = raw.frame.rename(
        columns={
            "sepal length (cm)": "sepal_length",
            "petal length (cm)": "petal_length",
            "target": "species",
        }
    )
    target_names = dict(enumerate(raw.target_names))
    df["species"] = df["species"].map(target_names)

# 1. NumPy sepal_length slicing and shape
sepal_len = df["sepal_length"].to_numpy()
print("sepal_length shape:", sepal_len.shape)
print("first 5 sepal_length:", sepal_len[:5])

# 2. NumPy summary stats
print(
    f"mean={np.mean(sepal_len):.2f}, "
    f"median={np.median(sepal_len):.2f}, "
    f"std={np.std(sepal_len):.2f}"
)

# 3. Pandas filtering (petal_length > 4.5) and species counts
long_petals = df[df["petal_length"] > 4.5]
print("\nSpecies counts where petal_length > 4.5:")
print(long_petals["species"].value_counts())

# 4. Species-wise averages
species_means = df.groupby("species", numeric_only=True).mean(numeric_only=True)
print("\nSpecies-wise averages:")
print(species_means.round(2))

# 5. Matplotlib bar chart of mean petal_length by species
ax = df.groupby("species")["petal_length"].mean().plot(kind="bar", color="#4C72B0")
ax.set_title("Mean Petal Length by Species")
ax.set_ylabel("Petal Length (cm)")
plt.tight_layout()
plt.savefig("iris_petal_length_bar.png", dpi=150)
plt.close()
print("\nSaved iris_petal_length_bar.png")
