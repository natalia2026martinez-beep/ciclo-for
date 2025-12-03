#imprimir la suma acomulada de los 10 primeros numeros
def suma_acumulada():
    suma = 0
    for numero in range(1, 11):
        suma += numero
        print("Suma hasta", numero, "es", suma)
suma_acumulada()