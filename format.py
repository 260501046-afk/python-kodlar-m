name="furkan" 
surname="cakan"
print("my name is {1} {0}".format(name,surname))
print("my surname is {}".format(surname))




result=200/700 #float
print("the result is {r:10.6}".format(r=result))
print(f"the result is {result}")










website="http://www.sadikturan.com"
course="python kursu:baştan sona python programlama rehberiniz (40 saat)"
#"course karakter dizisinde kaç karakter bulunmaktadır?"
print(len(course))
#website içinden www karakterlerini alın.
print(website[7:10])
#website içinden com karakterini alın.
print(website[-3:])
#course dan ilk 15 ve son 15
print(course[:15])
print(course[-15:])
#course tersten yazdır
print(course[::-1])





#name,surname,age,job="bora","yılmaz",19,"mühendis"
name,surname,age,job=("furkan","kaplan",19,"mühendis")
print("benim adım {0} {1},yaşım {2} ve mesleğim {3}".format(name,surname,age,job))









#helloword w yi W olarak değiştir
harf_degistir="W"
print("Hello {}ord".format(harf_degistir))
s="hello word"
s=s[0:6] + "W"+ s[7:]
print(s)
#abcyi üçkez yazdır
harf="abc"
print("abc{0}{0}".format(harf))


kelime=input("bir kelime giriniz:")
ters_kelime=(kelime[::-1])
print("ters kelime:",ters_kelime)
print("aynı mı?",ters_kelime==kelime)
,























