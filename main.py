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