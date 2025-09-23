'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

4. Hacer un Algoritmo que implemente una función que recibe como parámetro 5
calificaciones y devuelve el promedio.
'''
def promedio_calificaciones(notas):
    promedio = sum(notas) / len(notas)
    return promedio

notas = []

for n in range(6):
    num = int(input("Ingresa una calificacion del 1 al 10: "))
    if num <= 10:
        notas.append(num)
    else: print("Error. Ingresa un numero del 1 al 10")
    
print("Las notas agregadas son: ",notas)

if len(notas) != 0: print("El promedio de notas es: ", promedio_calificaciones(notas))
else: print("No se ingresaron notas validas")
    

        