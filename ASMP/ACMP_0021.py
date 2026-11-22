n, a, b = map(int, input().split())
maxx_payment = max(n, a, b)
minn_payment = min(n, a, b)
print(maxx_payment - minn_payment)