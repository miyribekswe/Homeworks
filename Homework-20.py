#T-1
son = 1

while son <= 10:
    print(son)
    son += 1


#T-2
son = 1

while son <= 20:
    if son % 2 == 0:
        print(son)
    son += 1


#T-3
son = 1

while son <= 5:
    print(f"{son} ning kvadrati: {son ** 2}")
    son += 1
#T-4
son = 10

while son >= 1:
    print(son)
    son -= 1


#T-5
while True:
    son = int(input("Son kiriting: "))

    if son > 0:
        print("Musbat son")
    elif son < 0:
        print("Manfiy son")
    else:
        print("Nol")
        print("Dastur tugadi!")
        break


#T-6
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]

for ism in names:
    if ism == "Sardor":
        break
    print(ism)


#T-7
numbers = [5, -3, 8, -1, 10, 4]

for son in numbers:
    if son < 0:
        continue
    print(son)
#T-8
numbers = [10, 20, 30, 50, 40, 15]

yigindi = 0

for son in numbers:
    yigindi += son
    print(yigindi)

    if yigindi > 100:
        print("Yig'indi 100 dan oshdi!")
        break


#T-9
while True:
    print("1. Salom")
    print("2. Chiqish")

    tanlov = input("Tanlang: ")

    if tanlov == "1":
        print("Salom!")

    elif tanlov == "2":
        print("Dastur tugadi!")
        break


#T-10
sonlar = [10, -5, 20, 0, 30, -8, 40]

for son in sonlar:
    if son < 0:
        continue

    if son == 0:
        break

    print(son)
