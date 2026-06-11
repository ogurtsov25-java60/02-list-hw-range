import random

quantity = 10

random_list = [random.randint(5 , 49) * 2 + 1 for _ in range(quantity) ]
print(random_list)