def nazev(radek):
    print(radek)
    pole=radek.split(';')
    ID=pole [0]
    prospech=int(pole[1])
    cestina=int(pole[2])
    matika=int(pole[3])
    body=0.5*prospech+1.1*cestina+1.2*matika
    print(ID,body)
with open("data_primacky.txt.py","r") as f:
    radky = f.readlines()
print(radky)
for i in radky:
    nazev(i)


nazev("123;2;1;3")