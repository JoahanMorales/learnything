# Ronda r2 · D7 y D8 recalculados con el juez v2.2 (2026-12-03)

Línea base de r2 con v2.2. **No es una recalificación completa:** D7 y D8 los calcula `tools/walk_score.py` sobre las
tablas por paso que ya existían en `judge-v2/` (una sola instancia v2.1 por ruta, con las definiciones de v2.1);
D1–D6 son los de esa misma instancia. Los datos que v2.1 no escribía en una línea `Datos:` (proyecto, paso en que
empieza, primer resultado) se leyeron a mano de cada salida y están en `judge-v2/datos.json` con su cita. No se
lanzaron instancias nuevas, salvo un segundo juez v2.2 para T11 y T05 (abajo). `scores-judge-v2.md` (v2.1) y
`scores.md` (v1) se conservan tal cual. T14 no existe en r2; T15–T20 no se tocaron.

Comando: `python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/codes.json evals/runs/r2/judge-v2 r2 --v22`

## Resultado
**r2 con v2.2 = 76.4 / 100 en 13 temas** (con v2.1 era 72.9; la diferencia viene solo de D7 y D8 continuos).

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | v2.1 |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 2 | 2 | 4 | 4 | 3 | 4 | 2.44 | 3.25 | 76.3 | 73.8 |
| T02 | 2 | 3 | 3 | 3 | 3 | 4 | 2.43 | 3.00 | 71.6 | 66.2 |
| T03 | 2 | 2 | 4 | 3 | 3 | 4 | 2.94 | 2.50 | 71.6 | 66.2 |
| T04 | 2 | 3 | 3 | 4 | 3 | 4 | 2.90 | 3.40 | 78.6 | 73.8 |
| T05 | 3 | 4 | 4 | 4 | 3 | 2 | 3.75 | 3.47 | 85.8 | 81.2 |
| T06 | 3 | 3 | 3 | 4 | 3 | 3 | 1.15 | 3.20 | 72.6 | 71.2 |
| T07 | 2 | 2 | 3 | 4 | 3 | 4 | 2.25 | 3.25 | 73.1 | 71.2 |
| T08 | 3 | 3 | 4 | 4 | 3 | 4 | 3.04 | 3.38 | 85.3 | 80.0 |
| T09 | 4 | 3 | 3 | 4 | 3 | 4 | 3.77 | 2.69 | 86.7 | 88.8 |
| T10 | 2 | 2 | 3 | 4 | 3 | 2 | 1.50 | 2.07 | 60.9 | 58.8 |
| T11 | 2 | 3 | 3 | 4 | 3 | 4 | 3.31 | 3.25 | 79.6 | 73.8 |
| T12 | 3 | 3 | 3 | 3 | 3 | 4 | 1.44 | 3.50 | 73.5 | 70.0 |
| T13 | 3 | 2 | 3 | 4 | 2 | 4 | 2.81 | 3.38 | 77.0 | 72.5 |
| **Promedio** | 2.54 | 2.69 | 3.31 | 3.77 | 2.92 | 3.62 | **2.59** | **3.10** | **76.4** | 72.9 |

Orden en D7: T09 3.77 · T05 3.75 · **T11 3.31** · T08 3.04 · T03 2.94 · T04 2.90 · T13 2.81 · T01 2.44 · T02 2.43 ·
T07 2.25 · T10 1.50 · T12 1.44 · T06 1.15. T06 recibe un −1 mecánico (práctica `abierto` en el paso 5, primer tercio)
que su instancia v2.1 no había aplicado.

## Ruido
Segunda calificación v2.1 de T09 y T11 (`judge-v2/retest/`), recalculada con el mismo script:

| Tema | D7 (1.ª · 2.ª) | ΔD7 | D8 (1.ª · 2.ª) | ΔD8 | Con la tabla entera de v2.1 |
|---|---|---|---|---|---|
| T09 | 3.77 · 2.85 | 0.92 | 2.69 · 1.88 | 0.81 | D7 4 · 2, D8 3 · 2 |
| T11 | 3.31 · 3.12 | 0.19 | 3.25 · 3.38 | 0.13 | D7 2 · 2, D8 3 · 3 |

Segundo juez **v2.2** (instancia nueva, a ciegas, `judge-v2/v2.2/`), emparejado con la tabla v2.1 de la misma ruta.
Comando: `python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/v2.2/codes.json
evals/runs/r2/judge-v2/v2.2 r2 --v22`

| Tema | D7 (v2.1 · v2.2) | Promedio | ΔD7 | D8 (v2.1 · v2.2) | ΔD8 | Otras brechas | Puntaje |
|---|---|---|---|---|---|---|---|
| T05 | 3.75 · 3.75 | 3.75 | 0.00 | 3.47 · 2.57 | 0.90 | D2 4 · 3 | 82.9 |
| T11 | 3.31 · 2.94 | 3.12 | 0.38 | 3.25 · 3.25 | 0.00 | D2 3 · 2, D4 4 · 3 | 75.8 |

En T05 el segundo juez marcó un paso `atorado` (el 14) que el primero no; en T11 bajó v de 94 % a 81 % (tres pasos
`sigue` en vez de `sí`).

## Para las expectativas 9 y 10 del benchmark
Contra CS50x (D7 3.17) y The Odin Project (3.16), ver `../../benchmark/resultados-v2.2.md`: 10 de 13 rutas de r2 quedan
abajo; T09, T05 y T11 quedan arriba (T11 baja a 3.12 con su segundo juez). T11 es 3.ª de 13 en D7.
