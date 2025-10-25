def calcular_promedio(numeros):
    total = sum(numeros)
    promedio = total / len(numeros)
    return total, promedio

lista = [4, 7, 10, 13, 16]
total, promedio = calcular_promedio(lista)

print("Lista de números:", lista)
print("Suma total:", total)
print("Promedio:", promedio)
