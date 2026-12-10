# T-1 DRY: Qaytalaniwdı joq etiw

def salomlash(ism):
    print(f"Assalawma aleykum, {ism}!")
    print("Bankomatımızǵa xosh kelipsiz.")

salomlash("Dilmira")
salomlash("Sardor")
salomlash("Kamola")


# T-2 Komissiya (default argument)

def komissiya_hisobla(summa, foiz=1):
    return summa * foiz / 100

print(komissiya_hisobla(200_000))
print(komissiya_hisobla(200_000, 2))


# T-3 Komment jazıw

# pin_tekshir atlı funkciyanı jaratamız
def pin_tekshir(kiritilgan, togri="1234"):
    # Kirgizilgen PIN kodtı tekseremiz
    natija = kiritilgan == togri

    # Nátiyjeni qaytaramız
    return natija


# Birinshi PIN kodtı tekseremiz
print(pin_tekshir("1234"))

# Ekinshi PIN kodtı tekseremiz
print(pin_tekshir("4321"))
# T-4 Pul sheshiw (if/else)

def yech(balans, summa):
    # Eger soralǵan pul balanstagı puldan kóp bolsa
    if summa > balans:
        return "Mablag' jetarli emas"

    # Qalǵan puldı esaplaymız
    else:
        return balans - summa


print(yech(100_000, 120_000))
print(yech(50_000, 30_000))


# T-5 Kartaga jámi qansha pul tústi? (list + for + if)

def tushgan_pul(harakatlar):
    # Jámi puldı 0 den baslaymız
    jami = 0

    # Hár bir háreketti tekseremiz
    for pul in harakatlar:

        # Tek oń sanlardı qosamız
        if pul > 0:
            jami += pul

    # Jámi summanı qaytaramız
    return jami


print(tushgan_pul([50_000, -20_000, 100_000, -5_000, 30_000]))


# T-6 Somdı valyutaǵa ózgertiw (dict + default)

kurslar = {"USD": 12_000, "EUR": 13_000, "RUB": 100}

def ayirbashla(summa, valyuta="USD"):
    # Tańlanǵan valyutanıń kursın alamız
    kurs = kurslar[valyuta]

    # Summanı kursqa bólemiz
    return summa / kurs


print(ayirbashla(120_000))
print(ayirbashla(65_000, "EUR"))
print(ayirbashla(5_000, "RUB"))


# T-7 Bos orınlardı toltırıw

def pin_urinish(pin_lar, togri="1234"):

    # PIN kodlardı birme-bir tekseremiz
    for i in range(len(pin_lar)):

        # Eger PIN kod durıs bolsa
        if pin_lar[i] == togri:

            # Urınıw sanın qaytaramız
            return f"Kirdińiz! Urınısh: {i + 1}"

    # Eger durıs PIN tabılmasa
    return "Karta bloklandı"


print(pin_urinish(["1111", "0000", "1234"]))
print(pin_urinish(["1111", "2222", "3333"]))
#Test
1)B
2)C
3)C
4)C
5)A
