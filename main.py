import random

kucuk_harfler = ("abcdefghiklmnoprstuvyz")
buyuk_harfler = ("ABCCDEFGHİKLMNOPRSTUVYZ")
rakamlar = ("0123456789")
semboller = ("é!'^+%&/()=?}]][{½$#£><")

tum_karakterler = kucuk_harfler+buyuk_harfler+semboller+rakamlar

#print("kac karakterli bir sifre istiyorsunuz")
sifre_uzunlugu = int(input("kac karakterli bir sifre istiyorsunuz"))

sifre = ""

for i in range(sifre_uzunlugu):
    secilen_karakter =random.choice(tum_karakterler)
    sifre = sifre + secilen_karakter


print(sifre)
