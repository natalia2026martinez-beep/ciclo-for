#contar cuantos numeros de una a lista son mayores que 10
def contar_mayores_que_diez(lista):
    contador = 0
    for numero in lista:
        if numero > 10:
            contador += 1
    return contador
print(contar_mayores_que_diez([5, 12, 3, 18, 25, 7]))