import json

class Hesap:

    def __init__(self, ad, hesap_no , bakiye = 0):
        self.ad = ad
        self.hesap_no = hesap_no
        self.bakiye = bakiye
        self.gecmis = []

    def para_yatir(self, miktar):

        if miktar <= 0:
            print("Hata! Negatif tutar girilemez.")
        else:
            self.bakiye += miktar
            self.gecmis.append({"islem": "Para yatirma", "tutar": miktar, "bakiye": self.bakiye})
            print("Para Yatirildi")

    def para_cek(self, miktar):

        if miktar <= 0:
            print("Hata! Negatif tutar alinamaz.")
        elif miktar > self.bakiye:
            print("Yetersiz bakiye!")
        else: 
            self.bakiye = self.bakiye - miktar
            self.gecmis.append({"islem": "Para cekme", "tutar": miktar, "bakiye": self.bakiye})
            print("Para cekildi")

    def bakiye_goster(self):
        print("Ad:" , self.ad)
        print("Hesap no: ", self.hesap_no)
        print("Bakiye: ", self.bakiye)

hesaplar = []

def hesap_acma():
    ad = input("Hesap sahibinin adi: ")
    no = input("Hesap no: ")

    if hesap_bul(no) is not None:
        print("Bu hesap numarasi alinmistir!")
    else:
        yeni_hesap = Hesap(ad, no)
        hesaplar.append(yeni_hesap)
        print("Hesap olusturuldu.")

def hesap_bul(no):
    for hesap in hesaplar:
        if hesap.hesap_no == no:
            return hesap

def hesabi_bulma():
    no = input("Hesap numarisini giriniz: ")
    hesap = hesap_bul(no)

    if hesap is None:
        print("Hesap bulunamadi!")

    for hesap in hesaplar:
        if hesap.hesap_no == no:
            print(f"Ad = {hesap.ad}, No = {hesap.hesap_no}, Bakiye = {hesap.bakiye}" )

def para_yatirma():
    no = input("Hesap numarasi: ")
    hesap = hesap_bul(no)

    if hesap is None:
        print("Hesap bulunamadi!")
    else:
       miktar = float(input("Miktari giriniz: ")) 
       hesap.para_yatir(miktar)

def para_cekme():
    no = input("Hesap numarasi: ")
    hesap = hesap_bul(no)

    if hesap is None:
        print("Hesap bulunamadi!")
    else:
       miktar = float(input("Miktari giriniz: "))
       hesap.para_cek(miktar)


def bakiye_goruntule():
    no = input("Hesap numarasi: ")
    hesap = hesap_bul(no)

    if hesap is  None:
        print("Hesap bulunamadi!")
    else:
        hesap.bakiye_goster()

def gecmis_goster():
    no = input("Hesap numarasi: ")
    hesap = hesap_bul(no)

    if hesap is None:
        print("Hesap bulunamadi!")
    else:
        for islem in hesap.gecmis:
            print("Islem:", islem["islem"])
            print("Tutar:", islem["tutar"])
            print("Bakiye:", islem["bakiye"])
            

def kaydet():
    veriler = []

    for hesap in hesaplar:
        veriler.append({"ad":hesap.ad , "hesap_no":hesap.hesap_no, "bakiye": hesap.bakiye, "islem_gecmisi": hesap.gecmis})

    with open("hesaplar.json", "w") as dosya:
        json.dump(veriler , dosya)

def yukle():
    with open("hesaplar.json", "r") as dosya:
        veriler = json.load(dosya)

        for veri in veriler:
            hesap = Hesap(veri["ad"],veri["hesap_no"],veri["bakiye"])
            hesap.gecmis = veri["islem_gecmisi"]
            hesaplar.append(hesap)

def para_transferi():
    gonderen_no = input("Gonderen hesap no: ")
    alici_no = input("Alici hesap no: ")
    miktar = float(input("Miktari giriniz: "))

    gonderen = hesap_bul(gonderen_no)
    alici = hesap_bul(alici_no)

    gonderen.bakiye -= miktar
    alici.bakiye += miktar

kaydet()
yukle()

while True:
    print("BANKA HESAP YONETIMI: ")
    print("-----------------------------")
    print("1 - Hesap ac")
    print("2 - Para yatir")
    print("3 - Para cek")
    print("4 - Bakiye goruntule")
    print("5 - Islem gecmisi")
    print("6 - Para transferi")
    print("7 - Hesabimi bul")
    print("8 - Cikis")

    secim = int(input("Seciminiz: "))

    if secim == 1:
        print("-------------------------")
        hesap_acma()
        kaydet()

    elif secim == 2:
        print("-------------------------")
        para_yatirma()

    elif secim == 3:
        print("-------------------------")
        para_cekme()

    elif secim == 4:
        print("-------------------------")
        bakiye_goruntule()

    elif secim == 5:
        print("-------------------------")
        gecmis_goster()

    elif secim == 6:
        print("-------------------------")
        para_transferi()

    elif secim == 7:
        print("-------------------------")
        hesabi_bulma()

    elif secim == 8:
        print("-------------------------")
        kaydet()
        break