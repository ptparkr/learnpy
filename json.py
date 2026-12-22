'''Javascript Object Notation'''
import json

data = json.loads('{"name": "John", "age": 30, "city": "New York"}')
print(data["name"])  # Output: John 