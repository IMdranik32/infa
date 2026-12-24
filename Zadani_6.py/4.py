from turtle import *

tracer(0)
left(90)
k = 30

right(45)
for i in range(7):
  forward(6 * k)
  right(45)
  forward(12 * k)
  right(135)

up()
for x in range(0, 20):
  for y in range(0, 8):
    goto(x * k, y * k)
    dot(4, "red")

update()
done()