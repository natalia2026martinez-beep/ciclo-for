# imprimir los 10 primeros numeros pares 
def numeros_pares():
    for numero in range(1,2,3,4,5,6,7,8,9,10):
        if numero % 2 == 0:
            print(numero)
            numeros_pares()
numeros_pares()
print(numeros_pares())
