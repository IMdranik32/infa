import turtle
turtle.hideturtle()
turtle.speed(10)
turtle.pencolor("Blue")

turtle.pensize(5)

turtle.pendown

turtle.right(90)
distance = 100

for i in range(1,20 + 1):
    turtle.forward(distance)
    turtle.left(90)
    
    if i % 2 ==0:
        distance -= 10

turtle.penup
turtle.done()
