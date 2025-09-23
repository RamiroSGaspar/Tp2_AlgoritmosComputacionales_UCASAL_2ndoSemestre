'''
Universidad Católica de Salta
Analisis de Algoritmos Computacionales
TP2 - parte 1
autor: Gaspar Ramiro Sebastian

9. Hacer un algoritmo con una función de búsqueda por DNI que devuelva los datos
del alumno. El algoritmo debe permitir el ingreso de los siguientes datos del
alumno: DNI, Apellido y Nombre de los alumnos. (utilizar arreglo y función)
'''

def leer_dni(msg="DNI: "):
    while True:
        dni = input(msg).strip()
        if dni.isdigit() and 6 <= len(dni) <= 9: 
            return dni
        print("  -> DNI inválido. Debe contener solo dígitos (6 a 9). Intentá de nuevo.\n")

def leer_no_vacio(msg):
    while True:
        s = input(msg).strip()
        if s:
            return s
        print("  -> No puede estar vacío. Intentá de nuevo.\n")

def buscar_por_dni(alumnos, dni):
    for alu in alumnos:
        if alu["dni"] == dni:
            return alu
    return None

def main():
    print("--Carga de alumnos--")
    try:
        n = int(input("¿Cuántos alumnos vas a ingresar? "))
    except ValueError:
        print("Número inválido. Se usarán 3 alumnos por defecto.")
        n = 3

    alumnos = []  # arreglo (lista) de dicts: {"dni": "...", "apellido": "...", "nombre": "..."}

    for i in range(n):
        print(f"\nAlumno #{i+1}")
        while True:
            dni = leer_dni("  DNI: ")
            if buscar_por_dni(alumnos, dni) is None:
                break
            print("  -> Ese DNI ya existe. Ingresá otro.")
        apellido = leer_no_vacio("  Apellido: ")
        nombre   = leer_no_vacio("  Nombre: ")
        alumnos.append({"dni": dni, "apellido": apellido, "nombre": nombre})


    print("\n--Búsqueda por DNI--")
    print("Escribí un DNI para buscar, o presioná Enter vacío para salir.")
    while True:
        dni_q = input("Buscar DNI: ").strip()
        if dni_q == "":
            print("Fin de la búsqueda.")
            break
        if not dni_q.isdigit():
            print("  -> Ingresá solo dígitos.")
            continue

        alumno = buscar_por_dni(alumnos, dni_q)
        if alumno:
            print(f"  Encontrado: DNI {alumno['dni']} - {alumno['apellido']}, {alumno['nombre']}")
        else:
            print("  No existe un alumno con ese DNI.")

    print("\n--Listado de alumnos cargados--")
    for i, a in enumerate(alumnos, start=1):
        print(f"{i:02d}. DNI {a['dni']} - {a['apellido']}, {a['nombre']}")

if __name__ == "__main__":
    main()
