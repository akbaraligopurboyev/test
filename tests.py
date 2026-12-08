# 1 chi topshiriq



ism = str(input("Ismingizni kiriting: "))
yosh = int(input("Yoshingizni kiriting: "))
yashash_manzili = str(input("Yashash manzilingizni kiriting: "))

print(f"Ismingiz {ism}, Yoshingiz {yosh}, Shaharingiz {yashash_manzili}")


# 2 chi topshiriq



ism = str(input("Ismingizni kiriting: "))
yosh = int(input("Yoshingizni kiriting: "))

print(f"Ismingiz {ism}, Yoshingiz {yosh}")


# 3 chi topshiriq

a = 7
b = 5
print(a + b, a - b, a * b)



# 4 xhi topshiriq



ism = str(input("Ismingizni kiriting: "))
print(f"Salom {ism}")


# 5 chi topshirq

son1 = int(input(" 1 chi sonning kiriting: "))
son2 = int(input(" 2 chi sonning kiriting: "))

print(son1 + son2)



# 6 chi topshirq


yosh = int(input("Yilingizni kiriting: "))
hozirgi_yil = 2026
print(hozirgi_yil - yosh)


# 7 chi 


son = int(input("soningizni kiriting: "))
if son % 2 == 0:
    print(f"juft")
else:
    print(f"toq")




# 8 chi 


son1 = int(input("Soningizni kiriting: "))
son2 = int(input("2 chi soningizni kiritng: "))

if son1 > son2:
    print(son1)
elif son1 < son2:
    print(son2)



# 9 chi

baho = int(input("Bahoyingizni kiriting: "))

if baho >= 5:
    print("Ofarin")
elif baho >= 4:
    print("Yahshi")
else:
    print("Harakat qiling")  




        #   


# 10 chi

for i in range(1, 11):
    print(i)





# 11 chi 


son = int(input("Soning gizni kiriting: "))

for i in range(1, 11):
    print(f"{son} * {i} = {i * son}")

# 12 chi 

for i in range(2, 11):
    if i % 2 == 0:
        print(i, end=" ")



# 13 chi 

result = 0

for i in range(1, 11):
    result+=i

print(result)




#  14 chi


son = 6

while son > 1:
    son -= 1
    print(son)
print("Tugadii") 


# 15chi



mevalar = ["olma", "anor", "uzum"]

mevalar.append("behi")
mevalar.remove("olma")

print(mevalar)



# 16 chi

baholar = [5, 4, 5, 3]

baho = sum(baholar)
bahol = len(baholar)

print(f"Umumiy {baho}, uzunligi {bahol}")




# 17 chi

import turtle

t = turtle.Turtle()



t.speed(1)
t.forward(100)
t.right(90)
t.forward(100)
turtle.done()


# 18 chi


import turtle
t = turtle.Turtle()

for i in range(4):
    t.forward(100)
    t.right(90)
turtle.done()





# 19 chi 

import turtle
t = turtle.Turtle()

t.forward(100)
t.left(120)


t.forward(100)
t.left(120)


t.forward(100)
turtle.done()



#  20 chi

import turtle
t = turtle.Turtle()


for i in range(5):
    t.forward(150)
    t.right(144)

turtle.done()




# 21  chi

import turtle

t = turtle.Turtle()

t.color("black", "red")

t.begin_fill()
t.circle(60)
t.end_fill()

turtle.done()



# 22 chi


kunlar = ("Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "yakshanba")
print(len(kunlar))

print(kunlar[0], kunlar[6])



#23 chi

sonlar = [1, 2, 2, 3, 3, 3]
yangi = set(sonlar)
print(yangi)






#  24 chi 

# oquvchi = {"ism": "Ali", "yosh": 10, "shahar": "Namangan"}
# oquvchi["sinf"] = 4
# oquvchi["yosh"] = 11
# print(oquvchi)


#25 chi 


narx = {"non": 5000, "sut": 12000, "olma": 8000}
nom = input("Nima olasiz: ")

if nom in narx:
    print("Mahsulot bor")
else:
    print("Bunday mahsulot yoq")

son = int(input("Nechta olasiz: "))

jami = narx[nom] * son


print(jami)

