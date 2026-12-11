def carpma(x):
    return lambda y: x * y

ikiyle_carp = carpma(2)
ucle_carp = carpma(3)
print(ikiyle_carp(18), ucle_carp(18))
import math


def karesini_al(x):
    return x ** 2
sayilar = list(range(1,6))
print(sayilar)
for index in range(len(sayilar)):
    sayilar[index] = karesini_al(sayilar[index])
print(sayilar)

sayilar = list(range(1,6))
sayilar = list(map(karesini_al, sayilar))
print(sayilar)

def cift_filtrele(x):
    # if x % 2 == 0:
    #     return x
    # else:
    #     return None
    return x if x % 2 == 0 else None
sayilar = list(range(1,11))
print(list(filter(cift_filtrele, sayilar)))
print(list(map(cift_filtrele, sayilar)))

sayilar = list(range(1,11))
print(list(map(lambda x: x**2, sayilar)))

#Alıştırma 1: Verilen bir listedeki sayıların ortalamasını hesaplayan bir lambda ifadesi yazınız.
a= int(input("Enter the first number: "))
b= int(input("Enter the second number: "))
sayilar_list = list(range(a,b))
print(sayilar_list)
ortalama = lambda l: sum(l)/ len(l)
print(ortalama(sayilar_list))

#Alıştırma 2: Verilen bir liste içindeki tek sayıları filtreleyen bir lambda ifadesi yazın.
a= int(input("Enter the first number: "))
b= int(input("Enter the second number: "))
def tek_filtr(x):
    return x if x % 2 != 0 else None
sayilar_list = list(range(a,b))
print(list(filter(tek_filtr, sayilar_list)))

#Alıştırma 3: Verilen bir liste içindeki negatif sayıları filtreleyen bir lambda ifadesi yazın.

a= int(input("Enter the first number: "))
b= int(input("Enter the second number: "))
sayilar_list = list(range(a,b))
def negatif_bul(x):
    return x if x < 0 else None
print(list(filter(negatif_bul, sayilar_list)))

#Alıştırma 4: Verilen listenin elemanları olan tuple'ları sayılara göre büyükten küçüğe sıralayınız.
unsorted_list = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]

sorted_list = sorted(
    unsorted_list,
    key=lambda ders: ders[1],  # Sıralamada puanı kullan
    reverse=True              # Büyükten küçüğe sırala
)

print(sorted_list)

#Alıştırma 1: math modülünü kullanarak verilen listenin karekökünü hesaplayan fonksiyon yazınız.
numbers = [1, 5, 8, 9, 11, 7]
result = list(map(lambda x: math.sqrt(x), numbers))
print(result)

#Alıştırma 2: Verilen listedeki elemanların tek mi çift mi olduklarını liste olarak yazdırınız. (map ve lambda kullanınız.)
numbers = [1, 5, 8, 9, 11, 7]
result = list(map(lambda x: "Çift" if x % 2 == 0 else "Tek", numbers))
print(result)

#

