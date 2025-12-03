#lista de los cuadrados de los numeros del 1 al 100
def lista_cuadrados():
    lista = []
    for numero in range(1, 101):
        lista.append(numero ** 2)
    return lista
print(lista_cuadrados())
