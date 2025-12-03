#calcular el factorial de un numero dado 5
def factorial(numero):
    resultado = 1
    for i in range(1, numero + 1):
        resultado *= i
    return resultado    
print(factorial(5))
