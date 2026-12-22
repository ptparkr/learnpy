# File Handling in Python

## Basic File Handling

```python
# Files

f = open('text.txt', 'r')
contents = f.read(100) # reads first 100 characters
print(contents)
f.close()

with open('text.txt', 'w+') as f:  
    f.write("Who's the hero?")
    print(f.name)
    print(f.mode)

print(f.closed)

with open ('text.txt', 'r') as fi:
    for line in fi:
        print(line, end=' ')  
```

## Error Handled File

```python
filename = 'test.txt'

try: 
    file = open(filename, 'r')
    content = file.read()
    print(content)
finally:
    file.close()

# With closes the file automatically

with open(filename, 'r') as file:
    content=file.read()
    print(content)
```
