# Temperature Converter
# This script converts temperatures between Celsius and Fahrenheit.

def celsius_to_fahrenheit(celsius):
    """Converts Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Converts Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9

def main():
    print("--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    
    choice = input("Enter your choice (1 or 2): ")
    
    if choice == '1':
        try:
            c = float(input("Enter temperature in Celsius: "))
            f = celsius_to_fahrenheit(c)
            # Displaying result with 2 decimal places
            print(f"{c}°C is equal to {f:.2f}°F")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")
            
    elif choice == '2':
        try:
            f = float(input("Enter temperature in Fahrenheit: "))
            c = fahrenheit_to_celsius(f)
            # Displaying result with 2 decimal places
            print(f"{f}°F is equal to {c:.2f}°C")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")
            
    else:
        print("Invalid choice! Please restart the program.")

# Sample Input/Output:
# Input: 
#   Choice: 1
#   Temperature: 25
# Output:
#   25.0°C is equal to 77.00°F

if __name__ == "__main__":
    main()
