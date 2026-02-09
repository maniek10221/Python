def oblicz_noclegi(liczba_osob, liczba_dni):
    print("\n--- Obliczanie kosztów noclegów ---")
    try:
        koszt_noclegu = float(input("Jaki jest łączny koszt noclegu za jedną noc (dla wszystkich osób)? [zł] "))
        suma_calkowita = liczba_dni * koszt_noclegu
        koszt_na_osobe = suma_calkowita / liczba_osob

        print(f"Całkowity koszt noclegów: {suma_calkowita:.2f} zł")
        print(f"Koszt na osobę: {koszt_na_osobe:.2f} zł")

        return koszt_na_osobe
    except ValueError:
        print("Podano nieprawidłową wartość. Spróbuj jeszcze raz.")
        return oblicz_noclegi(liczba_osob, liczba_dni)

def oblicz_dojazd(liczba_osob):
    print("\n--- Obliczanie kosztów dojazdu ---")
    print("Wybierz środek transportu:")
    print("1. Samochód (dzielony koszt)")
    print("2. Samolot / Pociąg / Inne (bilet na osobę)")

    wybor = input("\nWybór (1/2): ")

    try:
        if wybor == "1":
            koszt_calkowity = float(input("Podaj łączny koszt dojazdu (paliwo, autostrady, itd.) [zł]: "))
            koszt_na_osobe = koszt_calkowity / liczba_osob
            print(f"Koszt dojazdu na osobę: {koszt_na_osobe:.2f} zł")
            return koszt_na_osobe

        elif wybor == "2":
            koszt_biletu = float(input("Podaj koszt biletu dla jednej osoby [zł]: "))
            print(f"Koszt dojazdu na osobę: {koszt_biletu:.2f} zł")
            return koszt_biletu

        else:
            print("Nieprawidłowy wybór.")
            return oblicz_dojazd(liczba_osob)

    except ValueError:
        print("Podano nieprawidłową wartość. Spróbuj jeszcze raz.")
        return oblicz_dojazd(liczba_osob)

def oblicz_jedzenie(liczba_osob, liczba_dni):
    print("\n--- Obliczanie kosztów jedzenie ---")
    print("Jak chcesz podać koszty?")
    print("1. Koszt dzienny na osobę")
    print("2. Całkowity koszt jedzenie (dla wszystkich osób)")

    wybor = input("\nwybór (1/2): ")

    try:
        if wybor == "1":
            koszt_dzienny = float(input("Podaj koszt jedzenia na osobę na dzień [zł]: "))
            koszt = koszt_dzienny * liczba_dni
            print(f"Całkowity koszt jedzenia na osobę: {koszt:.2f} zł")
            return koszt

        elif wybor == "2":
            koszt_calkowity = float(input("Podaj łączny koszt jedzenia [zł]: "))
            koszt_na_osobe = koszt_calkowity / liczba_osob
            print(f"Koszt jedzenia na osobę: {koszt_na_osobe:.2f} zł")
            return koszt_na_osobe

        else:
            print("Nieprawidłowy wybór.")
            return oblicz_jedzenie(liczba_osob, liczba_dni)

    except ValueError:
        print("Podano nieprawidłową wartość. Spróbuj jeszcze raz.")
        return oblicz_jedzenie(liczba_osob, liczba_dni)


def oblicz_atrakcje():
    print("\n--- Obliczanie kosztów atrakcji ---")
    print("Wpisuj atrakcje i ich koszt (za 1 osobę).")
    print("Aby zakończyć, wpisz 'koniec' jako nazwę atrakcji.")

    suma = 0.0
    while True:
        nazwa = input("\nNazwa atrakcji: ")
        if nazwa.lower() == "koniec":
            break
        try:
            koszt = float(input(f"Koszt '{nazwa}' [zł]: "))
            suma += koszt
        except ValueError:
            print("Niepoprawna wartość. Spróbuj ponownie.")

    print(f"Całkowity koszt atrakcji na osobę: {suma:.2f} zł")
    return suma

def oblicz_dodatkowe():
    print("\n--- Obliczanie dodatkowych wydatków ---")

    suma_dodatkowych = 0.0

    print("wpisuj dodatkowe wydatki (np. pamiątki, ubezpiecznie).")
    print("aby zakończyć, wpisz 'koniec' jako nazwę wydatku.")

    while True:
        nazwa = input("\nNazwa wydatku: ")
        if nazwa.lower() == "koniec":
            break
        try:
            koszt = float(input(f"Koszt '{nazwa}' na osobę [zł]:"))
            suma_dodatkowych += koszt
        except ValueError:
            print("Niepoprawna wartość. Spróbuj ponownie.")

    print(f"Całkowite dodatkowe wydatki na osobę: {suma_dodatkowych:.2f} zł")
    return suma_dodatkowych

