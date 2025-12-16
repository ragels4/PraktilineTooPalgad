from palga_funktsioonid import *

while True:
    print("""
--- MENÜÜ ---
1 - Lisa Andmeid
2 - Kustuta Andmeid

""")
    valik = input("Tee valik: ")
    if valik == "1":
        lisa_andmeid()        # 1
    elif valik == "2":
        kustuta_andmeid()     # 2
        print("Programm lõpetatud")
        break
    else:
        print("Vale valik!")