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


# t.shape("turtle")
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
#     t.right(90)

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






# import turtle


# screen = turtle.Screen()

# screen.bgcolor("red")

# t = turtle.Turtle()

# t.shape("circle")

# t.speed(4)
# t.pensize(4)
# t.color("orange", "gold")

# t.penup
# t.goto(31, 50)
# t.begin_fill()

# for point in range(5):
#     t.forward(100)
#     t.right(144)
#     t.forward(100)
#     t.left(72)
# t.end_fill()

# t.penup()
# t.goto(0, -170)
# t.color("white")
# t.write("Zilola", align="center", font=("Arial", 26, "bold"))
# t.hideturtle()
# turtle.done()






# import turtle


# screen = turtle.Screen()
# screen.bgcolor("white")



# t = turtle.Turtle()

# t.shape("circle")
# t.speed(4)
# t.pensize(4)
# t.color("blue", "red")


# t.penup()
# t.goto(31, 50)
# t.pendown()
# t.begin_fill()
# t.end_fill()


# t.left(90)
# t.forward(250)


# t.right(120)
# t.forward(250)


# t.right(150)
# t.forward(220)


# t.left(150)
# t.forward(250)





# t.right(150)
# t.forward(210)

# t.penup()
# t.goto(150, 100)
# t.pendown()
# t.color("white")
# t.begin_fill()





# t.circle(30)
# for i in range(12):
    
#     t.left(30)
#     t.forward(20)
#     t.right(30)


# t.end_fill()

# turtle.done()



# kunlar = ("Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "yakshanba")
# print(len(kunlar))


# sonlar = [1, 2, 2, 3, 3, 3]
# yangi = set(sonlar)
# print(yangi)


narx = {"non": 5000, "sut": 12000, "olma": 8000}
nom = input("Nima olasiz: ")

if nom in narx:
    print("Mahsulot bor")
else:
    print("Bunday mahsulot yoq")

son = int(input("Nechta olasiz: "))

jami = narx[nom] * son


print(jami)

