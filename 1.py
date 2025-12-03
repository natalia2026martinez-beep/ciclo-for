#Determino si una lista esta ordenada 
def lista_ordenada(lista):
    for i in range (len(lista)-1):
        if lista[i] > lista[i+1]:
            return False
    return True
print(lista_ordenada([1,2,3,4,5]))  
print(lista_ordenada([5,3,2,4,1]))


 