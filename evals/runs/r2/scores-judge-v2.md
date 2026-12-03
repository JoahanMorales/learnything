# Ronda r2 · recalificada con la rúbrica v2 y el juez v2.1 (2026-12-03)

Las mismas 13 rutas de `T01.json`–`T13.json` (sin cambios), calificadas otra vez porque `RUBRIC.md` v2 obliga a
recalificar r2 antes de compararla con r3. `scores.md` (rúbrica v1, juez v1) se conserva tal cual.

- **Juez:** `evals/judge-v2.md` **v2.1**, `claude-sonnet-5-5`, una instancia nueva por ruta, ruta a ciegas con código
  `Jnnn` y la evidencia de `judge_evidence.py`. Cada instancia recibió la fila del tema y, en T01, T02, T07 y T13, el
  temario fijado. Fase A (recorrido del alumno) escrita antes de calificar.
- **Salidas:** `judge-v2/<código>.judge.md`, `judge-v2/<código>.evidence.md`, `judge-v2/codes.json` (código → tema),
  `judge-v2/retest/` (segunda calificación de T09 y T11).
- **Compuertas:** no se volvieron a correr; son las de `scores.md`.
- **T14** no existe en r2 (ver `scores.md`). **Prueba final (T15–T20):** no se tocó.

## Resultado
**r2 con rúbrica v2 = 72.9 / 100 en 13 temas.** Con la rúbrica v1 y el juez v1 era 77.6; los dos números no se
comparan entre sí (otros pesos, otra D7, una dimensión nueva). El punto de partida para r3 es 72.9.

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje v2 | v1 (`scores.md`) |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 Cálculo diferencial | 2 | 2 | 4 | 4 | 3 | 4 | 2 | 3 | 73.8 | 73.8 |
| T02 Bases de datos | 2 | 3 | 3 | 3 | 3 | 4 | 2 | 2 | 66.2 | 71.2 |
| T03 Nube y DevOps | 2 | 2 | 4 | 3 | 3 | 4 | 2 | 2 | 66.2 | 65.0 |
| T04 Fotografía con celular | 2 | 3 | 3 | 4 | 3 | 4 | 2 | 3 | 73.8 | 73.8 |
| T05 Inglés para entrevistas | 3 | 4 | 4 | 4 | 3 | 2 | 3 | 3 | 81.2 | 77.5 |
| T06 Finanzas personales | 3 | 3 | 3 | 4 | 3 | 3 | 1 | 3 | 71.2 | 83.8 |
| T07 Química orgánica | 2 | 2 | 3 | 4 | 3 | 4 | 2 | 3 | 71.2 | 80.0 |
| T08 Guitarra acústica | 3 | 3 | 4 | 4 | 3 | 4 | 2 | 3 | 80.0 | 96.2 |
| T09 Diseño UX/UI | 4 | 3 | 3 | 4 | 3 | 4 | 4 | 3 | 88.8 | 81.2 |
| T10 Historia de México s. XX | 2 | 2 | 3 | 4 | 3 | 2 | 1 | 2 | 58.8 | 85.0 |
| T11 Machine learning | 2 | 3 | 3 | 4 | 3 | 4 | 2 | 3 | 73.8 | 65.0 |
| T12 Cocina y nutrición | 3 | 3 | 3 | 3 | 3 | 4 | 1 | 3 | 70.0 | 76.2 |
| T13 Estadística (FCPyS) | 3 | 2 | 3 | 4 | 2 | 4 | 2 | 3 | 72.5 | 80.0 |
| **Promedio** | **2.54** | **2.69** | **3.31** | **3.77** | **2.92** | **3.62** | **2.00** | **2.77** | **72.9** | 77.6 |

Tabla generada con `python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/codes.json
evals/runs/r2/judge-v2 r2`. Puntaje = Σ (Dn / 4 × peso), pesos v2: D1 15 · D2 10 · D3 10 · D4 15 · D5 10 · D6 10 ·
D7 15 · D8 15.

## Qué cambió con el juez v2
- **D7 pasó de 4.00 en las 13 rutas (juez v1) a 2.00 de promedio**, con rango 1–4. Es la dimensión más baja de r2.
  El motivo que más se repite: **no hay proyecto con entregable y destinatario reales**. 9 de 13 rutas quedan en
  `proyecto = no` aunque su v sea alta (T11 y T13: 94 %; T08: 85 %; T01 y T03: 81 %; T04: 80 %), y sin proyecto la
  tabla no pasa de 2. En T04, T11 y T03 el paso final se parece a un proyecto, pero se queda en el celular, en un
  dataset público sin lector o se destruye (`destroy`): el juez no lo cuenta.
