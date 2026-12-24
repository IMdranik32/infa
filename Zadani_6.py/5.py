from turtle import *

tracer(0)
left(90)
k = 10

for i in range(9):
  forward(7 * k)
  right(90)
  forward(42 * k)
  right(90)

up()
back(10 * k)
left(90)
back(16 * k)
down()

for i in range(9):
  forward(42 * k)
  right(90)
  forward(16 * k)
  right(90)

up()
for x in range(0, 70):
  for y in range(0, 20):
    goto(x * k, y * k)
    dot(3, "red")

update()
done()