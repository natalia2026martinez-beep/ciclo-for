#calculae la suma de los numeros impares de 1 al 100 multiplos de 5 y 7
def suma_numeros_impares():
    suma = 0
    for numero in range(1, 101):
        if numero % 2 != 0 and (numero % 5 == 0 or numero % 7 == 0):
            suma += numero
    return suma
print(suma_numeros_impares())