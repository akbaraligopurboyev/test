def harajat_qoshish():
    a = input("Mahsulot nomini kiritng: ")
    b = int(input("harajatini kiring: "))
    print(a, b)

    with open("ali.txt", "a") as f:
        f.write(f"\n{a}-{b} ming bo'ldi")
        print(harajat_qoshish())


def harajat_uqish():
    with open("ali.txt", "r") as f:
        f.read()
        print(harajat_uqish())



while True:
    print("1 - harajat qushish")
    print("2 - harajat korish")
    print("3 - Chiqish")

    a = int(input("Tanlang: "))


    if a == 1:
        print(harajat_qoshish)
    elif a == 2:
        print(harajat_uqish)
    elif a == 3:
        print("Dastur ishini tugatti")
        break
    else:
        print("Boshqa narsa kiriting")

