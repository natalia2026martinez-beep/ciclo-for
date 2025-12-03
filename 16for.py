#invertir una cadena usando en ciclo for 
def invertir_cadena(cadena):
    cadena_invertida = ""
    for caracter in cadena:
        cadena_invertida = caracter + cadena_invertida
    return cadena_invertida
print(invertir_cadena("hola mundo"))