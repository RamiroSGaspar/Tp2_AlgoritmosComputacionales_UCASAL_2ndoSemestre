'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

1. Hacer un Algoritmo que implemente una función de Suma de 5 números
'''
numeros = []
for i in range(1,6):
    x = int(input("Ingresa un numero: "))
    numeros.append(x)

def suma(numeros):
    return sum(numeros)

resultado = suma(numeros)
print("El resultado es: ", resultado)