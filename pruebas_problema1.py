# ==========================================================
# Pruebas del Problema 1 - Fase 5 (Fundamentos de Programación)
# Estudiante: Wilfredo Saldaña Giron - Grupo 213022_192
# Ejecutar con: python pruebas_problema1.py
# ==========================================================
from problema1_compromiso_sesiones import clasificar_compromiso, generar_informe

# (código de prueba, duración, clics, resultado esperado)
CASOS = [
    ("CP1", 240, 12, "Alto"),    # cumple ambas condiciones de Alto
    ("CP2", 181, 9, "Alto"),     # justo por encima de los umbrales de Alto
    ("CP3", 180, 9, "Medio"),    # duración = 180 (no es > 180)
    ("CP4", 181, 8, "Medio"),    # clics = 8 (no es > 8)
    ("CP5", 45, 10, "Bajo"),     # duración < 60
    ("CP6", 200, 2, "Bajo"),     # clics < 3
    ("CP7", 60, 3, "Medio"),     # límites de Bajo (60 y 3 no son < )
    ("CP8", 59, 3, "Bajo"),      # duración = 59 (< 60)
    ("CP9", 0, 0, "Bajo"),       # valores mínimos
    ("CP10", 120, 6, "Medio"),   # caso intermedio típico
]

print(f"{'Caso':<6}{'Duración':<10}{'Clics':<7}{'Esperado':<10}{'Obtenido':<10}Resultado")
print("-" * 55)
aprobadas = 0
for codigo, dur, clics, esperado in CASOS:
    obtenido = clasificar_compromiso(dur, clics)
    ok = obtenido == esperado
    aprobadas += ok
    print(f"{codigo:<6}{dur:<10}{clics:<7}{esperado:<10}{obtenido:<10}{'OK' if ok else 'FALLA'}")
print("-" * 55)
print(f"Pruebas de clasificación aprobadas: {aprobadas}/{len(CASOS)}")

# Pruebas de datos inválidos (deben lanzar ValueError)
print("\nPruebas de validación de datos:")
INVALIDOS = [
    ("CP11", lambda: clasificar_compromiso(-5, 4), "duración negativa"),
    ("CP12", lambda: clasificar_compromiso(100, -1), "clics negativos"),
    ("CP13", lambda: clasificar_compromiso("abc", 4), "duración no numérica"),
    ("CP14", lambda: generar_informe([]), "matriz vacía"),
    ("CP15", lambda: generar_informe([[1, 100]]), "fila incompleta"),
]
for codigo, accion, descripcion in INVALIDOS:
    try:
        accion()
        print(f"{codigo}: {descripcion} -> FALLA (no lanzó error)")
    except ValueError as error:
        print(f"{codigo}: {descripcion} -> OK ({error})")
