# Working with files in Python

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
