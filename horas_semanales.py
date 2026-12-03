
# Matriz con los nombres de los recursos y las horas trabajadas
recursos = [
    ["Carlos", 5, 4, 2, 1, 100],
    ["Maria", 9, 9, 9, 9, 9],
    ["Andres", 7, 8, 7, 8, 7],
    ["Laura", 10, 9, 8, 9, 8]
]

# Funcion para calcular las horas semanales
def calcular_horas(recurso):
    total = sum(recurso[1:])
    return total


# Funcion para clasificar la jornada laboral
def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


# Recorrer la matriz y mostrar los resultados
print("REPORTE DE HORAS SEMANALES")
print("--------------------------")

for recurso in recursos:
    nombre = recurso[0]
    total = calcular_horas(recurso)
    clasificacion = clasificar_jornada(total)

    print("Trabajador:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------")
