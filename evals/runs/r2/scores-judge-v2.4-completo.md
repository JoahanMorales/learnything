# Ronda r2 completa · calificada con el juez v2.4 (2026-12-04)

**r2 con el juez v2.4, las 13 rutas: 69.9 de 100 · D7 1.69 · D7 verificado 0.91.**

- Es la primera vez que las 13 rutas de r2 pasan por v2.4. `scores-judge-v2.4.md` (tres rutas: T05, T09, T11) queda
  como estaba; este archivo no lo reemplaza.
- La comparación con r3 y r4, la regla de ruido y el plan fijado antes de calificar están en
  `../r4/scores-judge-v2.4.md`. Resumen: r3 supera a r2 por 6.1 puntos y r4 por 8.5 en los 13 temas, las dos
  diferencias por encima del ruido; casi todo viene de D7 (r3 +1.45, r4 +1.63; los 13 temas suben en ambas).
- Un solo juez por ruta. Entre dos jueces de la misma ruta el puntaje se mueve 4.4 puntos en promedio (9 pares de
  r3 y r4): el número de una ruta sola no dice nada; el promedio de la ronda sí se puede comparar.

## Cómo se corrió
- Mismo procedimiento que r4 y en la misma corrida: `../../judge-v2.md` v2.4, la regla fija del paquete
  (`tools/check_evidence.py`), una captura nueva de las páginas, 13 instancias de `claude-sonnet-5-5` a ciegas, tres a
  la vez, mezcladas con las de r4. Las 13 entregaron una salida que el calificador lee; no hubo relanzamientos.
- Salidas, evidencia, índice de comprobaciones, prompt y códigos: `judge-v2/v2.4-completo/`. El texto de las páginas
  no está en el repo.
- `python -X utf8 -I evals/tools/score_table.py evals/runs/r2/judge-v2/v2.4-completo/codes.json evals/runs/r2/judge-v2/v2.4-completo r2 --v24`

## Puntajes por ruta

| Tema | Juez | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | D7 verificado |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | J310 | 2 | 2 | 4 | 4 | 3 | 4 | 1.50 | 3.50 | 73.8 | 0.56 |
| T02 | J223 | 2 | 3 | 3 | 3 | 3 | 4 | 1.74 | 2.50 | 67.1 | 1.09 |
| T03 | J941 | 2 | 1 | 3 | 3 | 2 | 3 | 2.14 | 1.62 | 55.4 | 1.85 |
| T04 | J634 | 3 | 2 | 3 | 4 | 3 | 2 | 2.17 | 3.40 | 72.2 | 1.58 |
| T05 | J943 | 3 | 2 | 3 | 4 | 3 | 2 | 2.25 | 3.20 | 71.7 | 1.10 |
| T06 | J700 | 3 | 2 | 3 | 4 | 3 | 2 | 1.60 | 2.93 | 68.2 | 0.50 |
| T07 | J753 | 3 | 2 | 3 | 4 | 3 | 3 | 0.93 | 3.38 | 69.9 | 0.55 |
| T08 | J656 | 3 | 3 | 4 | 4 | 3 | 4 | 0.91 | 3.54 | 77.9 | 0.00 |
| T09 | J160 | 3 | 3 | 3 | 4 | 3 | 3 | 2.94 | 3.38 | 80.0 | 1.88 |
| T10 | J911 | 2 | 3 | 3 | 4 | 3 | 2 | 1.68 | 3.20 | 68.3 | 0.57 |
| T11 | J197 | 2 | 2 | 3 | 3 | 3 | 4 | 2.09 | 2.88 | 67.4 | 1.81 |
| T12 | J410 | 3 | 3 | 3 | 3 | 3 | 4 | 0.88 | 3.62 | 71.9 | 0.12 |
| T13 | J752 | 2 | 2 | 4 | 4 | 3 | 4 | 1.09 | 1.62 | 65.2 | 0.15 |
| **Promedio** | | **2.54** | **2.31** | **3.23** | **3.69** | **2.92** | **3.15** | **1.69** | **2.98** | **69.9** | **0.91** |

D1–D6 los pone el juez; D7 y D8 los calcula `tools/walk_score.py` con el recorrido del juez. «D7 verificado» cuenta
solo las comprobaciones que el juez vio en el paquete (`sí` y `abierta`).

