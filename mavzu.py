# # # def harajat_qoshish():
# # #     a = input("Mahsulot nomini kiritng: ")
# # #     b = int(input("harajatini kiring: "))


# # #     with open("ali.txt", "a") as f:
# # #         f.write(f"\n{a}-{b} ming bo'ldi")
    


# # # def harajat_uqish():
# # #     with open("ali.txt", "r") as f:
# # #       print(f.read())


# # # print("1 - harajat qushish")
# # # print("2 - harajat korish")
# # # print("3 - Chiqish")

# # # while True:
# # #     # print("1 - harajat qushish")
# # #     # print("2 - harajat korish")
# # #     # print("3 - Chiqish")

# # #     a = int(input("Tanlang: "))


# # #     if a == 1:
# # #        print(harajat_qoshish())
# # #     elif a == 2:
# # #         print(harajat_uqish())
# # #     elif a == 3:
# # #         print("Dastur ishini tugatti")
# # #         break
# # #     else:
# # #         print("Boshqa narsa kiriting")









# # class Odam:
# #     def __init__(self, ism, yosh, kurs):
# #         self.ism = ism 
# #         self.yosh = yosh
# #         self.kurs = kurs


# #     def malumot(self):
# #             print("ism", self.ism)
# #             print("Yosh", self.yosh)
# #             print("Kurs", self.kurs)


# # # Objekt yaratish

# # ali = Odam("Ali", 20, 1)
# # ali.malumot()
# # bunyod = Odam("Bunyod", 20, 1)
# # bunyod.malumot()





# class moshna:
#     def __init__(self, brand, model, yil, km):
#         self.brand = brand
#         self.model = model
#         self.yil = yil
#         self.km = km


#     def malumot(self):
#             print("brand", self.brand)
#             print("model", self.model)
#             print("yil", self.yil)


#     def drive(self):
#          print("Yurgani"  ,self.km)




# moshna = moshna("BMW", "m3", 2027, 5)
# moshna.malumot()
# moshna.drive()
         



class hayvon:
     def __init__(self, name, age, color, sound, eat):
          self.name = name
          self.age = age
          self.color = color
          self.sound = sound
          self.eat = eat



     def introduce(self):
               print("Ismi", self.name)
               print("Yoshi", self.age)
               print("Rangi", self.color)
            #    print("Ovozi", self.sound)
            #    print("Ovqat", self.eat)

          
     def make_sound(self):
           print("Ovozi", self.sound)


     def ovqat(self):
           print("Ovqati", self.eat)

hayvon1 = hayvon("Dog", 9, "qora", "vovov", "gosh")
hayvon1.introduce()
hayvon1.make_sound()
hayvon1.ovqat()

hayvon2 = hayvon("Cat", 5, "qora-oq", "miu miu", "sasiska")
hayvon2.introduce()
hayvon2.make_sound()
hayvon2.ovqat()

hayvon3 = hayvon("Cow", 3, "qora-oq", "muuuuu", "o't")
hayvon3.introduce()
hayvon3.make_sound()
hayvon3.ovqat()