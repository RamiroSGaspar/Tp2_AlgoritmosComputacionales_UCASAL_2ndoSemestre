'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

2. Hacer un algoritmo que cargue datos en un arreglo y busque luego 
el mayor entre dichos datos.
'''
import array 

arr = array.array('i')
n = int(input("Ingresa la cantidad de numeros que quieres ingresar: "))

for _ in range(n):
    numero = int(input("Ingresa un numero: "))
    arr.append(numero)

suma = max(arr)
print("El mayor entre los nueros ingresados es: ", suma)