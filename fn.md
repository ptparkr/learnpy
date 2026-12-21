# Functions

```python
def talk(phrase):
    def say(word):
        print(word)
    words = phrase.split(' ')
    for word in words:
        say(word)

talk("I am going to a develop a python software")
```

You can return a inner function insider an outer function and then print it using print(func_name())
