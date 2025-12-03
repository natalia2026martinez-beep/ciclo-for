#convertir una lista de numeros en una lista de cuadrados
def lista_cuadrados(lista):
    lista_cuadrados = []
    for numero in lista:
        lista_cuadrados.append(numero ** 2)
    return lista_cuadrados 
print(lista_cuadrados([1,2,3,4,5]))