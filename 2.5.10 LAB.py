word = input("Bulmak istediğiniz sözcüğü girin: ").upper()
strn = input("Aramak istediğiniz stringi girin: ").upper()

bulundu = True
start = 0

# Aradığımız sözcükteki her harfi sırayla kontrol ediyoruz
for harf in word:
    # Harfi, en son bulduğumuz konumdan (start) itibaren arıyoruz
    pos = strn.find(harf, start)
    
    # Eğer harf bulunamazsa find() -1 döndürür
    if pos < 0:
        bulundu = False
        break
    
    # Bir sonraki harfi aramaya bu harfin bulunduğu yerin bir sağından devam ediyoruz
    start = pos + 1

if bulundu:
    print("Evet")
else:
    print("Hayır")
