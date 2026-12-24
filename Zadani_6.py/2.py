from turtle import *

tracer(0)
left(90)
k = 10

for i in range(10):
  forward(22 * k)
  right(90)
  forward(16 * k)
  right(90)

up()
forward(1 * k)
right(90)
forward(1 * k)
left(90)
down()

for i in range(10):
  forward(72 * k)
  right(90)
  forward(79 * k)
  right(90)

up()
for x in range(-1, 25):
  for y in range(-1, 25):
    goto(x * k, y * k)
    dot(3, "red")

update()
done()