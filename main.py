# mowna = {"ism" : "BMW",
#          "yosh" : 2026,
#          "shahhar" : "Germaniya",
#          "rangi" : "qora",
#          "Narhi" : "840.000$"}


# print(mowna.keys())
# print(mowna.values())

# for kalit, qiymat in mowna.items():
#     print(kalit, qiymat)




# jurnal = {"Muhammad ali" : 9,
#           "Ali" : 10,
#           "Ahror" : 8,
#           "James" : 4,
#           "Murodjon" : 2}

# eng_kattasi = max(jurnal.values())
# eng_kichigi = min(jurnal.values())

# for katta, baho in jurnal.items():
#     if baho == eng_kattasi:
#         print(katta, baho)
#     elif baho == eng_kichigi:
#         print(katta, baho)

# import turtle

# t = turtle.Turtle()


# t.shape("triangle")
# t.color("blue")

# t.speed(1)
# t.forward(100)

# t.speed(1)
# t.left(90)
# t.forward(100)


# t.speed(1)
# t.left(90)
# t.forward(100)

# t.speed(1)
# t.left(90)
# t.forward(100)



# turtle.done()






# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# for i in range(6):
#     t.forward(100)
#     t.left(60)

# turtle.done()



# import turtle

# t = turtle.Turtle()


# t.shape("turtle")

# t.speed(1000)


# colors = ["red", "blue", "green", "yellow"]

# for i in range(1000):
#     t.color(colors[i % 4])
#     t.forward(i * 2)
#     t.right(91)

# turtle.done()




# import turtle

# t = turtle.Turtle()


# t.shape("turtle")

# t.speed(1000)

# colors = ["yellow", "green", "red", "black"]

# for i in range(36):
#     t.color(colors[i % 4])
#     t.circle(100)
#     t.right(10)

# turtle.done()






import turtle


screen = turtle.Screen()

screen.bgcolor("black")

t = turtle.Turtle()

t.shape("turtle")

t.speed(4)
t.pensize(5)
t.color("orange", "gold")

t.penup
t.goto(31, 50)
t.begin_fill()

for point in range(5):
    t.forward(100)
    t.right(144)
    t.forward(100)
    t.left(72)
t.end_fill()

t.penup()
t.goto(0, -170)
t.color("white")
t.write("Vietnam", align="center", font=("Arial", 26, "bold"))
t.hideturtle()
turtle.done()