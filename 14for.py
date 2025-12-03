#calcular la suma de los digitos de un numero 12345
def suma_digitos(numero):
    suma = 0
    for digito in str(numero):
        suma += int(digito)
    return suma
print(suma_digitos(12345))