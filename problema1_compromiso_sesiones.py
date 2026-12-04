# ==========================================================
# Nombre del estudiante: Wilfredo Saldaña Giron
# Grupo: 213022_192
# Programa: Ingeniería de Telecomunicaciones
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes
# ==========================================================

# ---------- Constantes de la lógica de negocio ----------
# Umbrales definidos en el enunciado (Anexo 4 - Problema 1).
DURACION_ALTA = 180   # segundos: Alto exige duración MAYOR que este valor
CLICS_ALTOS = 8       # clics:    Alto exige clics MAYORES que este valor
DURACION_BAJA = 60    # segundos: Bajo si la duración es MENOR que este valor
CLICS_BAJOS = 3       # clics:    Bajo si los clics son MENORES que este valor

# Posiciones de cada dato dentro de una fila de la matriz.
INDICE_ID = 0
INDICE_DURACION = 1
INDICE_CLICS = 2

# ---------- Datos iniciales: matriz de sesiones ----------
# Formato por fila: [ID del cliente, Duración (segundos), Número de clics]
SESIONES = [
    [1001, 240, 12],   # Alto:  duración > 180 y clics > 8
    [1002, 45, 10],    # Bajo:  duración < 60
    [1003, 120, 6],    # Medio: no cumple Alto ni Bajo
    [1004, 200, 2],    # Bajo:  clics < 3
    [1005, 180, 9],    # Medio: duración = 180 (no es > 180)
    [1006, 300, 8],    # Medio: clics = 8 (no es > 8)
    [1007, 60, 3],     # Medio: duración = 60 y clics = 3 (límites de Bajo)
]


def clasificar_compromiso(duracion, clics):
    """Clasifica el nivel de compromiso de una sesión.

    Parámetros:
        duracion (int | float): duración de la sesión en segundos (>= 0).
        clics (int): número de clics de la sesión (>= 0).

    Retorna:
        str: "Alto", "Bajo" o "Medio".

    Lanza:
        ValueError: si algún dato no es numérico o es negativo.
    """
    # Validación de los datos de entrada.
    for dato in (duracion, clics):
        if isinstance(dato, bool) or not isinstance(dato, (int, float)):
            raise ValueError("La duración y los clics deben ser numéricos.")
        if dato < 0:
            raise ValueError("La duración y los clics no pueden ser negativos.")

    # Regla 1: Alto (ambas condiciones a la vez).
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    # Regla 2: Bajo (basta con que se cumpla una de las dos).
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    # Regla 3: cualquier otro caso.
    return "Medio"


def validar_matriz(matriz):
    """Verifica que la matriz no esté vacía y que cada fila tenga 3 datos.

    Lanza ValueError con un mensaje claro si encuentra un problema.
    """
    if not isinstance(matriz, list) or len(matriz) == 0:
        raise ValueError("La matriz de sesiones está vacía.")
    for numero, fila in enumerate(matriz, start=1):
        if not isinstance(fila, (list, tuple)) or len(fila) != 3:
            raise ValueError(
                f"La fila {numero} debe tener 3 datos: "
                "[ID, duración, clics]."
            )


def generar_informe(matriz):
    """Recorre la matriz y clasifica cada sesión.

    Retorna:
        list: lista de pares [ID del cliente, clasificación].
    """
    validar_matriz(matriz)
    informe = []
    for fila in matriz:
        clasificacion = clasificar_compromiso(
            fila[INDICE_DURACION], fila[INDICE_CLICS]
        )
        informe.append([fila[INDICE_ID], clasificacion])
    return informe


def contar_por_nivel(informe):
    """Cuenta cuántas sesiones hay en cada nivel de compromiso.

    Retorna:
        dict: {"Alto": n, "Medio": n, "Bajo": n}.
    """
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for fila in informe:
        conteo[fila[1]] += 1
    return conteo


def mostrar_informe(informe):
    """Imprime el informe: ID del cliente y clasificación final."""
    print("=" * 46)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 46)
    print(f"{'ID del cliente':<20}{'Clasificación':<20}")
    print("-" * 46)
    for id_cliente, clasificacion in informe:
        print(f"{id_cliente:<20}{clasificacion:<20}")
    print("-" * 46)
    conteo = contar_por_nivel(informe)
    print(
        f"Resumen -> Alto: {conteo['Alto']} | "
        f"Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}"
    )
    print(f"Total de sesiones analizadas: {len(informe)}")
    print("=" * 46)


def main():
    """Función principal: genera y muestra el informe."""
    try:
        informe = generar_informe(SESIONES)
        mostrar_informe(informe)
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
