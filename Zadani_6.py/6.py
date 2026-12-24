from turtle import *

tracer(0)
left(90)
k = 20

for i in range(7):
  right(90)
  forward(7 * k)
  right(90)
  forward(6 * k)

up()
right(90)
forward(3 * k)
right(90)
forward(1 * k)
down()

for i in range(4):
  right(90)
  forward(6 * k)
  right(90)
  forward(11 * k)

up()
for x in range(-1, 12):
  for y in range(-17, 2):
    goto(x * k, y * k)
    dot(4, "red")

update()
done()