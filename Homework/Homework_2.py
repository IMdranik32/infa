import random

array = []
temp = 0
i = 0
j = 0
minn = 0

for i in range(5):
    array.append(random.randint(0, 100))

print(f"Исходный список: {array}")

count = len(array)

for i in range(count - 1):
    minn = i
    for j in range(count):
        if j > i and array[j] < array[minn]:
            minn = j
    if minn != i:
        temp = array[i]
        array[i] = array[minn]
        array[minn] = temp

print(f"Отсортированный список по возрастанию: {array}")