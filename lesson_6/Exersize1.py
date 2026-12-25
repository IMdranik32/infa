a = 1
b = 100

i = b

sum = 0

while i>=a:
    if i % 2 == 0:
        sum += i

    i -= 1

print(f"Сумма чётных чисел от {a} до {b} = {sum}")


    