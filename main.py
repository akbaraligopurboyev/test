# mowna = {"ism" : "BMW",
#          "yosh" : 2026,
#          "shahhar" : "Germaniya",
#          "rangi" : "qora",
#          "Narhi" : "840.000$"}


# print(mowna.keys())
# print(mowna.values())

# for kalit, qiymat in mowna.items():
#     print(kalit, qiymat)




jurnal = {"Muhammad ali" : 9,
          "Ali" : 10,
          "Ahror" : 8,
          "James" : 4,
          "Murodjon" : 2}

eng_kattasi = max(jurnal.values())
eng_kichigi = min(jurnal.values())

for katta, baho in jurnal.items():
    if baho == eng_kattasi:
        print(katta, baho)
    elif baho == eng_kichigi:
        print(katta, baho)








