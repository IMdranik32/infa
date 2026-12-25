import turtle

turtle.hideturtle()
turtle.speed(10)
turtle.pencolor("Blue")
turtle.pensize(5)

distance = 10

for _ in range(1,10+1):
    turtle.pendown()
    turtle.forward(distance)

    turtle.penup()
    turtle.forward(distance * 2)




turtle.done()