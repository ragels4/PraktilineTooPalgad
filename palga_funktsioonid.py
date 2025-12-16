import random
import string

inimesed = ["A", "B", "C", "D", "E", "F"]
palgad = [1000, 1200, 2500, 800, 750, 1200]

def lisa_andmeid():  # 1 Lisa Andmeid
    kogus = int(input("Mitu inimest soovid lisada? "))
    for n in range(kogus):
        nimi = input(f"Sisesta {n+1}. inimese nimi: ")
        palk = int(input(f"Sisesta {nimi} palk: "))
        inimesed.append(nimi)
        palgad.append(palk)
    print("Andmed lisatud!")

def kustuta_andmeid():  # 2 Kustuta Andmeid
    nimi = input("Sisesta kustutatava isiku nimi: ")
    leidub = False
    i = 0
    while i < len(inimesed):
        if inimesed[i] == nimi:
            del inimesed[i]
            del palgad[i]
            leidub = True
        else:
            i += 1
    if leidub:
        print(f"Isik(d) nimega '{nimi}' kustutatud.")
    else:
        print(f"Isikut nimega '{nimi}' ei leitud.")
