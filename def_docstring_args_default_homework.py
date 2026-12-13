
#1
def qaytim(berildi, narx):
    """Xaridorga qaytariladigan pulni hisoblaydi."""
    return berildi - narx

print(qaytim(50_000, 37_000))
print(qaytim.__doc__)


#2
def navbat(*xaridorlar):
    for ism in xaridorlar:
        print(f"Navbatda: {ism}")

navbat("Ali", "Vali", "Gul")


#3
def arzonlar(*narxlar):
    return [narx for narx in narxlar if narx < 10_000]

print(arzonlar(4_000, 15_000, 7_000, 20_000))
print(arzonlar(12_000))


#4
def salomlash(ism, vaqt="Xayrli kun"):
    print(f"{vaqt}, {ism}")

salomlash("Ali")
salomlash("Vali", "Xayrli tong")


#5
def narx_hisobla(narx, soni=1, aksiya=False):
    summa = narx * soni

    if aksiya and soni >= 3:
        summa -= narx

    return summa

print(narx_hisobla(5_000))
print(narx_hisobla(5_000, 3))
print(narx_hisobla(5_000, 3, True))
print(narx_hisobla(5_000, 2, True))


#6
def ortacha(*narxlar):
    """Narxlarning o'rtachasini hisoblaydi."""
    if not narxlar:
        return 0

    jami = 0
    for narx in narxlar:
        jami += narx

    return jami / len(narxlar)


#7
def chek(*narxlar, chegirma=0):
    summa = 0

    for narx in narxlar:
        summa += narx

    return summa - summa * chegirma // 100

print(chek(10_000, 5_000))
print(chek(10_000, 5_000, chegirma=20))


#8
ombor = {"non": 20, "sut": 5, "choy": 0}

def sotish(*mahsulotlar, soni=1):
    for mahsulot in mahsulotlar:
        try:
            if mahsulot not in ombor:
                print(f"{mahsulot} omborda yo'q")
            elif ombor[mahsulot] >= soni:
                ombor[mahsulot] -= soni
                print(f"{mahsulot} sotildi, qoldi: {ombor[mahsulot]}")
            else:
                print(f"{mahsulot} yetarli emas")

        except Exception:
            print("Xatolik yuz berdi")

sotish("non", "choy", "olma")
sotish("sut", soni=5)


#9
def f(a, b=2):
    return a + b

print(f(5))


#10
# C


#11
def f(*x):
    jami = 0
    for son in x:
        jami += son
    return jami

print(f(1_000, 2_000, 3_000))


#12
# B


#13
# To'g'ri chaqirish:
# f(100, 200, chegirma=10)
