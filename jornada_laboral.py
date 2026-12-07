# Curso: Fundamentos de Programación - 213022
# Fase 5 - Problema 5: horas trabajadas y jornada laboral

LIMITE_HORAS = 40


# Suma las horas de lunes a viernes de un recurso
def calcular_total_horas(fila):
    total = 0
    # La posición 0 es el nombre, por eso se empieza en la 1
    for dia in range(1, len(fila)):
        total = total + fila[dia]
    return total


# Clasifica la jornada según el total de horas
def clasificar_jornada(total_horas):
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


# Muestra el resultado de cada recurso de la matriz
def mostrar_informe(matriz):
    print("INFORME SEMANAL DE HORAS TRABAJADAS")
    print("-" * 50)
    print(f"{'Nombre':<18}{'Total horas':<14}{'Jornada'}")
    print("-" * 50)
    for fila in matriz:
        total = calcular_total_horas(fila)
        jornada = clasificar_jornada(total)
        print(f"{fila[0]:<18}{total:<14}{jornada}")
    print("-" * 50)


# Programa principal
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Laura Gómez", 8, 9, 8, 10, 9],
    ["Andrés Pérez", 8, 8, 8, 8, 8],
    ["Camila Rojas", 7, 8, 6, 8, 7],
    ["Julián Torres", 9, 8, 8, 8, 8]
]

mostrar_informe(horas_equipo)
