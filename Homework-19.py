# T-1
login = "admin"

if login == "admin":
    print("Xosh keldińiz")
else:
    print("Login qáte!")


# T-2
num = -15

if num > 0:
    print("Ulken")
elif num < 0:
    print("Kishi")
else:
    print("No")


# T-3
num = 24

if num % 2 == 0:
    print("Jup san")
else:
    print("Taq san")


# T-4
age = 16

if age >= 0 and age <= 12:
    print("Bala")
elif age >= 13 and age <= 17:
    print("Jas óspirim")
elif age >= 18 and age <= 59:
    print("Ulken")
else:
    print("Kekse")


# T-5
txt = "Programming"

if len(txt) > 10:
    print("Uzın tekst")
elif len(txt) > 5:
    print("Ortasha tekst")
else:
    print("Qısqa tekst")


# T-6
temp = 25

if temp < 0:
    print("Suwıq")
elif temp <= 20:
    print("Salqın")
elif temp <= 35:
    print("Jıllı")
else:
    print("Issı")


# T-7
fruits = ["Olma", "Anor", "Uzum", "Banan"]

if len(fruits) > 5:
    print("Kóp element")
elif len(fruits) >= 3:
    print("Ortasha")
else:
    print("Kem element")


# T-8
parol = "python12345"

if len(parol) > 12:
    print("Kúshli parol")
elif len(parol) >= 8:
    print("Ortasha parol")
else:
    print("Kúshsiz parol")


# T-9
numbers = [10, 20, 30, 15]

if max(numbers) > 100:
    print("Ulken")
elif max(numbers) > 50:
    print("Ortasha")
else:
    print("Kishi qosiǵi")


# T-10
login = "admin"
parol = "12345"

if login == "admin":
    if parol == "12345":
        print("Xosh keldińiz")
    elif parol == "":
        print("Parol naduris!")
    else:
        print("Login xato!")
else:
    print("Login xato!")


# T-11
product = True
price = 150000

if product:
    if price < 100000:
        print("Qimmat mahsulot")
    elif price > 100000 and price < 1000000:
        print("Arzan mahsulot")
    else:
        print("Mahsulot mavjud emes")
else:
    print("Mahsulot mavjud emes")


# T-12
username = "python"
password = "123456"
role = "admin"

if username == "python":
    if password == "123456":
        if role == "admin":
            print("Admin panel")
        else:
            print("Paydalanıwshı paneli")
    else:
        print("Parol naduris")
else:
    print("Paydalanıwshı tabılmadı")


# T-13
numbers = [2, 5, 8, 11, 14]

for i in numbers:
    if i % 2 == 0:
        print(i, "- Jup")
    else:
        print(i, "- Taq")


# T-14
numbers = [10, -5, 0, 25, -8]

for i in numbers:
    if i > 0:
        print(i, "- Musbat")
    elif i < 0:
        print(i, "- Manfiy")
    else:
        print(i, "- Nol")


# T-15
fruits = ["Olma", "Banan", "Uzum", "Olma"]

for i in fruits:
    if i == "Olma":
        print("Olma - Qızıl meva")
    elif i == "Banan":
        print("Banan - Sarıq meva")
    else:
        print(i, "- Boshqa meva")


# T-16
names = ["Ali", "Muhammad", "Vali", "Abdulloh"]

for i in names:
    if len(i) > 7:
        print(i, "- Uzın ism")
    elif len(i) >= 4:
        print(i, "- Ortasha ism")
    else:
        print(i, "- Qısqa ism")


# T-17
students = ["Vali", "Sardor", "Aziz"]

if "Ali" in students:
    print("Ali qoshildi")
else:
    students.append("Ali")
    print(students)


# T-18
fruits = ["Olma", "Banan", "Uzum", "Anor"]

if "Banan" in fruits:
    fruits.remove("Banan")
    print("Banan ochirildi")
    print(fruits)
else:
    print("Banan tabılmadı")


# T-19
names = ["Ali", "Vali", "Muhammad", "Aziz", "Abdulloh"]

for i in names[:]:
    if len(i) < 3 or len(i) > 7:
        names.remove(i)

print(names)


# T-20
logins = ["user", "admin", "test"]
passwords = ["111", "12345", "222"]

login = input("Login: ")
parol = input("Parol: ")

if login in logins:
    index = logins.index(login)

    if passwords[index] == parol:
        if login == "admin":
            print("Admin tizimga kirdi")
        else:
            print("Oddiy foydalanuvchi")
    else:
        print("Admin paroli xato")
else:
    print("Oddiy login boldi")


# T-21
names = ["Ali", "Muhammad", "Sardor", "Abdulloh"]
result = []

for i in names:
    if len(i) > 8:
        print(i, "- Juda uzın ism")
        result.append(i)
    elif len(i) >= 5:
        print(i, "- Ortasha ism")
    else:
        print(i, "- Qısqa ism")

print(result)


# T-22
products = ["Olma", "Banan", "Uzum", "Anor"]

if "Olma" in products:
    print("Olma tabıldı")
    print("Olma sonı:", products.count("Olma"))
elif len(products) > 10:
    print("Onan kóp tawar")
elif "Olma" not in products:
    print("Olma kam")
else:
    print("Boshqa mahsulot")
