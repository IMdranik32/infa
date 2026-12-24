import turtle

turtle.speed(0)
turtle.left(90)

k = 30
for _ in range(7):
    turtle.forward(10 * k)
    turtle.right(120)

turtle.penup()
res = []

for x in range(1, 10):
    for y in range(-5, 10):
        if y > -x * 3**0.5 and y < x * 3**0.5 and y < (10 - x) * 3**0.5 / 2:
            pass

for x in range(-1, 12):
    for y in range(-10, 12):
        turtle.goto(x * k, y * k)
        turtle.dot(4, 'red')

turtle.hideturtle()
turtle.done()