'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

6. Hacer un algoritmo que permita vender 100 entradas para un evento,
en donde los números de asiento no se pueden repetir, y se debe mostrar 
los asientos disponibles.
'''

asientos_disponibles = list(range(1,101))

def comprar_entrada():   
    entrada = input("Quieres comprar una entrada? (S/N): ").upper()
    if entrada == "S":
        print("Asientos disponibles:")
        print([a for a in asientos_disponibles if a != "OCUPADO"])
        asiento = input("¿Qué asiento quieres elegir? (1 al 100, o X para salir): ").upper()
        if asiento == "X": return "SALIR"
        else: return int(asiento)
        
    elif entrada == "N": return "SALIR"

def eleccion_asiento(asiento):
    if asientos_disponibles[asiento - 1] != "OCUPADO":
        asientos_disponibles[asiento - 1] = "OCUPADO"
        return "Listo, asiento reservado"
    
    else: return "Lo siento, ese asiento ya está ocupado"

print("Proceso de compra de las entradas: ")
while True:
    asiento = comprar_entrada()
    
    if asiento == "SALIR":
        print("Gracias por usar el sistema. ¡Hasta luego!")
        break
    
    if isinstance(asiento, int):
        print("Proceso de selección de asiento: ")
        mensaje = eleccion_asiento(asiento)
        print(mensaje)
        
    else: print(asiento)
