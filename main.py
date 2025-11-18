def suma_cifrelor(n: int) -> str:
    suma = 0
    while n > 0:
        suma = suma + n%10
        n = n // 10
    return suma
n = 123
print(f"Suma cifrelor lui {n} este {suma_cifrelor(n)}")



def cmmdc(a: int, b: int) -> str:
    if a == 0 or b == 0:
        return "Eroare"
    while a != b:
        if a > b:
            a = a - b
        elif b > a:
            b = b - a
    return a
a = 12
b = 18
print(f"CMMDC ({a} , {b}) este {cmmdc(a , b)}")



def cmmmc(a: int, b: int) -> str:
    return a * b // cmmdc(a , b)
a = 4
b = 6
print(f"CMMMC ({a} , {b}) = {cmmmc (a , b)}")



def numar_divizori(n: int) -> str:
    divizori = n / 2
    total_divizori = 2
    while divizori > 1:
        if n % divizori == 0:
            total_divizori = total_divizori + 1
        divizori = divizori - 1
    return total_divizori
n = 6
print (f"Numărul de divizori ai lui {n} este {numar_divizori(n)}.")



def este_prim(p: int) -> bool:
    for i in range (2 , p//2):
        if p % i == 0:
            return False
    return True

def lista_prime_pana_la(n: int) -> str:
    if n < 2:
        return "nu exista numere mai mici sau egale cu 1"
    numere_prime = []
    for i in range(2 , n+1):
        if este_prim(i):
            numere_prime.append(str(i))
    if not numere_prime:
        return f"nu exista numere prime mai mici sau egale cu {n}"
    else:
        numere_prime_text = ", ".join(numere_prime)
        return f"numerele prime pana la {n}: {numere_prime_text}"
print (lista_prime_pana_la(20))
