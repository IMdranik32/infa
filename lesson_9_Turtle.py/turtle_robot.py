import turtle

turtle.hideturtle()
turtle.speed(10)
turtle.pencolor("Blue")
turtle.pensize(5)

turtle.penup()
turtle.goto(-100,100)
turtle.pendown()

distance = 200

for _ in range(4):
    turtle.forward(distance)
    turtle.right(90)

turtle.penup()
turtle.goto(-80,80)
turtle.pendown()

distance = 40

for _ in range(4):
    turtle.forward(distance)
    turtle.right(90)

turtle.penup()
turtle.goto(40,80)
turtle.pendown()

for _ in range(4):
    turtle.forward(distance)
    turtle.right(90)

turtle.penup()
turtle.goto(-80,-40)
turtle.pendown()

for i in range(4):
    if i%2==0:
        distance=160
    else:
        distance = 40
    
    turtle.forward(distance)
    turtle.right(90)




turtle.done()