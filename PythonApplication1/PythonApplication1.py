# Varjant 5 

try:  # Lisatud try.
    print("Liigaasta kontroll")  # Parandatud jutumärgid.
    aasta = int(input("Sisesta aasta => "))  # Lisatud int.

    if aasta % 4 == 0 and aasta % 100 != 0 or aasta % 400 == 0:  # Parandatud tingimus.
        print("Liigaasta")
    else:
        print("Tavaline aasta")  # Parandatud taane.

    print()
    print("Kütusekulu")
    km = float(input("Sisesta läbitud kilomeetrid => "))  # Lisatud sulg.
    liitrid = float(input("Sisesta kulunud kütus (l) => "))
    kulu = liitrid / km * 100  # Parandatud valem.
    print("Kulu 100 km kohta:", round(kulu, 1), "l")

    if kulu < 5:
        print("Säästlik auto")
    elif kulu <= 8:  # Parandatud tingimus.
        print("Keskmine kulu")
    else:  # Parandatud else if.
        print("Suur kulu")

    print()
    print("Kohviku arve")
    summa = float(input("Sisesta arve summa => "))
    kaart = input("Kas sul on kliendikaart (jah/ei)? => ")

    if kaart == "jah" or kaart == "JAH":  # Asendatud and sõnaga or.
        summa = summa * 0.9

    print("Maksta:", round(summa, 2), "€")

    if summa >= 30:  # Parandatud võrdlusmärk.
        print("Saad tasuta magustoidu!")
    else:  # Lisatud koolon.
        print("Tasuta magustoiduni on puudu", round(30-summa, 2), "€")  # Lisatud sulg.

except ValueError:  # Lisatud vigase sisendi kontroll.
    print("Vigane sisend!")
except ZeroDivisionError:  # Lisatud nulliga jagamise kontroll.
    print("Kilomeetrite arv ei tohi olla 0!")

    #Varjant 6

    print("Liigaasta kontroll")  # Parandatud jutumärgid.
    aasta = int(input("Sisesta aasta => "))  # Lisatud int.

    if aasta % 4 == 0 and aasta % 100 != 0 or aasta % 400 == 0:  # Parandatud tingimus.
        print("Liigaasta")
    else:
        print("Tavaline aasta")  # Parandatud taane.

    print()
    print("Kütusekulu")
    km = float(input("Sisesta läbitud kilomeetrid => "))  # Lisatud sulg.
    liitrid = float(input("Sisesta kulunud kütus (l) => "))
    kulu = liitrid / km * 100  # Parandatud valem.
    print("Kulu 100 km kohta:", round(kulu, 1), "l")

    if kulu < 5:
        print("Säästlik auto")
    elif kulu <= 8:  # Parandatud tingimus.
        print("Keskmine kulu")
    else:  # Parandatud else if.
        print("Suur kulu")

    print()
    print("Kohviku arve")
    summa = float(input("Sisesta arve summa => "))
    kaart = input("Kas sul on kliendikaart (jah/ei)? => ")

    if kaart == "jah" or kaart == "JAH":  # Asendatud and sõnaga or.
        summa = summa * 0.9

    print("Maksta:", round(summa, 2), "€")

    if summa >= 30:  # Parandatud võrdlusmärk.
        print("Saad tasuta magustoidu!")
    else:  # Lisatud koolon.
        print("Tasuta magustoiduni on puudu", round(30-summa, 2), "€")  # Lisatud sulg.

except ValueError:  # Lisatud vigase sisendi kontroll.
    print("Vigane sisend!")
except ZeroDivisionError:  # Lisatud nulliga jagamise kontroll.
    print("Kilomeetrite arv ei tohi olla 0!")