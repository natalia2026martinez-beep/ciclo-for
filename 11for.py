#imprimir la suma de los numeros pares de 1 al 100
def suma_numeros_pares():
    suma = 0
    for numero in range(1, 101):
        if numero % 2 == 0:
            suma += numero
    return suma
print(suma_numeros_pares())