# Seaborn Dashboard
# Creates a mini interface displaying multiple visualizations (Scatter, Hist, Heatmap, Boxplot).

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Load Dataset
# We'll use the 'tips' dataset built into Seaborn
try:
    tips = sns.load_dataset("tips")
except:
    # Fallback to synthetic data if internet is not available
    print("Could not load 'tips' dataset. Using synthetic data.")
    tips = pd.DataFrame({
        'total_bill': np.random.uniform(10, 50, 100),
        'tip': np.random.uniform(1, 10, 100),
        'sex': np.random.choice(['Male', 'Female'], 100),
        'day': np.random.choice(['Thur', 'Fri', 'Sat', 'Sun'], 100),
        'size': np.random.randint(1, 6, 100)
    })

print("Dataset Head:")
print(tips.head())

# 2. Create Dashboard (Subplots)
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle("Restaurant Tips Analysis Dashboard", fontsize=16)

# Plot 1: Scatter Plot (Total Bill vs Tip)
sns.scatterplot(ax=axes[0, 0], data=tips, x="total_bill", y="tip", hue="sex", style="time" if 'time' in tips else None)
axes[0, 0].set_title("Total Bill vs Tip")

# Plot 2: Histogram (Distribution of Total Bill)
sns.histplot(ax=axes[0, 1], data=tips, x="total_bill", kde=True, color="orange")
axes[0, 1].set_title("Distribution of Total Bill")

# Plot 3: Box Plot (Bill by Day)
sns.boxplot(ax=axes[1, 0], data=tips, x="day", y="total_bill", palette="Set2")
axes[1, 0].set_title("Total Bill Distribution by Day")

# Plot 4: Heatmap (Correlation Matrix)
# Select only numeric columns for correlation
numeric_cols = tips.select_dtypes(include=[np.number])
corr = numeric_cols.corr()
sns.heatmap(ax=axes[1, 1], data=corr, annot=True, cmap="coolwarm")
axes[1, 1].set_title("Correlation Heatmap")

plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjust layout to make room for suptitle
# plt.show()
plt.savefig("seaborn_dashboard.png")
print("Saved seaborn_dashboard.png")

# Explanation:
# 1. Scatter Plot: Shows relationship between bill amount and tip.
# 2. Histogram: Shows how bill amounts are distributed (mostly around $20).
# 3. Box Plot: Shows median and outliers of bills for each day.
# 4. Heatmap: Shows correlation between numeric variables (bill, tip, size).
