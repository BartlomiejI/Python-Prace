def rozdziel(tekst):
    elementy = []
    i = 0
    dlugosc = len(tekst)
    
    while i < dlugosc:
        znak = tekst[i]
        if znak == " ":
            i += 1
            continue
            
        if znak in "+-*/()":
            if znak == "-":
                jest_ujemna = False
                if not elementy:
                    jest_ujemna = True
                else:
                    ostatni = elementy[-1]
                    if ostatni in "+-*/(":
                        jest_ujemna = True
                
                if jest_ujemna:
                    i += 1
                    if i < dlugosc and (tekst[i].isdigit() or tekst[i] == '.'):
                        liczba = "-"
                        while i < dlugosc and (tekst[i].isdigit() or tekst[i] == '.'):
                            liczba += tekst[i]
                            i += 1
                        elementy.append(liczba)
                    else:
                        return None
                    continue
            
            elementy.append(znak)
            i += 1
        elif znak.isdigit() or znak == '.':
            liczba = ""
            while i < dlugosc and (tekst[i].isdigit() or tekst[i] == '.'):
                liczba += tekst[i]
                i += 1
            elementy.append(liczba)
        else:
            return None
            
    return elementy

def na_onp(elementy):
    waga = {'+': 1, '-': 1, '*': 2, '/': 2}
    wyjscie = []
    stos = []
    
    for el in elementy:
        if el not in "+-*/()":
            wyjscie.append(el)
        elif el in "+-*/":
            while stos and stos[-1] in "+-*/" and waga.get(stos[-1], 0) >= waga.get(el, 0):
                wyjscie.append(stos.pop())
            stos.append(el)
        elif el == '(':
            stos.append(el)
        elif el == ')':
            while stos and stos[-1] != '(':
                wyjscie.append(stos.pop())
            if not stos:
                return None
            stos.pop()
            
    while stos:
        top = stos.pop()
        if top in "()":
            return None
        wyjscie.append(top)
        
    return wyjscie

def policz(onp):
    stos = []
    
    for el in onp:
        if el not in "+-*/":
            if '.' in el:
                stos.append(float(el))
            else:
                stos.append(int(el))
        else:
            if len(stos) < 2:
                return None
            b = stos.pop()
            a = stos.pop()
            
            if el == '+':
                stos.append(a + b)
            elif el == '-':
                stos.append(a - b)
            elif el == '*':
                stos.append(a * b)
            elif el == '/':
                if b == 0:
                    return "Błąd: Dzielenie przez zero!"
                stos.append(a / b)
                
    if len(stos) != 1:
        return None
    return stos[0]

def main():
    print("Kalkulator ONP")
    print("Wpisz 'koniec', aby wyjść.\n")
    
    while True:
        wpis = input("Wejście: ")
        if not wpis:
            continue
        if wpis.strip().lower() == 'koniec':
            break
            
        tokeny = rozdziel(wpis)
        if tokeny is None:
            print("BŁĄD: Nieprawidłowe wyrażenie lub znaki!\n")
            continue
            
        kolejnosc = na_onp(tokeny)
        if kolejnosc is None:
            print("BŁĄD: Błędne nawiasy lub składnia!\n")
            continue
            
        wynik = policz(kolejnosc)
        if wynik == "Błąd: Dzielenie przez zero!":
            print(f"Wynik: {wynik}\n")
        elif wynik is None:
            print("BŁĄD: Nieprawidłowe wyrażenie!\n")
        else:
            print(f"Postać ONP: {' '.join(kolejnosc)}")
            print(f"Wynik:      {wynik}\n")

if __name__ == "__main__":
    main()