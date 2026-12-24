k = 0
for s in open(""):
  a = [int(x) for x in s.split()]
  p3 = [x for x in a if a.count(x) == 3]
  p1 = [x for x in a if a.count(x) == 1]
  if len(p3) == 3 and len(p1) == 4 and a.count(max(a)) == 1:
    k += 1
print(k)