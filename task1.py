import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Titanic Dataset
df = pd.read_csv("train.csv")

# Professional Style
sns.set_style("whitegrid")

# =====================================
# 1. Gender Distribution (Bar Chart)
# =====================================

gender_count = df["Sex"].value_counts()

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=gender_count.index,
    y=gender_count.values,
    hue=gender_count.index,
    palette="Set2",
    legend=False
)

# Add values above bars
for i, value in enumerate(gender_count.values):
    ax.text(
        i,
        value + 5,
        str(value),
        ha="center",
        fontsize=12,
        fontweight="bold"
    )

plt.title(
    "Gender Distribution of Titanic Passengers",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Gender", fontsize=13)
plt.ylabel("Number of Passengers", fontsize=13)

plt.tight_layout()

plt.savefig(
    "gender_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================
# 2. Age Distribution (Histogram)
# =====================================

plt.figure(figsize=(10, 6))

sns.histplot(
    df["Age"].dropna(),
    bins=20,
    kde=True,
    color="skyblue"
)

plt.title(
    "Age Distribution of Titanic Passengers",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Age", fontsize=13)
plt.ylabel("Frequency", fontsize=13)

plt.tight_layout()

plt.savefig(
    "age_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================
# Success Message
# =====================================

print("Gender chart saved as gender_distribution.png")
print("Age chart saved as age_distribution.png")
print("Task 1 completed successfully!")