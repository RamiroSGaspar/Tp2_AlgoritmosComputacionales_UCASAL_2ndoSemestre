'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

7. Hacer un algoritmo que llene una matriz de 7 x 7, y calcular la suma de cada fila
, almacenarla en un arreglo (unidimensional), y la suma de cada columna, almacenarla 
en otro arreglo.
'''
import random

# Se genera la martiz 7x7 con numeros random
n = 7
mat = [[random.randint(1, 9) for _ in range(n)] for _ in range(n)]

suma_filas = [sum(fila) for fila in mat]
suma_columnas = [sum(col) for col in zip(*mat)]

print("Matriz 7x7:")
for fila in mat:
    print(fila)

print("\nSuma de cada fila:", suma_filas)
print("Suma de cada columna:", suma_columnas)
