# Problema 5 - Fase 5: Evaluación Final POA (Fundamentos de Programación - UNAD)
# Formato por fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]


def calcular_y_clasificar_jornada(horas_diarias):
    """
    Calcula el total de horas semanales (lunes a viernes) y clasifica la jornada.
    Retorna una tupla: (total_horas, clasificacion)
    """
    total_horas = sum(horas_diarias)
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion


def procesar_matriz_recursos(matriz):
    """
    Recorre la matriz de 4 recursos, calcula el total semanal y muestra el reporte.
    """
    print("=" * 66)
    print(f"{'RECURSO':<22} | {'HORAS SEMANALES':<16} | {'CLASIFICACIÓN'}")
    print("=" * 66)

    for fila in matriz:
        nombre = fila[0]
        horas_semana = fila[1:6]
        total, clasificacion = calcular_y_clasificar_jornada(horas_semana)
        print(f"{nombre:<22} | {total:<16.1f} | {clasificacion}")

    print("=" * 66)


def main():
    matriz_horas = [
        ["Camila Restrepo", 8, 8.5, 9, 8, 8],     # 41.5 -> Sobretiempo
        ["Andrés Mejía", 8, 8, 8, 8, 8],          # 40.0 -> Horario estándar
        ["Valentina Ortiz", 7.5, 8, 7, 8.5, 6],   # 37.0 -> Horario estándar
        ["Mateo Salgado", 9, 9, 8.5, 9, 8]        # 43.5 -> Sobretiempo
    ]

    procesar_matriz_recursos(matriz_horas)


if __name__ == "__main__":
    main()