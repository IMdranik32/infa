def to3(x):
    s = ''
    while x > 0:
        s = str(x % 3) + s
        x //= 3
    return s

ans = []
for n in range(1, 500):
    s = to3(n)
    if n % 3 == 0:
        r = s + s[-2:]
    else:
        sm = sum(int(i) for i in s)
        r = s + to3(sm * 3)
    r = int(r, 3)
    if r > 208 and r % 2 == 1:
        ans.append(r)

print(min(ans))