# Week 4: Data Visualization - Theory Summary

## 1. Importance of Data Visualization

Visualization helps in understanding trends, patterns, and outliers in data that are not obvious from raw numbers.

## 2. Matplotlib

The most widely used Python library for plotting.

- `plt.plot()`: Line plot
- `plt.bar()`: Bar chart
- `plt.hist()`: Histogram
- `plt.scatter()`: Scatter plot

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

plt.plot(x, y)
plt.title("Simple Line Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()
```

## 3. Seaborn

Built on top of Matplotlib, it provides a high-level interface for drawing attractive and informative statistical graphics.

- `sns.scatterplot()`
- `sns.histplot()`
- `sns.heatmap()`
- `sns.pairplot()`

```python
import seaborn as sns
import matplotlib.pyplot as plt

# Using built-in dataset
tips = sns.load_dataset("tips")

sns.scatterplot(data=tips, x="total_bill", y="tip")
plt.show()
```
