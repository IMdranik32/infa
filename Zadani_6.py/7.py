from turtle import *

tracer(0)
left(90)
k = 10

for i in range(5):
  forward(35 * k)
  right(90)
  forward(24 * k)
  right(90)

up()
right(90)
forward(7 * k)
right(90)
forward(5 * k)
down()

for i in range(1001):
  right(90)
  forward(20 * k)
  right(90)
  forward(36 * k)

up()
for x in range(15, 27):
  for y in range(2, 38):
    goto(x * k, y * k)
    dot(3, "red")

update()
done()