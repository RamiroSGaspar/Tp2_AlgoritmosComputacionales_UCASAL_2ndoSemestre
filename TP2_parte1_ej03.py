'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

3. Hacer un Algoritmo que implemente una función que recibe 2 parámetros, 
mes y día de nacimiento y devuelva el signo zodiacal.
'''
from datetime import datetime

# Diccionario con solo los nombres completos de los meses
MESES = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12
}


def signo_zodiacal(mes: int, dia: int) -> str:
    try:
        # Validar que la fecha exista (usamos año 2000 que es bisiesto)
        datetime(2000, mes, dia)
    except ValueError:
        return "Fecha inválida"

    if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19): return "Aries"
    elif (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20): return "Tauro"
    elif (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20): return "Géminis"
    elif (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22): return "Cáncer"
    elif (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22): return "Leo"
    elif (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22): return "Virgo"
    elif (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22): return "Libra"
    elif (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21): return "Escorpio"
    elif (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21): return "Sagitario"
    elif (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19): return "Capricornio"
    elif (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18): return "Acuario"
    elif (mes == 2 and dia >= 19) or (mes == 3 and dia <= 20): return "Piscis"
    else: return "Fecha inválida"

dia = int(input("Ingrese el día de nacimiento: "))
mes_input = input("Ingrese el mes de nacimiento (número o nombre completo): ").strip().lower()

# Si el mes es número
if mes_input.isdigit():
    mes = int(mes_input)
else:
    mes = MESES.get(mes_input, 0)

if mes == 0:
    print("Mes inválido. Debe ser un número (1-12) o el nombre completo del mes en español.")
else:
    print(f"Tu signo zodiacal es: {signo_zodiacal(mes, dia)}")
