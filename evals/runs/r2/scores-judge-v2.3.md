# Ronda r2 · tres rutas calificadas con el juez v2.3 (2026-12-03)

**No es una recalificación de r2.** Con el presupuesto de subagentes solo se corrieron T05, T09 y T11, con un juez
v2.3 cada una: son las tres rutas de r2 que con v2.2 quedaron arriba de CS50x y The Odin Project en D7, y se
eligieron antes de ver ningún puntaje v2.3 para decidir la expectativa 9 (`../../benchmark/resultados-v2.3.md`).
`scores-judge-v2.2.md` y `scores-judge-v2.md` quedan como están.

- Salidas, evidencia, prompt y códigos: `judge-v2/v2.3/`.
- `python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/v2.3/codes.json evals/runs/r2/judge-v2/v2.3 r2 --v23`

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | D7 verificado | D7 v2.2 | Puntaje v2.2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T05 | 3.00 | 4.00 | 4.00 | 4.00 | 3.00 | 2.00 | 2.25 | 3.47 | 80.2 | 1.10 | 3.75 | 85.8 |
| T09 | 3.00 | 3.00 | 2.00 | 4.00 | 3.00 | 4.00 | 2.94 | 3.54 | 80.6 | 1.88 | 3.77 | 86.7 |
| T11 | 2.00 | 3.00 | 3.00 | 4.00 | 4.00 | 4.00 | 1.80 | 3.38 | 76.9 | 1.61 | 3.31 | 79.6 |
| **Promedio (3)** | 2.67 | 3.33 | 3.00 | 4.00 | 3.33 | 3.33 | **2.33** | 3.46 | **79.2** | 1.53 | 3.61 | 84.0 |

Por qué bajan (razones de los jueces):
- **T05 (−1.50):** 11 de 15 comprobaciones `débil` («5 preguntas que no sean de sí o no», «lista de partes
  presentes»), 3 pasos `relleno`, proyecto `persona` (un par de Pramp o un amigo). El PDF de Cambridge pasa de 10 MB
  y no dejó copia; Cambridge Dictionary dio 403; dos videos solo con título.
- **T09 (−0.83):** 6 de 13 `débil`; proyecto `persona`. El juez anota que Coursera pide comprar el certificado o
  usar la prueba gratuita y que los modos de Figma del paso 9 no están en el plan gratuito.
- **T11 (−1.51):** 5 pasos `relleno` (ningún paso posterior usa su resultado), 2 pasos `sigue`, integrador
  `sin destinatario`, último tercio `guiado` en 60 %. Las 8 comprobaciones externas sí se vieron (6 completas).

Contra las referencias con v2.3 (CS50x 1.46, The Odin Project 2.45): T09 queda arriba de las dos; T05 y T11 arriba
de CS50x. La expectativa 9 falla.

## Las otras 10 rutas: fórmula v2.3 sobre su tabla v2.1 (no es una calificación v2.3)
Celdas viejas (`sí` y `real` con crédito completo), así que es una cota superior de lo que daría la misma tabla.
`python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/codes.json evals/runs/r2/judge-v2 r2 --v23`

| Tema | T01 | T02 | T03 | T04 | T06 | T07 | T08 | T10 | T12 | T13 |
|---|---|---|---|---|---|---|---|---|---|---|
| D7, fórmula v2.3 | 2.44 | 2.30 | 2.81 | 2.78 | 1.15 | 2.25 | 2.41 | 1.38 | 1.44 | 2.81 |
| D7 v2.2 | 2.44 | 2.43 | 2.94 | 2.90 | 1.15 | 2.25 | 3.04 | 1.50 | 1.44 | 2.81 |

Con esas cotas más las tres v2.3, T11 (1.80) queda por debajo de 9 rutas de r2: la expectativa 10 falla. Las tres
rutas recalificadas bajaron en promedio 1.28 con jueces v2.3; las cotas no bajan porque nadie volvió a mirar sus
comprobaciones. Comparar una ruta con juez v2.3 contra una cota es desigual, y por eso no se da un promedio de r2
con v2.3 sobre 13 temas.

Costo: 2.21 USD por las 3 instancias.