## Las tres rutas que ya tenían juez v2.4 (revisión de ruido)

| Tema | Antes (`scores-judge-v2.4.md`) | Ahora | Diferencia | D7 antes → ahora |
|---|---|---|---|---|
| T05 | 80.2 | 71.7 | −8.5 | 2.25 → 2.25 |
| T09 | 78.8 | 80.0 | +1.2 | 2.94 → 2.94 |
| T11 | 72.5 | 67.4 | −5.1 | 2.34 → 2.09 |

Diferencia media 4.9 puntos, del tamaño del ruido entre jueces medido en r3 y r4 (4.4). Son otros jueces y otra
captura de las páginas, así que la diferencia mezcla las dos cosas. D7 casi no se mueve (dos de tres idénticos): lo
que cambia entre jueces son los enteros D1–D6.

## D7: qué produce el estudiante y cómo sabe si le salió

- **Comprobaciones (191 pasos):** `sí` 52 · `abierta` 16 · `débil` 100 · `declarada` 17 · `sin abrir` 2 · `no` 4.
  Más de la mitad de los pasos tienen una comprobación `débil`: el estudiante hace algo, pero la ruta no le da contra
  qué compararlo.
- **Comprobaciones externas que el juez pudo ver:** 16 de 38 (42 %). r2 casi no escribe la URL de la comprobación en
  la práctica (1 de 191 pasos), así que la regla del paquete solo recoge esas páginas cuando además son un recurso
  del paso. En r3 fue 53 % y en r4 86 %.
- **Proyecto final:** ninguno con destinatario público; 3 con una persona que lo revisa (T05, T09, T12); 7 sin
  destinatario; 3 rutas sin proyecto (T01, T07, T13).
- **Ajustes del calificador a D7:** último tercio guiado en T06 (−0.20), T07 (−0.20), T08 (−0.50) y T13 (−0.60);
  tres pasos seguidos sin producir en T12 (−1).
- **Recorrido:** 36 pasos que el juez marcó como relleno y 5 donde el estudiante se queda atorado.
- **Horas:** el juez estima 1.13 veces las horas que declara la ruta (r3 1.24, r4 1.13).

## r2 contra las cinco referencias (solo D7; valores de `../../benchmark/resultados-v2.4.md`)

| Referencia | Rutas de r2 por arriba en D7 |
|---|---|
| The Odin Project (3.12) | 0 de 13 |
| CS50x (2.83) | 1 (T09) |
| Khan Academy Estadística | 1 (T09) |
| Khan Academy Finanzas | 5 |

Las cuentas contra las otras referencias y contra r3 y r4 están en `../r4/scores-judge-v2.4.md`.

## Páginas del paquete
- 241 filas del índice (paso × página), 240 páginas distintas, 1 no leída: la ficha del SAT de T06 (0 caracteres,
  dos intentos).
- Leídas que no muestran lo que la práctica cita, según los jueces: los índices de cursos de Inria y de Google sin la
  página del ejercicio; OpenStax sin el apartado de soluciones.
- Una apertura en vivo en toda la ronda; falló y no cambió ningún `comprueba`.

## Costo
15.05 USD por las 13 instancias (`tools/gen_stats.py` sobre las transcripciones), 1.16 por juez. La corrida completa
(30 instancias, r4 incluida) costó 36.12. No incluye al orquestador.

## Desvíos y límites
- Los desvíos de la corrida (tres procesos de captura en paralelo, un reintento de las páginas con 0 caracteres,
  jueces que usaron la consola para leer el paquete) están en `../r4/scores-judge-v2.4.md`, «Desvíos del plan».
- **El juez v2.4 no cumple sus propios criterios** (`../../benchmark/resultados-v2.4.md`); es el instrumento de
  trabajo por decisión del dueño.
- Un juez por ruta: ninguna ruta de r2 tiene par, y el ruido se mide con los pares de r3 y r4.
- r2 recibe menos crédito de D7 en parte porque el juez no ve sus comprobaciones (42 % visibles). El D7 verificado
  (0.91) es un piso: no dice que las otras comprobaciones no existan, dice que no se pudieron ver.
- Las 13 rutas se calificaron; no quedó ninguna sin puntaje.
