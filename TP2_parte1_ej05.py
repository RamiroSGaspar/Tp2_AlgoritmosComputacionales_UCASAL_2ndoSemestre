'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

5. Hacer un Algoritmo que implemente una función recibe como parámetro una
cantidad de pesos y devuelva el cambio a dólares. 
'''

# la conversion se hizo segun este link: https://www.lanacion.com.ar/dolar-hoy/
def conversion_pesos_a_dolares(pesos):
    dolares = pesos / 1375
    return dolares
    
pesos = float(input("Ingresa la cantidad de pesos que quieres pasar a dolares: "))
if pesos <= 0: print("Error, Valor ingresado no valido")
else:
    usd = conversion_pesos_a_dolares(pesos)
    print(f"{pesos} ARS, equivalen a {usd:.2f} USD")