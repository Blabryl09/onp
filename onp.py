priorytet = {"+": 1, "-": 1, "*": 2, "/": 2}  
operatory = ["+", "-", "*", "/"]  
wyrazenie = input("Podaj wyrazenie: ")  
blad = ""  
tokeny = []  
liczba = ""  
for znak in wyrazenie:  
    if znak == " ": 
        if liczba != "": 
            tokeny.append(liczba)  
            liczba = ""  
    elif znak in "0123456789.":  
        liczba = liczba + znak  
    elif znak == "-" and liczba == "" and (len(tokeny) == 0 or tokeny[-1] in operatory or tokeny[-1] == "("):  
        liczba = "-" 
    else:  
        if liczba != "":  
            tokeny.append(liczba)  
            liczba = "" 
        if znak in "+-*/()":  
            tokeny.append(znak)  
        else:  
            blad = "niedozwolony znak: " + znak  
            break  
if liczba != "":  
    tokeny.append(liczba) 
if blad == "":  
    for t in tokeny:  
        if t not in operatory and t != "(" and t != ")":  
            cyfry = 0  
            for c in t:  
                if c in "0123456789":  
                    cyfry = cyfry + 1 
            if t.count(".") > 1 or cyfry == 0:  
                blad = "zle zapisana liczba: " + t  #
onp = []  
stos = []  
if blad == "":  
    for t in tokeny: 
        if t == "(": 
            stos.append(t)  
        elif t == ")":  
            while len(stos) > 0 and stos[-1] != "(":  
                onp.append(stos.pop())  
            if len(stos) == 0:  
                blad = "niepoprawne nawiasy"  
                break
            stos.pop()  
        elif t in operatory:  
            while len(stos) > 0 and stos[-1] != "(" and priorytet[stos[-1]] >= priorytet[t]:  
                onp.append(stos.pop())  
            stos.append(t)  
        else:
            onp.append(t) 

if blad == "": 
    while len(stos) > 0:  
        if stos[-1] == "(":  
            blad = "niepoprawne nawiasy"  
            break  
        onp.append(stos.pop())  
stos = []  

if blad == "":  
    for t in onp: 
        if t in operatory:
            if len(stos) < 2:  
                blad = "bledne wyrazenie"  
                break  
            b = stos.pop()  
            a = stos.pop()  
            if t == "+":  
                stos.append(a + b)
            elif t == "-":  
                stos.append(a - b)
            elif t == "*":  
                stos.append(a * b)
            else:  
                if b == 0:  
                    blad = "dzielenie przez zero"  
                    break  
                stos.append(a / b)
        else: 
            stos.append(float(t)) 
if blad == "" and len(stos) != 1: 
    blad = "bledne wyrazenie"  
if blad != "":  
    print("Blad: " + blad) 
else:  
    wynik = stos[0]  
    if wynik == int(wynik):  
        wynik = int(wynik)  
    print("Postac ONP: " + " ".join(onp))  
    print("Wynik: " + str(wynik))  
