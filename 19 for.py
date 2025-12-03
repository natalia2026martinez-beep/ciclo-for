#contar cuantas veces aparece cada letra en una cadena
def contar_letras(cadena):
    contador = {}
    for letra in cadena:
        if letra in contador:
            contador[letra] += 1
        else:
            contador[letra] = 1
    return contador
print(contar_letras("hola mundo"))