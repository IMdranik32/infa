res = []
for n in range(19, 200):
    b = bin(n)[2:]
    if n % 2 == 0:
        r = '10' + b
    else:
        r = '1' + b + '01'
    res.append(int(r, 2))

print(min(res))