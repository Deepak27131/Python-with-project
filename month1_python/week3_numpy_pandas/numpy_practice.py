# NumPy Practice
# Demonstrates array creation, arithmetic operations, statistics, and broadcasting.

import numpy as np

# 1. Create Arrays
# 1D Array
arr_1d = np.array([10, 20, 30, 40, 50])
print(f"1D Array:\n{arr_1d}")

# 2D Array
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n2D Array:\n{arr_2d}")

# 2. Arithmetic Operations
print("\n--- Arithmetic Operations ---")
arr_add = arr_1d + 5
print(f"Add 5 to 1D Array: {arr_add}")

arr_mul = arr_1d * 2
print(f"Multiply 1D Array by 2: {arr_mul}")

# 3. Statistical Operations
print("\n--- Statistics ---")
mean_val = np.mean(arr_1d)
max_val = np.max(arr_1d)
min_val = np.min(arr_1d)

print(f"Mean: {mean_val}")
print(f"Max: {max_val}")
print(f"Min: {min_val}")

# 4. Broadcasting
print("\n--- Broadcasting ---")
# Adding a 1D array to a 2D array
# 2D array shape: (2, 3)
# 1D array shape: (3,) -> Matches the last dimension
matrix = np.array([[1, 1, 1], [2, 2, 2]])
vector = np.array([10, 20, 30])

broadcast_result = matrix + vector
print(f"Matrix:\n{matrix}")
print(f"Vector:\n{vector}")
print(f"Result (Matrix + Vector):\n{broadcast_result}")

# Sample Output:
# 1D Array:
# [10 20 30 40 50]
# ...
# Result (Matrix + Vector):
# [[11 21 31]
#  [12 22 32]]
