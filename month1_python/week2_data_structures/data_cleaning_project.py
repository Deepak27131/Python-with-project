# Data Cleaning Project
# Simulates cleaning a dataset containing duplicates and invalid entries.

def clean_data(raw_data):
    """
    Cleans the dataset by:
    1. Removing duplicates
    2. Filtering out non-numeric values (or converting valid strings)
    3. Returning a list of unique, valid numbers
    """
    cleaned_set = set() # Using a set to automatically handle duplicates
    
    for item in raw_data:
        # Check if item is already a number or a string that can be converted
        if isinstance(item, (int, float)):
             cleaned_set.add(item)
        elif isinstance(item, str):
            # Try converting string to float
            try:
                # Remove whitespace
                clean_item = item.strip()
                if clean_item:
                    val = float(clean_item)
                    cleaned_set.add(val)
            except ValueError:
                # Skip if it cannot be converted
                continue
    
    return sorted(list(cleaned_set))

# Dataset with duplicates, strings, and invalid values
raw_dataset = [
    10, 20, 20, 30, "40", " 50 ", "sixty", 10, 
    "70.5", None, 30.0, "invalid"
]

print("Raw Dataset:", raw_dataset)

cleaned_dataset = clean_data(raw_dataset)

print("Cleaned Dataset:", cleaned_dataset)

# Sample Output:
# Raw Dataset: [10, 20, 20, 30, '40', ' 50 ', 'sixty', 10, '70.5', None, 30.0, 'invalid']
# Cleaned Dataset: [10.0, 20.0, 30.0, 40.0, 50.0, 70.5]
