#lista invertida de numeros
def lista_invertida(lista):
    lista_invertida = []
    for i in range(len(lista)-1, -1, -1):
        lista_invertida.append(lista[i])
    return lista_invertida
print(lista_invertida([1,2,3,4,5]))
