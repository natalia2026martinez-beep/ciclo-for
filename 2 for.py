#segundo numero mas grande
def segundo_mas_grande(lista):
     primero = segundo = float('-inf')
     for numero in lista:
         if numero > primero:
             segundo = primero
             primero = numero
         elif numero > segundo and numero != primero:
             segundo = numero
     return segundo
print(segundo_mas_grande([10, 15, 20, 25, 5]))