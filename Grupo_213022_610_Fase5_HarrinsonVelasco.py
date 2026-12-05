# Solución Problema 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022A_2204)

def evaluar_jornada(fila_recurso):
    """
    Calcula el total de horas semanales de un recurso y clasifica su jornada.
    """
    nombre = fila_recurso[0]
    # Suma de las horas de lunes (índice 1) a viernes (índice 5)
    total_horas = sum(fila_recurso[1:6])
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
        
    return nombre, total_horas, clasificacion

def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Gómez", 8, 8, 8, 8, 8],
        ["Carlos Ruiz", 9, 9, 8, 9, 8],
        ["Laura Díaz", 7, 8, 7, 8, 6],
        ["Jorge Pérez", 10, 8, 9, 8, 7]
    ]
    
    print("=== INFORME DE JORNADA LABORAL SEMANAL ===")
    for recurso in matriz_horas:
        nombre, total, jornada = evaluar_jornada(recurso)
        print(f"Recurso: {nombre} | Total horas: {total} | Clasificación: {jornada}")
        
    
    input("\nPresione Enter para salir...")

if __name__ == "__main__":
    main()
