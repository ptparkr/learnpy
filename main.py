# reduce()
from functools import reduce
list = [ ("Dinner", 100), ("Lunch", 200), ("Breakfast", 150) ]
list.append(("Snack", 250))

sum = reduce(lambda x, y: x + y[1], list, 0)
print(f"Sum of all expenses: {sum}")
print(list)