# Week 1: Python Basics - Theory Summary

## 1. Variables

Variables are containers for storing data values. In Python, you don't need to declare the type of a variable.

```python
name = "Alice"   # String
age = 25         # Integer
height = 5.6     # Float
is_student = True # Boolean

print(name)
print(age)
```

## 2. Data Types

Common data types in Python:

- **int**: Integer numbers (e.g., `10`, `-5`)
- **float**: Decimal numbers (e.g., `3.14`, `-0.01`)
- **str**: String of characters (e.g., `"Hello"`, `'Python'`)
- **bool**: Boolean values (`True` or `False`)

```python
x = 10       # int
y = 3.14     # float
z = "Hello"  # str
a = True     # bool

print(type(x)) # <class 'int'>
```

## 3. Operators

- **Arithmetic**: `+`, `-`, `*`, `/`, `%` (modulus), `**` (exponent), `//` (floor division)
- **Comparison**: `==`, `!=`, `>`, `<`, `>=`, `<=`
- **Logical**: `and`, `or`, `not`

```python
a = 10
b = 3

print(a + b)  # 13
print(a / b)  # 3.333...
print(a // b) # 3
print(a % b)  # 1 (remainder)
```

## 4. Input and Output

- `print()`: Outputs data to the console.
- `input()`: Takes input from the user (always returns a string).

```python
name = input("Enter your name: ")
print("Hello, " + name + "!")

age = int(input("Enter your age: ")) # Convert string input to integer
print("You are", age, "years old.")
```

## 5. If-Else Conditions

Used to make decisions in code.

```python
age = 18

if age >= 18:
    print("You are an adult.")
elif age > 12:
    print("You are a teenager.")
else:
    print("You are a child.")
```

## 6. Loops

Loops allow you to repeat a block of code.

### For Loop

Used to iterate over a sequence (like a range of numbers or a string).

```python
# Print numbers from 0 to 4
for i in range(5):
    print(i)

# Print each character in a string
for char in "Python":
    print(char, end=" ") # P y t h o n
```

### While Loop

Repeats as long as a condition is true.

```python
count = 0
while count < 5:
    print("Count is:", count)
    count += 1
```
