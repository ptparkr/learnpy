# Datatypes

int for integers
float for floating point numbers
str for strings
complex for complex numbers
bool for boolean
list for lists
tuple for tuples
range for ranges
dict for dictionaries
set for sets

## Strings

### Variable Name = Value

```python
nonlocal player_name = "Vedhan" # Declaring a nonlocal variable
```

### Print Variable

```python
player_name = "ptparkr"
print(player_name)
print(type(player_name)) # Returns the datatype of the variable
print(len(player_name)) # Returns length of the string
print(isinstance(player_name, str)) # Checks whether player_name is a string or not : Returns True or False
```

```python
age = 16

print(age.real)
print(age.imag)
print(age.bit_length())
```

### Concatenate Variable and String Output

```python
print(f"Jim is {age} years old.")
```

`string.strip().lower()` removes blank spaces and converts the string to lowercase.
`title()` prints in title case
`isalnum()` checks whether the string is alphabet or a numerical
`isdecimal()` checks for a numerical
`str()` converts the given datatype into string

`is` and `in` are special keywords to operate with

```python
name = "Beau"
print("au" in name) # Returns True or False
name[0] #B
name[1:3] #ea
```

## Enumerations

```python
from enum import Enum
class State(Enum)
    Off = 0
    On = 1

print(list(State)) # Lists all values
print(len(State)) # Prints length of the enum
print(State(1).value) # Prints On = 1
```

## Lists

```python
list = ["first name", "age"]
print(list[0])
list.extend(['occupation'])
print(list)
list.remove('age')
print(list)
print(list.pop())
list.insert(1, "last name")
list.sort(key=str.lower) # sorts regardless of uppercase/lowercase
sorted(list, key=str.lower)
print(list)
```

## Tuples

```python
names = ("Robert", "Downey", "Jr.")
print(names[0]) # Robert
print(names.index("Jr.")) # 2
print(sorted(names))
```

## Dictionaries

```python
stud = { "name": "Victor", "age": 16 }
print(stud["age"])
```

```python
stud = { "name": "Victor", "age": 16 }
print(stud.get("school", "Midtown High School")) # Prints Midtown High School   
print(stud.popitem())
print(list(stud.keys())) # name
print(stud.values()) # Victor
print(list(stud.items())) # name, Victor
stud["age"] = 17
print(stud)
```

## Sets

```python
names = {"Robert", "Downey"}
set2 = {"Downey", "Jr."}
intersect = names & set2
mod = names | set2
diff = names - set2
superset = names > set2
subset = names < set2
print(names)
print(intersect)
print(mod)
print(diff)
print(superset)
print(subset)
```
