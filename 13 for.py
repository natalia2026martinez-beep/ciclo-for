#imprimir los 10 primeros numeros de la serie Fibonacci
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a)
        a, b = b, a + b
fibonacci(10)