# Average Temperature Project
# Calculates the average, highest, and lowest temperatures from a list of daily temperatures.
# Restriction: Use loops only (no built-in max(), min(), or sum() functions for the list calculation).

def calculate_stats(temperatures):
    if not temperatures:
        return None, None, None

    # Initialize variables
    total_temp = 0
    max_temp = temperatures[0]
    min_temp = temperatures[0]
    count = 0

    for temp in temperatures:
        total_temp += temp
        count += 1
        
        if temp > max_temp:
            max_temp = temp
        
        if temp < min_temp:
            min_temp = temp

    average_temp = total_temp / count
    return average_temp, max_temp, min_temp

def main():
    print("--- Average Temperature Project ---")
    
    # Simulating user input for a list of temperatures
    # In a real scenario, you might split a string input by commas
    input_str = input("Enter daily temperatures separated by space (e.g., 25 30 28 22): ")
    
    if not input_str.strip():
        print("No data entered.")
        return

    try:
        # Converting input string to a list of floats
        temps = []
        for item in input_str.split():
            temps.append(float(item))
            
        avg, highest, lowest = calculate_stats(temps)
        
        print("\n--- Results ---")
        print(f"Daily Temperatures: {temps}")
        print(f"Average Temperature: {avg:.2f}")
        print(f"Highest Temperature: {highest}")
        print(f"Lowest Temperature: {lowest}")
        
    except ValueError:
        print("Invalid input! Please ensure all values are numbers.")

# Sample Input/Output:
# Input: 23 25 21 30 28
# Output:
#   Daily Temperatures: [23.0, 25.0, 21.0, 30.0, 28.0]
#   Average Temperature: 25.40
#   Highest Temperature: 30.0
#   Lowest Temperature: 21.0

if __name__ == "__main__":
    main()
