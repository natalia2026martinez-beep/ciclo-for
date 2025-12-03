#el numero mas grande de una lista de numeros
def numero_mas_grande(lista):
    mas_grande = lista[0]
    for numero in lista:
        if numero > mas_grande:
            mas_grande = numero
    return mas_grande
print(numero_mas_grande([3, 15, 8, 23, 42,16 ]))
