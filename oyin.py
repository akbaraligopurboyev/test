
import turtle

screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.shape("circle")
t.speed(4)
t.pensize(4)

# Nepal bayrog'ining asosiy shakli
t.color("blue", "red")

t.penup()
t.goto(31, 50)
t.pendown()

t.begin_fill()

t.left(90)
t.forward(250)

t.right(120)
t.forward(250)

t.right(150)
t.forward(220)

t.left(150)
t.forward(250)

t.right(150)
t.forward(210)

t.goto(31, 50)

t.end_fill()

# Quyosh nurlari
t.color("black")
t.pensize(4)

for i in range(12):
    t.penup()
    t.goto(150, 100)
    t.setheading(i * 30)
    t.forward(30)
    t.pendown()
    t.forward(18)

# Quyoshning markazi
t.penup()
t.goto(150, 70)
t.setheading(0)
t.pendown()

t.begin_fill()
t.circle(30)
t.end_fill()

t.hideturtle()
turtle.done()
