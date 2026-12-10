narx = {"non": 5000, "sut": 12000, "olma": 8000}
nom = input("Nima olasiz: ")

if nom in narx:
    print("Mahsulot bor")
else:
    print("Bunday mahsulot yoq")

son = int(input("Nechta olasiz: "))

jami = narx(nom) * son


print(jami)
