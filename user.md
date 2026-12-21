# User-Defined

## Dictonaries and Lists

```python
dict = {"name": "bob", "color": "blue"}
name = dict["name"] #Takes the bob from dict and stores in name 

food = ["pizza", "carrots", "eggs"] #List of foods
food1 = random.choice(food) # pizza or carrots or eggs  

items = [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]

i = 0
while i<len(items):
    print(items[i]) # 1 - 10
    print(id(items[i])) # 140736611119912 - 140736611120200
    i += 1
```

## List Compression

```python
numbers = [ 1, 2, 3, 4, 5]
numbers_power_2= [a**2 for a in numbers]
print(numbers_power_2)
```

## Classes

```python
class Dog:
    def __init__ ( self, name, age ):
        self.name = name
        self.age = age

    def bark(self):
        return "Woof!"

roger = Dog("Roger", 5)
print(roger.bark())  # Output: Woof!
print(roger.name)  # Output: Roger
print(roger.age)   # Output: 5  
```

### Inheritance

```python
class Animal:
    def walk(self):
        print("walking...")

class Dog(Animal):
    def __init__ ( self, name, age ):
        self.name = name
        self.age = age

    def bark(self):
        return "Woof!"

roger = Dog("Roger", 5) 
print(roger.bark())  # Output: Woof!
print(roger.name)  # Output: Roger
print(roger.age)   # Output: 5  
roger.walk()  # Output: walking...
```

## Constructors

```python
def __init__(self, name, age)
    self.name=name
    self.age=age
```

## Accepting Arguments

```python
import sys
name = sys.argv[1]
print("Hello "+ name)
```

```python
import argparse

parser = argparse.ArgumentParser(
    description= 'This program prints name of my dogs'
)

parser.add_argument('-c', '--color', metavar='color', required=True, choices={'red', 'yellow'}, help='the color to search for ')

args = parser.parse_args()

print(args.color)
```

## Lambda Functions

```python
no = lambda num : num + 2
mul = lambda a, b : a * b
print(no(2))
print(mul(24,24))
```

## map() & filter() functions in Python

```python
import math

def sq(a):
    return math.pow(a, 2)

numbers = [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = map(sq, numbers)
print(list(result))

result = filter(lambda a: a%2==0, numbers)  
print(list(result))
```

## reduce() functions in Python

```python
# reduce()
from functools import reduce
list = [ ("Dinner", 100), ("Lunch", 200), ("Breakfast", 150) ]
list.append(("Snack", 250))

sum = reduce(lambda x, y: x + y[1], list, 0) # total, item, accumulation starts at 0
print(f"Sum of all expenses: {sum}")
```

## Decorators

```python
def logtime(func):
    def wrapper():
        print("before")
        val = func()
        print("after")
        return val
    return wrapper
@logtime
def hello():
    print("Hello, World!")

hello()
```

## Docstrings + Annotations

```python
def add(a=0, b=0):
    """
    This function adds two numbers a and b and prints them.
    
    Parameters:
    a (int): The first number.
    b (int): The second number.
    """
    sum:int = int(a) + int(b)
    print(f"Sum: {sum}")

add(input("Enter first number: "), input("Enter second number: "))
print(help(add))
```

## Exceptions

```python
try: 
    # Code that may raise an exception
    result = 10 / 0  # This will raise a ZeroDivisionError
except ZeroDivisionError as error:
    print(f"Error: {error}")
    print("Cannot divide by 0, dividing the same by 1 instead.")
    result = 10 / 1
    print(result)
else:
    result += 1 
    pass
finally:
    final = result
    pass
```
