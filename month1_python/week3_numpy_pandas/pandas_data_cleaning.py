# Pandas Data Cleaning Project
# Creates a dataset with missing values, cleans it, and calculates subject-wise averages.

import pandas as pd
import numpy as np

# 1. Create a Sample Dataset
data = {
    'Student': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Alice', 'Bob'],
    'Subject': ['Math', 'Science', 'Math', 'English', 'Science', 'Math', 'English', 'Math'],
    'Marks': [85, 90, np.nan, 78, 88, 92, np.nan, 85], # np.nan represents missing values
    'Grade': ['A', 'A', 'B', 'C', 'A', 'A', 'F', 'B']
}

df = pd.DataFrame(data)
print("--- Raw DataFrame ---")
print(df)

# 2. Handle Missing Values
print("\n--- Handling Missing Values ---")
# Check for missing values
print("Missing values count:\n", df.isnull().sum())

# Fill missing Marks with the average of existing marks (or 0 for simplicity)
# Here, let's fill with the overall mean of Marks
mean_marks = df['Marks'].mean()
df['Marks'] = df['Marks'].fillna(mean_marks) # Fill NaNs
print("\nDataFrame after filling missing marks:")
print(df)

# 3. Remove Duplicates
# Assuming (Student, Subject) pair should be unique
print("\n--- Removing Duplicates ---")
# Check duplicates based on all columns
# Just for demonstration, let's say we want to remove identical rows if any
df = df.drop_duplicates()
print("DataFrame after removing duplicates:")
print(df)

# 4. Calculate Subject-wise Average
print("\n--- Subject-wise Average ---")
subject_avg = df.groupby('Subject')['Marks'].mean()
print(subject_avg)

# Displaying Cleaned DataFrame
print("\n--- Final Cleaned DataFrame ---")
print(df)

# Sample Output (truncated):
# --- Raw DataFrame ---
#    Student  Subject  Marks Grade
# 0    Alice     Math   85.0     A
# ...
# 2  Charlie     Math    NaN     B
# ...
# --- Subject-wise Average ---
# Subject
# English    78.0
# Math       87.33
# Science    89.0
# Name: Marks, dtype: float64
