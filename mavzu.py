def harajat_qoshish():
    a = str(input("Mahsulot nomini kiritng: "))
    b = int(input("harajatini kiring: "))
    print(a, b)

    with open("ali.txt", "a") as f:
        f.write(f"\n{a}-{b}")
print(harajat_qoshish())