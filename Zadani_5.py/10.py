res = []
for n in range(1, 200):
    b = bin(n)[2:]
    if b.count('1') % 2 == 0:
        r = '10' + b[2:] + '0'
    else:
        r = '11' + b[2:] + '1'
    if int(r, 2) >= 16:
        res.append(n)

print(min(res))