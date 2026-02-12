# Week 2: Data Structures & Functions - Theory Summary

## 1. Lists

Ordered, mutable collection of items.

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0]) # apple
fruits.append("orange")
```

## 2. Tuples

Ordered, immutable collection of items.

```python
coordinates = (10, 20)
# coordinates[0] = 5  # Error: 'tuple' object does not support item assignment
```

## 3. Sets

Unordered collection of unique items.

```python
unique_numbers = {1, 2, 3, 3, 2}
print(unique_numbers) # {1, 2, 3}
```

## 4. Dictionaries

Collection of key-value pairs.

```python
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
print(person["name"])
```

## 5. Functions

Reusable blocks of code.

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Bob"))
```

## 6. Lambda Functions

Anonymous, small functions defined with `lambda`.

```python
add = lambda x, y: x + y
print(add(5, 3)) # 8
```

## 7. List Comprehension

Concise way to create lists.

```python
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers] # [1, 4, 9, 16, 25]
```

## 8. Recursion

A function calling itself.

```python
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5)) # 120
```
