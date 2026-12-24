res = []
for n in range(1, 200):
    b = bin(n)[2:]
    if n % 2 == 0:
        r = '10' + b
    else:
        r = '1' + b + '01'
    if int(r, 2) >= 190:
        res.append(n)

print(min(res))