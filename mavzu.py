# def kopaytirish(a, b):
#     natija = a * b
#     return natija



# javob = kopaytirish(10, 15)
# print(javob)



# def juftmi(son):
#     if son % 2 ==0:
#         return "Juft"
#     else:
#         return "Toq"


# javob = juftmi(6)
# print(javob)



# def katta(a, b):
#     if a > b:
#         return a
#     else:
#         return b


# javob = katta(6, 7)
# print(javob)


# son = int(input("iltimos son kiriting: "))
# son = int(input("son kiriting: "))
# def katta(son):
    

#     for it in range(1, 11):
#         print(f"{son} * {it} = {son * it}")

# javob = int(input("son kirit: "))
# katta(javob)



# def katta():

#     son = int(input("Iltimos son kirit: "))
#     for i in range(1, 11):
#         print(f"{son} * {i} = {son * i}")


# katta()

# raqam = int(input("Birinchi raqam kirit: "))
# amal = input("Amalni kiriting: ( * + - / )")
# raqam_2 = int(input("ikkinchi raqamni kirit: "))

# def qushish(a, b):
#     natija = a + b
#     return natija


# def kopaytirish(a, b):
#     natija = a * b
#     return natija


# def bulish(a, b):
#     natija = a / b
#     return natija

# def ayirish(a, b):
#     natija = a - b
#     return natija

# if amal == "+":
#     print(qushish(raqam, raqam_2))
# elif amal == "-":
#     print(ayirish(raqam, raqam_2))
# elif amal == "*":
#     print(kopaytirish(raqam, raqam_2))
# elif amal == "/":
#     print(raqam, raqam_2)
# else:
#     print("Tugri amal kiriting")




# def qushish(a , b):
#     natija = a - b
#     return natija



# javob = qushish(6, 5)
# print(javob)



# def qushish(a, b):
#         natija = a + b
#         print(natija)

# def kopaytirish(a, b):
#     natija = a * b
#     print(natija)


# def bulish(a, b):
#     natija = a / b
#     print(natija)

# def ayirish(a, b):
#     natija = a - b
#     print(natija)



# try:
#     raqam = int(input("Birinchi raqam kirit: "))
#     amal = input("Amalni kiriting: ( * + - / )")
#     raqam_2 = int(input("ikkinchi raqamni kirit: "))
    
#     if amal == "+":
#          natija = qushish(raqam, raqam_2)
#     elif amal == "-":
#          natija = ayirish(raqam, raqam_2)
#     elif amal == "*":
#          natija = kopaytirish(raqam, raqam_2)
#     elif amal == "/":
#          natija = bulish(raqam, raqam_2)

         

# except:
#     print("Faqat son")


# def pulkop(hisoblash):
#     natija = hisoblash/100 * 10
#     yigindi = hisoblash - natija
    

    
# def pulortacha(hisoblash):
#     natija = hisoblash/100 * 5
#     yigindi = hisoblash - natija
    


try:
    hisoblash = int(input("Nech pulli mahsulot buldi: "))
    if hisoblash >= 500:
        natija = hisoblash/100 * 10
        yigindi = hisoblash - natija
        print(yigindi)
    elif 200 <= hisoblash <= 500:
        natija = hisoblash/100 * 5
        yigindi = hisoblash - natija
        print("sizdan chegirma bilan", yigindi)
    else:
        print("Sizdan" , hisoblash)

except ValueError:
    print("pul kirit")


