#contar cuantos numeros del 1 al 100 son  divicibles por 3
def contar_divisibles_por_3():
    contador = 0
    for numero in range(1, 101):
        if numero % 3 == 0:
            contador += 1
    return contador
print(contar_divisibles_por_3())