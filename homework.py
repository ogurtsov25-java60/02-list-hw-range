import random

numbers = []

for _ in range(100):
    x = random.randint(10, 99)
    if x % 2 == 1:
        numbers.append(x)

print(numbers)