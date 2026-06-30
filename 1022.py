from fractions import Fraction

quantidade = int(input())

for i in range(quantidade):
    N1, barra1, D1, operador, N2, barra2, D2 = input().split()

    N1 = int(N1)
    D1 = int(D1)
    N2 = int(N2)
    D2 = int(D2)

    if operador == '+':
        NUM = (N1 * D2) + (N2 * D1)
        DEM = (D1 * D2)

    elif operador == '-':
        NUM = (N1 * D2) - (N2 * D1)
        DEM = (D1 * D2)

    elif operador == '*':
        NUM = N1 * N2
        DEM = (D1 * D2)

    elif operador == '/':
        NUM = N1 * D2
        DEM = (N2 * D1)

    resultado = Fraction(NUM, DEM)
    
    print(f"{NUM}/{DEM} = {resultado.numerator}/{resultado.denominator}")
