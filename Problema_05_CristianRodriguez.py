# Nombre: Cristian Leonardo Rodríguez Rodríguez
# Grupo: 359
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Anexo 4 UNAD, problema 5. Cálculo de horas semanales.

DATOS_RECURSOS = [
    ["Ana García", 8, 8, 8, 8, 8],
    ["Luis Pérez", 9, 8, 8, 8, 8],
    ["Marta López", 7, 7, 7, 7, 7],
    ["Carlos Ruiz", 9, 9, 9, 9, 9]
]

LIMITE_HORAS = 40


def calcular_jornada(recurso):
    """Calcula las horas semanales y clasifica la jornada del recurso."""
    total_horas = 0
    for horas in recurso[1:]:
        total_horas += horas

    if total_horas > LIMITE_HORAS:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario estándar"

    return total_horas, jornada


def generar_informe(matriz_recursos):
    """Muestra el total de horas y la jornada de cada recurso."""
    print("Informe de horas trabajadas durante la semana")
    for recurso in matriz_recursos:
        nombre = recurso[0]
        total_horas, jornada = calcular_jornada(recurso)
        print(f"\nRecurso: {nombre}")
        print(f"Total de horas semanales: {total_horas}")
        print(f"Jornada laboral: {jornada}")


if __name__ == "__main__":
    generar_informe(DATOS_RECURSOS)

# Gracias
