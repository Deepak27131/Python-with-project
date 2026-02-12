# Week 3: NumPy & Pandas - Theory Summary

## 1. NumPy (Numerical Python)

Library for working with arrays. It is faster than Python lists and allows element-wise operations.

### Creating Arrays

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
zeros = np.zeros((2, 3)) # 2x3 matrix of zeros
print(arr)
```

### Array Operations

You can perform operations on entire arrays at once.

```python
arr = np.array([1, 2, 3])
print(arr * 2) # [2, 4, 6] - Element-wise multiplication
print(arr + 10) # [11, 12, 13]
```

### Broadcasting

NumPy allows operations on arrays of different shapes (under certain constraints).

```python
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([10, 20, 30])
print(a + b)
# Adds [10, 20, 30] to EACH row of 'a'
```

## 2. Pandas

Library for data manipulation and analysis. Main structures: Series (1D) and DataFrame (2D).

### DataFrame

A table with rows and columns.

```python
import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["NY", "LA", "SF"]
}
df = pd.DataFrame(data)
print(df)
```

### Indexing and Selecting

```python
print(df["Name"]) # Select 'Name' column
print(df.iloc[0]) # Select first row by index
```

### Handling Missing Values

```python
df.dropna() # Drop rows with missing values
df.fillna(0) # Fill missing values with 0
```

### GroupBy

Group data based on categories and perform calculations.

```python
# Average age by City
df.groupby("City")["Age"].mean()
```
