# def harajat_qoshish():
#     a = input("Mahsulot nomini kiritng: ")
#     b = int(input("harajatini kiring: "))


#     with open("ali.txt", "a") as f:
#         f.write(f"\n{a}-{b} ming bo'ldi")
    


# def harajat_uqish():
#     with open("ali.txt", "r") as f:
#       print(f.read())


# print("1 - harajat qushish")
# print("2 - harajat korish")
# print("3 - Chiqish")

# while True:
#     # print("1 - harajat qushish")
#     # print("2 - harajat korish")
#     # print("3 - Chiqish")

#     a = int(input("Tanlang: "))


#     if a == 1:
#        print(harajat_qoshish())
#     elif a == 2:
#         print(harajat_uqish())
#     elif a == 3:
#         print("Dastur ishini tugatti")
#         break
#     else:
#         print("Boshqa narsa kiriting")









class Odam:
    def __init__(self, ism, yosh):
        self.ism = ism 
        self.yosh = yosh


    def salom_de(self):
            print(f"Salom, {self.ism}")


# Objekt yaratish

ali = Odam("Ali", 20)
ali.salom_de()
bunyod = Odam("Bunyod", 20)