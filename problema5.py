# Matriz con [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
recursos = [
    ["Carla", 8, 10, 8, 8, 9],
    ["Carlos", 7, 8, 7, 8, 7],
    ["Luisa", 10, 9, 10, 9, 8],
    ["Pedro", 8, 8, 8, 8, 8]
]

# Función para calcular total y clasificación
def calcular_horas(recurso):
    nombre = recurso[0]
    horas = recurso[1:]

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total, clasificacion


# Recorrer la matriz e imprimir resultados
for recurso in recursos:
    nombre, total, clasificacion = calcular_horas(recurso)

    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("-----------------------------")
