# Ronda r2 · tres rutas calificadas con el juez v2.4 (2026-12-04)

**No es una recalificación de r2.** Se corrieron T05, T09 y T11, con un juez v2.4 cada una: las mismas tres de
v2.3, fijadas antes de ver ningún puntaje v2.4, para decidir las expectativas 9 y 10
(`../../benchmark/resultados-v2.4.md`). `scores-judge-v2.3.md`, `scores-judge-v2.2.md` y `scores-judge-v2.md` quedan
como están.

- Salidas, evidencia, índice de comprobaciones, prompt y códigos: `judge-v2/v2.4/`.
- `python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/v2.4/codes.json evals/runs/r2/judge-v2/v2.4 r2 --v24`

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | D7 verificado | D7 v2.3 | Puntaje v2.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T05 | 3.00 | 3.00 | 4.00 | 4.00 | 3.00 | 3.00 | 2.25 | 3.47 | 80.2 | 1.10 | 2.25 | 80.2 |
| T09 | 3.00 | 3.00 | 2.00 | 4.00 | 3.00 | 4.00 | 2.94 | 3.08 | 78.8 | 1.88 | 2.94 | 80.6 |
| T11 | 3.00 | 2.00 | 3.00 | 3.00 | 3.00 | 4.00 | 2.34 | 3.00 | 72.5 | 1.81 | 1.80 | 76.9 |
| **Promedio (3)** | 3.00 | 2.67 | 3.00 | 3.67 | 3.00 | 3.67 | **2.51** | 3.18 | **77.2** | 1.60 | 2.33 | 79.2 |

## T09 y T05 dan el mismo D7 que en v2.3: se comprobó que no es un error
Son salidas distintas de jueces distintos (v2.3: `J681` y `J705`; v2.4: `J673` y `J308`), leídas desde la carpeta
v2.4. Comparando el valor inicial de cada celda de la tabla por paso: en T09 difieren 33 de 104 celdas y en T05, 39
de 120. El D7 coincide porque coincide lo único que entra en él:
- **T09:** la columna `comprueba` salió igual (6 `sí`, 6 `débil`, 1 `declarada`) y el proyecto también (`persona`,
  desde el paso 1): v = 0.731, p = 0.75. Lo que difiere (`puedo` en 5 pasos, `usa_previos` en 3, horas) no entra en D7.
- **T05:** tres pasos pasaron de `sí` a `abierta` (los dos valen 1) y uno de `débil` a `declarada` (los dos valen
  0.5): v = 0.5, p = 0.75. Cambiaron D2 (4 → 3) y D6 (2 → 3), que se compensan en el total.
- Ninguna de las dos tiene ajustes, así que la fórmula v2.3 y la v2.4 dan lo mismo sobre cada salida. Las
  transcripciones de los dos jueces no tocan la carpeta v2.3 ni los archivos de puntajes.

Qué vieron los jueces:
- **T09 (2.94):** de 4 comprobaciones externas, 0 `abierta`: 3 quedan `débil` (el criterio solo confirma forma) y la
  de contraste `declarada` (la página del video no trae las cifras ni la herramienta). Proyecto `persona`.
- **T05 (2.25):** 3 `abierta` (las páginas muestran la regla o la clave que la práctica cita), 2 `declarada` (dos
  videos sin transcripción), 10 `débil`. Proyecto `persona` (un par de Pramp o un amigo).
- **T11 (2.34, +0.54):** 3 `abierta`, 2 `declarada`, 1 `sin abrir`; 4 pasos `relleno`; integrador
  `sin destinatario`. Sube respecto de v2.3 porque esta salida no lleva ajustes (en v2.3 el último tercio salió `guiado` en 60 %). El
  paquete trae la portada de los cursos (Inria, Google) y no la página del ejercicio ni el dataset.

Contra las referencias con v2.4 (CS50x 2.83, The Odin Project 3.12): T09 queda 0.11 arriba de CS50x y debajo de
Odin; T05 y T11, debajo de las dos. La expectativa 9 falla por T09, con un solo juez y por menos que la brecha entre
los dos jueces de CS50x (0.23).

## Las otras 10 rutas: fórmula v2.4 sobre su tabla v2.1 (no es una calificación v2.4)
Celdas viejas (`sí` y `real` con crédito completo), así que es una cota superior de lo que daría la misma tabla.
`python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/codes.json evals/runs/r2/judge-v2 r2 --v24`

| Tema | T01 | T02 | T03 | T04 | T06 | T07 | T08 | T10 | T12 | T13 |
|---|---|---|---|---|---|---|---|---|---|---|
| D7, fórmula v2.4 | 2.44 | 2.30 | 2.81 | 2.78 | 1.95 | 2.25 | 2.41 | 1.38 | 1.44 | 2.81 |
| D7, fórmula v2.3 | 2.44 | 2.30 | 2.81 | 2.78 | 1.15 | 2.25 | 2.41 | 1.38 | 1.44 | 2.81 |

Solo cambia T06 (1.15 → 1.95): tenía el −1 entero por `abierto` en el primer tercio, que v2.4 hace proporcional.
Las 10 cotas quedan debajo de CS50x (2.83) y de Odin (3.12). Con esas cotas más las tres v2.4, T11 (2.34) queda
séptima de 13: la expectativa 10 falla. Comparar una ruta con juez v2.4 contra una cota es desigual, y por eso no
se da un promedio de r2 con v2.4 sobre 13 temas.

Costo: 2.61 USD por las 3 instancias. Páginas del paquete: 52 filas, todas leídas. Aperturas en vivo: 0.
