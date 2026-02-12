# Matplotlib Plots
# Demonstrates Line, Bar, Histogram, and Scatter plots.

import matplotlib.pyplot as plt
import numpy as np

# 1. Line Plot
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y, label='Sine Wave', color='blue', linestyle='--')
plt.title("Line Plot: Sine Wave")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
# plt.show() # Uncomment to show plot in a window
plt.savefig("line_plot.png")
print("Saved line_plot.png")

# 2. Bar Chart
categories = ['A', 'B', 'C', 'D']
values = [10, 20, 15, 25]

plt.figure(figsize=(8, 5))
plt.bar(categories, values, color='green')
plt.title("Bar Chart: Category Values")
plt.xlabel("Category")
plt.ylabel("Value")
# plt.show()
plt.savefig("bar_chart.png")
print("Saved bar_chart.png")

# 3. Histogram
data = np.random.randn(1000) # Normal distribution

plt.figure(figsize=(8, 5))
plt.hist(data, bins=30, color='purple', alpha=0.7)
plt.title("Histogram: Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
# plt.show()
plt.savefig("histogram.png")
print("Saved histogram.png")

# 4. Scatter Plot
x = np.random.rand(50)
y = np.random.rand(50)
colors = np.random.rand(50)
sizes = 1000 * np.random.rand(50)

plt.figure(figsize=(8, 5))
plt.scatter(x, y, c=colors, s=sizes, alpha=0.5, cmap='viridis')
plt.title("Scatter Plot: Random Data")
plt.xlabel("X")
plt.ylabel("Y")
plt.colorbar() # Show color scale
# plt.show()
plt.savefig("scatter_plot.png")
print("Saved scatter_plot.png")

# Note: In a real environment, use plt.show() to interactively view plots.
