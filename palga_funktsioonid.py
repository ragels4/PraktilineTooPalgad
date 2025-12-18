import random
import string

inimesed = []
palgad = []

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
         
def suurim_palk(): # 3 Suurim palk
    if len(palgad) == 0:
        print("Palgaandmeid pole. Lisa andmeid kõigepealt.")
        return

    max_palk = max(palgad)
    print(f"Suurim palk on {max_palk} €")
    print("Seda saavad:")
    for i in range(len(palgad)):
        if palgad[i] == max_palk:
            print(inimesed[i])

def vaiksem_palk(): # 4 Vaiksem palk
    if len(palgad) == 0:
        print("Palgaandmeid pole. Lisa andmeid kõigepealt.")
        return

    min_palk = min(palgad)
    print(f"Väikseim palk on {min_palk} €")
    print("Seda saavad:")
    for i in range(len(palgad)):
        if palgad[i] == min_palk:
            print(inimesed[i])

def jarjesta_palgad(): # 5 Vaiksem palk
    if len(palgad) == 0:
        print("Palgaandmeid pole. Lisa andmeid kõigepealt.")
        return

    andmed = list(zip(inimesed, palgad))

    print("Kasvavas järjekorras:")
    for nimi, palk in sorted(andmed, key=lambda x: x[1]):
        print(f"{nimi} - {palk} €")

    print()

    print("Kahanevas järjekorras:")
    for nimi, palk in sorted(andmed, key=lambda x: x[1], reverse=True):
        print(f"{nimi} - {palk} €")


def vordsed_palgad(): # 6 Vordsed palgad
    leitud = False

    for palk in set(palgad):
        nimed = []

        for i in range(len(palgad)):
            if palgad[i] == palk:
                nimed.append(inimesed[i])

        if len(nimed) > 1:
            leitud = True
            print(f"Palk {palk} € saavad {len(nimed)} inimest:")
            for nimi in nimed:
                print(f" - {nimi}")
            print()

    if not leitud:
        print("Võrdse palgaga inimesi ei leitud.")

def palga_otsing(): # 7 Palga otsing
    nimi = input("Sisesta otsitav nimi: ")
    leitud = False

    for i in range(len(inimesed)):
        if inimesed[i].lower() == nimi.lower():
            print(f"{inimesed[i]} palk on {palgad[i]} €")
            leitud = True

    if not leitud:
        print("Sellise nimega inimest ei leitud.")


