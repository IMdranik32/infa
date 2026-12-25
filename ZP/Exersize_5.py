import random

array = []
count_elems = 5

for _ in range(count_elems):
    array.append(random.randint(1, 20))

print(array)


for i in range(count_elems):
    array[i]*=2

print(array)