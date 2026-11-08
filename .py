#yol1
maaş_Ali=5000
maaş_Ahmet=4000
vergi=0.27
print(maaş_Ali-(maaş_Ali*0.27))
print(maaş_Ahmet-(maaş_Ahmet*0.27))

#yol2
print(5000-(5000*0.27))
print(4000-(4000*0.27))

#yol3(değişken tanımlama)
alinan_ucret=float(input("alinan ucreti giriniz"))
vergi=0.27
maas=alinan_ucret-alinan_ucret*vergi
print(maas)
print(maas==5000)


x,y,z,t=(1,2,3,4)
print((x+z)*(y+t)) #değişkenleri toplu yazma 

#ÖRNEKLER
#örnek1
ad,soyad,cinsiyet,tc,dogum_yili,adres_bilgisi=("melis","cakan","kadın",154487999778,2008,"kocaeli")
print(ad+" "+soyad)
yas=2026-dogum_yili
print(yas)
print(cinsiyet,tc,adres_bilgisi)

#örnek2
siparis1,siparis2,siparis3=(110,1100.5,356.95)
total=siparis1+siparis2+siparis3
print(total)






    



        