- **D7 = 1:** T06 (v = 47 %: 8 prácticas sin clave ni condición verificable), T10 (prácticas de resumen seguidas en los
  pasos 1, 3, 5, 6 y 7) y T12 (pasos 11–13 seguidos de «sigue el video»).
- **D8 (nueva) = 2.77.** Ninguna ruta saca 4. T02, T03 y T10 sacan 2: pasos donde el alumno se atora porque la práctica
  usa algo que la ruta no enseñó (T03: una aplicación con pruebas y base de datos antes del paso 9; T10: el sistema
  político posrevolucionario en los pasos 9 y 10).
- **D5 = 2.92:** en casi todas el recorrido del juez da más horas que las pedidas (T01 59 h contra 48; T02 ~60 contra
  50; T09 ~78 contra 60; T13 ~72 contra 60).
- **D6 = 3.62** es la dimensión más alta junto con D4: los `por_que` dicen qué agregan y los pasos tardíos usan los
  anteriores. Bajan T05 y T10 (2).

## Ruido del juez (2 rutas calificadas dos veces, no 3)
`judge-v2.md` pide 3 rutas; el tope de 30 subagentes de la sesión alcanzó para 2 (`judge-v2/retest/`).

| Tema | Calificación | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|---|---|---|---|
| T09 | 1.ª (la de la tabla) | 4 | 3 | 3 | 4 | 3 | 4 | 4 | 3 | 88.8 |
| T09 | 2.ª | 4 | 3 | 3 | 4 | 3 | 4 | 2 | 2 | 77.5 |
| T11 | 1.ª (la de la tabla) | 2 | 3 | 3 | 4 | 3 | 4 | 2 | 3 | 73.8 |
| T11 | 2.ª | 3 | 3 | 3 | 4 | 3 | 4 | 2 | 3 | 77.5 |

- **T09 cambia 11.2 puntos, y D7 cambia 2 (de 4 a 2).** Las dos instancias ven el mismo proyecto real; difieren en
  `comprueba` de los pasos 2, 3, 5 y 6 (la 1.ª lo dio por bueno, la 2.ª pidió clave o señal externa): v = 92 % contra
  62 %, y 62 % queda a 3 puntos del ancla de 65. En D8 una contó t = 0 y la otra t = 1 (paso 3).
- **T11 cambia 3.8 puntos**, por D1 (2 contra 3). D2–D8 iguales.
- Con solo 2 pares: una diferencia de **menos de ~11 puntos en una ruta, o de menos de 2 en D7 de una ruta, no cuenta
  como cambio**. El ruido del promedio de 13 rutas no se midió; si los pares fueran típicos e independientes, sería del
  orden de 2–3 puntos, pero eso es una estimación, no una medición.
- La causa es `comprueba`: es un juicio por paso y D7 depende de umbrales (50, 65, 90). Queda como pendiente del juez.

## Expectativas 9 y 10 (`benchmark/expectativas.md`)
- **9 · r2 por debajo de CS50x y The Odin Project en D7 (ambas 3): falla en sentido estricto.** 11 de 13 rutas quedan
  por debajo (D7 1 o 2) y el promedio es 2.00, pero T05 empata (3) y T09 queda arriba (4). En su segunda calificación
  T09 saca 2, así que su 4 está dentro del ruido.
- **10 · T11 entre las mejores de r2 en D7: falla.** T11 saca 2 en las dos calificaciones, igual que otras 7 rutas y
  por debajo de T09 y T05. Su v es de las más altas (94 %), pero el proyecto del paso 16 no tiene destinatario y la
  tabla no distingue entre 2 con v = 94 % y 2 con v = 64 %.

Con la expectativa 2 (Full Stack Open, ver `benchmark/resultados.md`), el juez v2.1 falla 3 de 10: **según la regla de
`RUBRIC.md` §5 toca otro ajuste del prompt antes de darlo por validado.** No se hizo en esta sesión (tope de
subagentes).

## Para r3 (lo que más sube, según las «3 mejoras» de cada salida)
1. Un proyecto con entregable y destinatario que existan, que empiece antes del último tercio (aparece en las mejoras de casi todas las rutas sin proyecto).
2. Cada práctica con su forma de comprobarse: clave, resultado esperado, lista de requisitos, respuesta de una persona.
3. No usar en una práctica lo que la ruta no enseñó (T03, T10, T07) y un primer resultado visible antes del 15 %
   de las horas (T08: la primera canción llega a las ~37 h; T09: ~17–34 %).
4. Horas reales: las declaradas quedan 10–30 % por debajo del recorrido.
