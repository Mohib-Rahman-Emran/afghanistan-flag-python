import turtle
wn= turtle.Screen()
wn.bgcolor("white")

alex=turtle.Turtle()
alex.pensize(4)
alex.speed(5)

alex.penup()
alex.goto(-75,-75)
alex.pendown()

colors= ["black", "red", "green"]
for c in colors:
    alex.fillcolor(c)
    alex.begin_fill()
    for i in range(2):
        alex.forward(50)
        alex.left(90)
        alex.forward(150)
        alex.left(90)
    alex.end_fill()
    alex.forward(50)
wn.exitonclick()