def menu():
    print("\n=== Wakacyjny Symulator Wydatków ===")
    print("1. Oblicz koszty noclegów")
    print("2. Oblicz koszty dojazdu")
    print("3. Oblicz koszty jedzenia")
    print("4. Oblicz koszty atrakcji")
    print("5. Oblicz dodatkowe wydatki")
    print("6. Zobacz podsumowanie")
    print("7. Zapisz podsumowanie do pliku")
    print("0. Wyjście")


def main():
    print("=== Wakacyjny Symulator Wydatków ===")
    destynacja = input("Dokąd planujesz jechać? ")

    while True:
        try:
            liczba_osob = int(input("Ile osób jedzie na wakacje? "))
            if liczba_osob <= 0:
                print("Liczba osób musi być większa niż zero.")
                continue
            break
        except ValueError:
            print("Podaj poprawną liczbę całkowitą.")

    while True:
        try:
            liczba_dni = int(input("Na ile dni planujesz wyjazd?"))
            if liczba_dni <= 0:
                print("Liczba dni musi być większa niz zero.")
                continue
            break
        except ValueError:
            print("Podaj poprawną liczbę dni.")

    koszty = {
        "noclegi": 0,
        "dojazd": 0,
        "jedzenie": 0,
        "atrakcje": 0,
        "dodatki": 0
    }

    while True:
        menu()
        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            koszty["noclegi"] = oblicz_noclegi(liczba_osob, liczba_dni)
        elif wybor == "2":
            koszty["dojazd"] = oblicz_dojazd(liczba_osob)
        elif wybor == "3":
            koszty["jedzenie"] = oblicz_jedzenie(liczba_osob, liczba_dni)
        elif wybor == "4":
            koszty["atrakcje"] = oblicz_atrakcje()
        elif wybor == "5":
            koszty["dodatki"] = oblicz_dodatkowe()
        elif wybor == "6":
            suma = sum(koszty.values())
            print(f"\n=== Podsumowanie (koszty na 1 osobę) ===")
            print(f"Cel podróży: {destynacja}")
            for kategoria, wartosc in koszty.items():
                print(f"{kategoria.capitalize()}: {wartosc:.2f} zł")
            print(f"\n💰 Całkowity koszt wakacji na osobę: {suma:.2f} zł\n")

            zapisz = input("Czy chcesz zapisać podsumowanie do pliku? (tak/nie): ").lower()
            if zapisz == "tak":
                nazwa_pliku = f"wakacje_{destynacja.lower().replace(' ', '_')}.txt"
                try:
                    with open(nazwa_pliku, "w", encoding="utf-8") as plik:
                        plik.write("=== PODSUMOWANIE WAKACJI ===\n")
                        plik.write(f"Destynacja: {destynacja}\n")
                        plik.write(f"Liczba osób: {liczba_osob}\n")
                        plik.write(f"Liczba dni: {liczba_dni}\n\n")
                        for kategoria, wartosc in koszty.items():
                            plik.write(f"{kategoria.capitalize()}: {wartosc:.2f} zł\n")
                        plik.write(f"\nSUMA NA OSOBĘ: {suma:.2f} zł\n")
                    print(f"✅ Dane zapisano do pliku: {nazwa_pliku}")
                except Exception as e:
                    print(f"❌ Błąd zapisu do pliku: {e}")
            else:
                print("Podsumowanie nie zostało zapisane.")

            print("Dziękujemy za skorzystanie z symulatora! 🧳")
            break

        elif wybor == "7":
            suma = sum(koszty.values())
            nazwa_pliku = f"wakacje_{destynacja.lower().replace(' ', '_')}.txt"

            try:
                with open(nazwa_pliku, "w", encoding="utf-8") as plik:
                    plik.write("=== PODSUMOWANIE WAKACJI ===\n")
                    plik.write(f"Destynacja: {destynacja}\n")
                    plik.write(f"Liczba osób: {liczba_osob}\n")
                    plik.write(f"Liczba dni: {liczba_dni}\n\n")

                    for kategoria, wartosc in koszty.items():
                        plik.write(f"{kategoria.capitalize()}: {wartosc:.2f} zł\n")
                    plik.write(f"\nSUMA NA OSOBĘ: {suma:.2f} zł\n")

                print(f"Dane zapisano do pliku: {nazwa_pliku}")
            except Exception as e:
                print(f"Błąd zapisu do pliku: {e}")

        elif wybor == "0":
            print("\nZakończenie programu.")
            break
        else:
            print("Nieprawidłowy wybór. Spróbuj ponownie.")


if __name__ == "__main__":
    main()
