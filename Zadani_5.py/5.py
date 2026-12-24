res = []
for n in range(1, 200):
    b = bin(n)[2:]
    if n % 2 == 0:
        r = '11' + b + '11'
    else:
        r = '1' + b + '00'
    val = int(r, 2)
    if val <= 113:
        res.append(val)

print(max(res))