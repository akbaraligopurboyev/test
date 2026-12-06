import turtle


screen = turtle.Screen()
screen.bgcolor("white")



t = turtle.Turtle()

t.shape("circle")
t.speed(4)
t.pensize(4)
t.color("blue", "red")


t.penup()
t.goto(31, 50)
t.pendown()
t.begin_fill()
t.end_fill()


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

t.penup()
t.goto(150, 100)
t.pendown()
t.color("black")
t.begin_fill()





t.circle(30)
for i in range(12):
    

    t.left(30)
    t.forward(20)
    t.right(30)


t.end_fill()

turtle.done()