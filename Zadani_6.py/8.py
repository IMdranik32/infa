from turtle import *

tracer(0)
left(90)
k = 60

for i in range(42):
  right(60)
  forward(7 * k)
  right(60)

up()
for x in range(0, 8):
  for y in range(-5, 6):
    goto(x * k, y * k)
    dot(4, "red")

update()
done()