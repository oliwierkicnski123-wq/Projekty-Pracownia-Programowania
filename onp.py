operatory = ['+', '-', '*', '/']

def czy_liczba(t):
    return t not in operatory and t != '(' and t != ')'

def priorytet(op):
    if op == '+' or op == '-':
        return 1
    if op == '*' or op == '/':
        return 2
    
    return 0

def podziel_na_tokeny(wyrazenie):
    tokeny = []
    liczba = ''

    for znak in wyrazenie:
        if znak in '0123456789.':
            liczba = liczba + znak
        elif znak in '+-*/() ':
            if liczba != '' and liczba != '-':
                tokeny.append(liczba)
                liczba = ''

            if znak == ' ':
                continue

            if znak == '-' and liczba == '' and (len(tokeny) == 0 or tokeny[-1] in operatory or tokeny[-1] == '('):
                liczba = '-'
            elif liczba == '-':
                raise ValueError('Bledne uzycie minusa (minus musi stac przed liczba)')
            else:
                tokeny.append(znak)
        else:
            raise ValueError('Niedozwolony znak: ' + znak)

    if liczba == '-':
        raise ValueError('Wyrazenie nie moze konczyc sie minusem')
    if liczba != '':
        tokeny.append(liczba)

    return tokeny

def sprawdz(tokeny):
    if len(tokeny) == 0:
        raise ValueError('Puste wyrazenie')

    nawiasy = 0
    poprzedni = ''


    for t in tokeny:
        if czy_liczba(t):
            if t.count('.') > 1 or t == '.' or t == '-.':
                raise ValueError('Niepoprawna liczba: ' + t)
            if poprzedni != '' and (czy_liczba(poprzedni) or poprzedni == ')'):
                raise ValueError('Brakuje operatora przed ' + t)
        elif t == '(':
            nawiasy = nawiasy + 1
            if poprzedni != '' and (czy_liczba(poprzedni) or poprzedni == ')'):
                raise ValueError('Brakuje operatora przed nawiasem')
        elif t == ')':
            nawiasy = nawiasy - 1
            if nawiasy < 0:
                raise ValueError('Nieprawidlowe nawiasy')
            if poprzedni == '(' or poprzedni in operatory:
                raise ValueError('Brakuje liczby przed )')
        else:
            if poprzedni == '' or poprzedni == '(' or poprzedni in operatory:
                raise ValueError('Brakuje liczby przed operatorem ' + t)
        poprzedni = t

    if nawiasy != 0:
        raise ValueError('Nieprawidlowe nawiasy')
    if poprzedni in operatory:
        raise ValueError('Wyrazenie nie moze konczyc sie operatorem')

def na_onp(tokeny):
    wynik = []
    stos = []

    for t in tokeny:
        if czy_liczba(t):
            wynik.append(t)
        elif t == '(':
            stos.append(t)
        elif t == ')':
            while stos[-1] != '(':
                wynik.append(stos.pop())
            stos.pop()
        else:
            while len(stos) > 0 and stos[-1] != '(' and priorytet(stos[-1]) >= priorytet(t):
                wynik.append(stos.pop())
            stos.append(t)

    while len(stos) > 0:
        wynik.append(stos.pop())

    return wynik


def oblicz(onp):
    stos = []

    for t in onp:
        if czy_liczba(t):
            stos.append(float(t))
        else:
            b = stos.pop()
            a = stos.pop()
            if t == '+':
                stos.append(a + b)
            elif t == '-':
                stos.append(a - b)
            elif t == '*':
                stos.append(a * b)
            elif t == '/':
                if b == 0:
                    raise ValueError('Nie mozna dzielic przez zero!')
                stos.append(a / b)

    return stos[0]


print('Kalkulator ONP')
print('Wpisz "koniec" zeby wyjsc')

while True:
    wyrazenie = input('Podaj wyrazenie: ')
    if wyrazenie == 'koniec':
        break

    try:

        tokeny = podziel_na_tokeny(wyrazenie)
        sprawdz(tokeny)
        onp = na_onp(tokeny)
        wynik = oblicz(onp)

        wynik = round(wynik, 10)
        if wynik == int(wynik):
            wynik = int(wynik)

        print('Postac ONP:', ' ',onp)
        print('Wynik:', wynik)
    except ValueError as blad:
        print('Blad:', blad)