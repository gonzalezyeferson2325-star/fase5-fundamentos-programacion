# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes

def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de una sesión según su duración y clics.
    Retorna: 'Alto', 'Bajo' o 'Medio'.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones e imprime el informe de compromiso por cliente.
    """
    print("=" * 45)
    print("   INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 45)
    print(f"{'ID Cliente':<15} | {'Clasificación Final':<20}")
    print("-" * 45)
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {nivel:<20}")
        
    print("=" * 45)

def main():
    # Matriz inicial con 6 sesiones [ID del Cliente, Duración (seg), Número de clics]
    sesiones = [
        ["CLI-001", 240, 12],  # Alto
        ["CLI-002", 45, 5],    # Bajo
        ["CLI-003", 150, 2],   # Bajo
        ["CLI-004", 180, 8],   # Medio
        ["CLI-005", 120, 6],   # Medio
        ["CLI-006", 310, 15]   # Alto
    ]
    
    generar_informe(sesiones)

if __name__ == "__main__":
    main()
