# imprimir la suma de los numeros  de 1 al 100
def suma_numeros():
    suma = 0
    for numero in range(1, 101):
        suma += numero
    return suma 
print(suma_numeros())
