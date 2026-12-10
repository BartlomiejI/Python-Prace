def rozdziel(tekst):
    elementy = []
    i = 0
    while i < len(tekst):
        znak = tekst[i]
        if znak == " ":
            i += 1
        elif znak in "+-*/()":
            ujemny = znak == "-" and (not elementy or elementy[-1] in "+-*/(") # sprawdza po krótce czy minus oznacza liczbe ujemna
            if ujemny:
                i += 1
                liczba = "-"
                while i < len(tekst) and (tekst[i].isdigit() or tekst[i] == "."):
                    liczba += tekst[i]
                    i += 1
                if liczba == "-" or liczba.count(".") > 1 or liczba == "-.": # odrzuca jesli jest blędny zapis liczby ujemnej
                    return None
                elementy.append(liczba)
            else:
                elementy.append(znak)
                i += 1
        elif znak.isdigit() or znak == ".":
            liczba = ""
            while i < len(tekst) and (tekst[i].isdigit() or tekst[i] == "."):
                liczba += tekst[i]
                i += 1
            if liczba == "." or liczba.count(".") > 1: # odrzuca jedna kropke lub wiele kropek
                return None
            elementy.append(liczba)
        else:
            return None
    return elementy if elementy else None


def na_onp(elementy):
    waga = {"+": 1, "-": 1, "*": 2, "/": 2}
    wyjscie = []
    stos = []
    poprzedni_op = True

    for el in elementy:
        if el == "(":
            stos.append(el)
            poprzedni_op = True
        elif el == ")":
            while stos and stos[-1] != "(":
                wyjscie.append(stos.pop())
            if not stos:
                return None
            stos.pop()
            poprzedni_op = False
        elif el in "+-*/":
            if poprzedni_op:
                return None
            while stos and stos[-1] in waga and waga[stos[-1]] >= waga[el]:  # zdejmij operatory o wyzszym lub równym priorytecie
                wyjscie.append(stos.pop())
            stos.append(el)
            poprzedni_op = True
        else:
            if not poprzedni_op:
                return None
            wyjscie.append(el)
            poprzedni_op = False

    if poprzedni_op:
        return None
    while stos:
        if stos[-1] in "()":
            return None
        wyjscie.append(stos.pop())
    return wyjscie


def policz(onp):
    stos = []
    for el in onp:
        if el in "+-*/":
            if len(stos) < 2:
                return None
            b = stos.pop()
            a = stos.pop()
            if el == "+":
                stos.append(a + b)
            elif el == "-":
                stos.append(a - b)
            elif el == "*":
                stos.append(a * b)
            elif el == "/":
                if b == 0:
                    return "zero"
                stos.append(a / b)
        else:
            stos.append(float(el) if "." in el else int(el))
    return stos[0] if len(stos) == 1 else None


while True:
    wpis = input("Wejście: ")
    if not wpis.strip():
        continue
    if wpis.strip() == "koniec":
        break
    el = rozdziel(wpis)
    onp = na_onp(el) if el else None
    if not onp:
        print("Błąd")
        continue
    wynik = policz(onp)
    if wynik == "zero":
        print("Błąd: dzielenie przez zero.")
    elif wynik is None:
        print("Błąd: niepoprawne wyrażenie.")
    else:
        print("Postać ONP:", " ".join(onp))
        print("Wynik:", wynik)
