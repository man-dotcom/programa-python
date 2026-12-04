# Fase 5 – Evaluación Final POA | Problema 1: Nivel de compromiso de sesiones

**Estudiante:** Wilfredo Saldaña Giron  
**Grupo:** 213022_192  
**Curso:** Fundamentos de Programación (213022) – UNAD  
**Programa:** Ingeniería de Telecomunicaciones

## Descripción
Programa en Python que evalúa el nivel de compromiso de sesiones de clientes de una plataforma digital.
Recibe una matriz con el formato `[ID del cliente, duración (s), número de clics]` y clasifica cada sesión así:

| Nivel | Condición |
|-------|-----------|
| Alto  | duración > 180 s **y** clics > 8 |
| Bajo  | duración < 60 s **o** clics < 3 |
| Medio | cualquier otro caso |

La salida es un informe con el ID del cliente y su clasificación final, más un resumen por nivel.

## Archivos
- `problema1_compromiso_sesiones.py`: solución del problema (matriz, función de clasificación e informe).
- `pruebas_problema1.py`: casos de prueba normales, límite e inválidos.

## Cómo ejecutar
Requiere Python 3.8 o superior (no usa librerías externas).

```bash
python problema1_compromiso_sesiones.py
python pruebas_problema1.py
```

## Salida esperada (programa principal)
```
==============================================
   INFORME DE COMPROMISO DE SESIONES
==============================================
ID del cliente      Clasificación
----------------------------------------------
1001                Alto
1002                Bajo
1003                Medio
1004                Bajo
1005                Medio
1006                Medio
1007                Medio
----------------------------------------------
Resumen -> Alto: 1 | Medio: 4 | Bajo: 2
Total de sesiones analizadas: 7
==============================================
```
