from palga_funktsioonid import *

while True:
    print("""
--- MENÜÜ ---
1 - Lisa Andmeid
2 - Kustuta Andmeid
3 - Suurim palk
4 - Vaiksem palk
5 - Jarjesta palk
6 - Vordsed palgad
7 - Palga otsing
8 - Exit
""")
    valik = input("Tee valik: ")
    if valik == "1":
        lisa_andmeid()        
    elif valik == "2":
        kustuta_andmeid()     
    elif valik == "3":        
        suurim_palk()        
    elif valik == "4":
        vaiksem_palk()
    elif valik == "5":
        jarjesta_palgad()
    elif valik == "6":
        vordsed_palgad()
    elif valik == "7":
        palga_otsing()
    elif valik == "8":
        print("Programm lõpetatud")
        break
    else:
        print("Vale valik!")
