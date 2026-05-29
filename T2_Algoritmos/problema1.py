import random

# Cuenta los múltiplos de 5 o 7 en una fila usando divide y vencerás
def contar_fila(fila, inicio, fin):
    if inicio == fin:
        return 0

    if fin - inicio == 1:
        numero = fila[inicio]
        if numero % 5 == 0 or numero % 7 == 0:
            return 1
        else:
            return 0

    medio = (inicio + fin) // 2

    izquierda = contar_fila(fila, inicio, medio)
    derecha = contar_fila(fila, medio, fin)

    return izquierda + derecha


# Cuenta los múltiplos de toda la matriz usando divide y vencerás
def contar_matriz(matriz, inicio, fin):
    if inicio == fin:
        return 0

    if fin - inicio == 1:
        return contar_fila(matriz[inicio], 0, len(matriz[inicio]))

    medio = (inicio + fin) // 2

    izquierda = contar_matriz(matriz, inicio, medio)
    derecha = contar_matriz(matriz, medio, fin)

    return izquierda + derecha


# Programa principal
n = int(input("Ingrese el tamaño de la matriz: "))

matriz = []

# Crear matriz con números aleatorios
for i in range(n):
    fila = []
    for j in range(n):
        numero = random.randint(99, 999)
        fila.append(numero)
    matriz.append(fila)

# Mostrar matriz
print("\nMatriz generada:")
for fila in matriz:
    for numero in fila:
        print(numero, end=" ")
    print()

# Contar múltiplos de 5 o 7
total = contar_matriz(matriz, 0, n)

print("\nCantidad de números múltiplos de 5 o 7:", total)