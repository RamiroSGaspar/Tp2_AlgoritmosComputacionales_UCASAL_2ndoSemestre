'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

8. Hacer un algoritmo en el que se ingresen los precios de 10 artículos y las
cantidades vendidas por una empresa en sus 3 sucursales. (utilizar arreglo).
Informar:
• Las cantidades totales de cada artículo.
• La cantidad de artículos en la sucursal 2.
• La cantidad del articulo 3 en la sucursal 1.
• La recaudación total de cada sucursal.
• La recaudación total de la empresa.
• La sucursal de mayor recaudación.
'''

def leer_float(msg):
    while True:
        try:
            return float(input(msg).replace(",", "."))
        except ValueError:
            print("  -> Valor inválido. Probá de nuevo.\n")

def leer_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("  -> Entero inválido. Probá de nuevo.\n")

N_ART = 10
N_SUC = 3

print("--Ingreso de precios--")
precios = []
for i in range(N_ART):
    p = leer_float(f"Precio del artículo {i+1}: ")
    precios.append(p)

print("\n--Ingreso de cantidades vendidas por sucursal--")
cantidades = [[0]*N_ART for _ in range(N_SUC)]
for s in range(N_SUC):
    print(f"\nSucursal {s+1}:")
    for a in range(N_ART):
        c = leer_int(f"  Cantidad vendida del artículo {a+1}: ")
        cantidades[s][a] = c

cant_tot_por_art = [sum(cantidades[s][a] for s in range(N_SUC)) for a in range(N_ART)]

cant_total_suc2 = sum(cantidades[1])

cant_art3_suc1 = cantidades[0][2] 

recaud_por_suc = []
for s in range(N_SUC):
    rec = sum(cantidades[s][a] * precios[a] for a in range(N_ART))
    recaud_por_suc.append(rec)

recaud_total = sum(recaud_por_suc)

suc_mayor = max(range(N_SUC), key=lambda s: recaud_por_suc[s])  # índice 0..2
suc_mayor_num = suc_mayor + 1

# Reporte
print("\n---RESULTADOS---")
print("Cantidades totales por artículo:")
for a, total_a in enumerate(cant_tot_por_art, start=1):
    print(f"  Artículo {a}: {total_a}")

print(f"\nCantidad total de artículos en la Sucursal 2: {cant_total_suc2}")
print(f"Cantidad del Artículo 3 en la Sucursal 1: {cant_art3_suc1}")

print("\nRecaudación por sucursal:")
for s, rec in enumerate(recaud_por_suc, start=1):
    print(f"  Sucursal {s}: ${rec:,.2f}")

print(f"\nRecaudación total de la empresa: ${recaud_total:,.2f}")
print(f"Sucursal de mayor recaudación: Sucursal {suc_mayor_num}")
