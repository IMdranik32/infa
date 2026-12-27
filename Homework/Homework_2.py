import random

array = []
temp = 0
i = 0
j = 0

for i in range(5):
    array.append(random.randint(0, 100))

print(f"Исходный список: {array}")

count = len(array)

for i in range(count - 1):
    min_i = i
    for j in range(count):
        if j > i and array[j] < array[min_i]:
            min_i = j
    if min_i != i:
        temp = array[i]
        array[i] = array[min_i]
        array[min_i] = temp

print(f"Отсортированный список по возрастанию: {array}")