#encontrar los valorres comunes entre dos listas
def valores_comunes(lista1, lista2):
    comunes = []
    for elemento in lista1:
        if elemento in lista2:
            comunes.append(elemento)
    return comunes
print(valores_comunes([1,2,3,4,5], [4,5,6,7,8]))
# --- IGNORE ---