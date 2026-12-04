# Ronda r3 · calificada con el juez v2.3 (2026-12-03)

**r3 con v2.3 = 77.3 / 100 en 14 temas (v2.2.1: 78.6); 78.3 en los 13 temas que comparte con r2. D7 promedio 3.11
(v2.2.1: 3.81).** El techo de D7 desapareció: una sola ruta en 4.00 (antes 7), rango 2.60–4.00.

Antes de usar el número:
1. **El juez v2.3 no cumple sus propios criterios** (`../../benchmark/resultados-v2.3.md`): pasa ruido y «r3 sin
   techo», falla las expectativas del benchmark (3 de 10) porque no pudo ver las comprobaciones de los cursos de
   referencia. Sirve para ordenar rutas generadas entre sí; no para compararlas con CS50x o The Odin Project.
2. **Un juez por ruta en 11 de las 14** (dos en T01, T03 y T14, elegidas al azar antes de calificar). Los puntajes
   v2.2.1 eran promedio de dos. La brecha media entre dos jueces de la misma ruta es de 4 a 6 puntos, así que una
   diferencia de pocos puntos en una ruta sola no dice nada.
3. `scores-judge-v2.2.md` queda como está. Este archivo no lo reemplaza.

## Cómo se corrió
- `../../judge-v2.md` v2.3 (commit anterior a la primera calificación), `RUBRIC.md` y las rutas sin tocar. 17
  instancias nuevas de `claude-sonnet-5-5`, a ciegas, con código nuevo; ninguna vio puntajes anteriores, a otro juez
  ni las notas del generador. Salidas, evidencia, prompt y mapa de códigos en `judge-v2.3/`.
- `python -X utf8 -I evals/tools/score_table.py evals/runs/r3/judge-v2.3/codes.json evals/runs/r3/judge-v2.3 r3 --v23`

## Puntajes por ruta

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | Jueces | D7 verificado | D7 v2.2.1 | ΔD7 | Puntaje v2.2.1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 3.00 | 2.00 | 3.00 | 4.00 | 2.50 | 4.00 | 3.31 | 3.34 | 79.9 | 2 | 2.91 | 3.91 | −0.60 | 78.8 |
| T02 | 3.00 | 2.00 | 3.00 | 3.00 | 3.00 | 3.00 | 3.29 | 3.41 | 75.1 | 1 | 2.76 | 4.00 | −0.71 | 73.0 |
| T03 | 3.00 | 2.00 | 3.00 | 4.00 | 2.00 | 4.00 | 3.24 | 2.00 | 73.4 | 2 | 2.88 | 3.41 | −0.17 | 78.0 |
| T04 | 2.00 | 3.00 | 3.00 | 3.00 | 3.00 | 4.00 | 4.00 | 3.14 | 78.0 | 1 | 4.00 | 4.00 | 0.00 | 79.3 |
| T05 | 3.00 | 3.00 | 3.00 | 3.00 | 3.00 | 4.00 | 2.60 | 3.54 | 78.0 | 1 | 1.19 | 4.00 | −1.40 | 84.8 |
| T06 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 3.00 | 3.00 | 3.20 | 77.0 | 1 | 2.00 | 4.00 | −1.00 | 70.4 |
| T07 | 2.00 | 2.00 | 3.00 | 4.00 | 2.00 | 4.00 | 2.69 | 3.45 | 73.1 | 1 | 1.55 | 3.39 | −0.70 | 79.5 |
| T08 | 3.00 | 3.00 | 3.00 | 4.00 | 3.00 | 4.00 | 2.71 | 3.08 | 80.5 | 1 | 1.65 | 3.54 | −0.83 | 78.9 |
| T09 | 3.00 | 4.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.08 | 3.78 | 83.2 | 1 | 2.17 | 4.00 | −0.92 | 88.3 |
| T10 | 2.00 | 2.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.06 | 3.25 | 72.4 | 1 | 2.12 | 3.62 | −0.56 | 69.1 |
| T11 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.10 | 3.33 | 80.4 | 1 | 2.40 | 3.90 | −0.80 | 81.6 |
| T12 | 3.00 | 4.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.19 | 3.45 | 86.2 | 1 | 2.85 | 3.59 | −0.40 | 86.1 |
| T13 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 3.00 | 3.40 | 3.60 | 80.0 | 1 | 3.25 | 4.00 | −0.60 | 82.3 |
| T14 | 2.50 | 2.00 | 2.00 | 3.00 | 3.00 | 3.00 | 2.91 | 2.42 | 65.6 | 2 | 2.17 | 4.00 | −1.09 | 70.0 |
| **Promedio (14)** | 2.75 | 2.50 | 2.93 | 3.57 | 2.82 | 3.71 | **3.11** | 3.21 | **77.3** | | 2.42 | 3.81 | −0.70 | 78.6 |

D7 verificado: la misma fórmula contando solo comprobaciones `sí` y `abierta`, y `persona` como `sin destinatario`.
Con D1–D6 y D8 de v2.2.1 (dos jueces) y solo D7 de v2.3, el total sería 76.0: la bajada de D7 (−0.70 de 4, peso 15)
vale −2.6 puntos; el resto de la diferencia entre 78.6 y 77.3 es variación de D1–D6 y D8 con jueces nuevos (+1.3).

## D7: distribución antes y después

| | v2.2.1 | v2.3 |
|---|---|---|
| Promedio | 3.81 | 3.11 |
| Mínimo · mediana · máximo | 3.39 · 3.96 · 4.00 | 2.60 · 3.09 · 4.00 |
| Desviación estándar | 0.23 | 0.34 |
| Rutas en 4.00 | 7 | 1 (T04) |
| Rutas con D7 ≥ 3.90 | 9 | 1 |
| `comprueba` con crédito completo | 488 de 488 celdas (`sí`) | 223 de 319 (`sí` 126, `abierta` 97) |
| `comprueba` con medio crédito o tasa | 0 | 94 (`débil` 45, `declarada` 43, `sin abrir` 6) |
| `comprueba = no` | 0 | 2 |
| Proyecto | `real` con p = 1 en las 28 salidas | `público` en 6 rutas, `persona` en 8; p de 0.60 a 1.00 |

Orden con v2.3: T04 4.00 · T13 3.40 · T01 3.31 · T02 3.29 · T03 3.24 · T12 3.19 · T11 3.10 · T09 3.08 · T10 3.06 ·
T06 3.00 · T14 2.91 · T08 2.71 · T07 2.69 · T05 2.60.

## Qué rutas se movieron más y por qué (razones de los jueces en `judge-v2.3/`)

| Tema | ΔD7 | Por qué |
|---|---|---|
| T05 | −1.40 | Ninguna comprobación quedó `sí`: 6 `débil` (cuentan presencia, no uso correcto), 4 `declarada` (freeCodeCamp vacío, un video solo con título, dictado del teléfono), 3 `abierta`. Proyecto `persona` (compañero de Tandem o colega) |
| T14 | −1.09 | Laboratorios que no muestran la marca «Solved», netacad solo con título, HTB con cuenta; 2 o 3 `débil`. Paso 8 `atorado` (pide Burp Suite, que la ruta no enseña) baja f. Destinatario familiar: `persona` |
| T06 | −1.00 | 5 de 10 comprobaciones dependen de calculadoras que el juez no pudo ejecutar (pago mínimo, INEGI, cetesdirecto, CONSAR) o de un curso que no conectó: `declarada`. Las dos claves en PDF sí se vieron. Destinatario del hogar: `persona` |
| T09 | −0.92 | 7 `débil`; las 4 comprobaciones externas (herramienta de contraste, foro) `declarada`. Proyecto `público` (foro de Open Source Design, vista la página de cómo unirse) |
| T08 | −0.83 | 3 videos de YouTube solo con título (`declarada`); 4 `débil` (opinión de quien escucha); paso de Fa `relleno`. `persona` |
| T11 | −0.80 | 6 `débil`, 3 `declarada` (Kaggle solo título, ficha del INEGI con error); proyecto `persona` porque Kaggle no abrió |
| T02 | −0.71 | 3 `débil`, 3 `declarada` (AprendeSQL «Cargando ejercicios…», Khan); paso 1 `relleno`. Proyecto `público` (GitHub) |
| T07 | −0.70 | 7 `débil`, 6 `declarada` (las claves de OpenStax que la ruta cita dan 404), 1 `no` (la guía no trae la comparación que la práctica dice). Proyecto `público` (Wikipedia) |
| T04 | 0.00 | 6 de 7 comprobaciones autocontenidas y la séptima vista en Commons; destino `público` abierto. Es la única que conserva 4.00: 7 pasos, 2 aperturas |

Las cinco rutas con destinatario «una persona que conoces» (T01, T06, T08, T12, T14) quedan `persona` (d = 0.75) con
todos sus jueces: D7 promedio 3.02 contra 3.16 de las otras nueve. Con v2.2.1 eran 3.81 y 3.81.

## r3 contra r2 con v2.3

Solo hay r2 con v2.3 en T05, T09 y T11 (un juez; `../r2/scores-judge-v2.3.md`). En esos tres temas:

| | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|---|---|---|
| r3 v2.3 (T05, T09, T11) | 3.00 | 3.00 | 3.00 | 3.33 | 3.00 | 4.00 | 2.93 | 3.55 | 80.5 |
| r2 v2.3 (T05, T09, T11) | 2.67 | 3.33 | 3.00 | 4.00 | 3.33 | 3.33 | 2.33 | 3.46 | 79.2 |
| r3 − r2, v2.3 | +0.33 | −0.33 | 0.00 | −0.67 | −0.33 | +0.67 | **+0.60** | +0.09 | **+1.3** |
| r3 − r2 en esos tres temas, v2.2 | | | | | | | +0.36 | | +0.9 |

- En los tres temas r3 sigue arriba en D7 (+0.60) y en total (+1.3), con un juez por ruta: menos que la brecha
  entre dos jueces. Esos tres son los temas donde r2 tenía su D7 más alto, así que no representan a los 13.
- No hay total de r2 con v2.3 sobre 13 temas. Lo más cercano es la fórmula v2.3 sobre las tablas v2.1 de r2
  (celdas viejas, cota superior): D7 2.50 en 13 temas, contra 3.13 de r3 v2.3 en los mismos 13.

## Ruido (T01, T03, T14)

| Tema | ΔD1 | ΔD2 | ΔD3 | ΔD4 | ΔD5 | ΔD6 | ΔD7 | ΔD8 | ΔPuntaje |
|---|---|---|---|---|---|---|---|---|---|
| T01 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.08 | 0.85 | 5.4 |
| T03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.30 | 0.29 | 2.2 |
| T14 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.00 | 0.58 | 0.31 | 9.8 |
| **Media** | 0.33 | 0.00 | 0.00 | 0.00 | 0.33 | 0.67 | **0.32** | 0.48 | 5.8 |

- D7 0.32 con v2.3 contra 0.16 con v2.2.1, pero aquella cifra estaba inflada por el tope (8 de 14 brechas en 0.00).
- T01, 34 pasos: los dos jueces listaron las mismas 26 comprobaciones externas, les tocaron tramos distintos y los
  dos acabaron con 24 `abierta` gracias a las URL compartidas (D7 3.26 y 3.35). La regla de tramos funcionó ahí.
- T14: las mismas páginas cargaron para un juez y no para el otro (`abierta` 2 contra 5).
- T03: uno listó 5 comprobaciones externas y el otro 2 (trató como autocontenidas las que escriben su salida).

## Páginas que no cargaron
- **YouTube:** toda página de video devolvió solo el título (T05, T08, T10 cinco videos, T12). Esas
  comprobaciones quedan `declarada`.
- **PDF:** todos los que la herramienta guardó se leyeron con `tools/pdf_text.py` (T01 guía de la UNAM, 79 páginas;
  T02 cinco PDF; T06 Guía familiar y cuadernos; T07 dos guías del CCH y la norma; T11 comunicado y diccionario del
  INEGI; T12 Secretaría de Salud). El PDF de la UNAM de T02 es casi todo imagen.
- **Sin contenido o con error:** datos.gob.mx HTTP 403 (los dos jueces de T03); registro de azurerm solo título
  (T03); evaluación de práctica AZ-900 con cuenta (T03); freeCodeCamp B1 vacío (T05); curso de CONDUSEF
  ECONNREFUSED, cetesdirecto solo título, calculadoras del INEGI, CONSAR y pago mínimo sin salidas, SIPRES sin
  búsqueda por nombre (T06); claves de OpenStax `chapter-7` y `chapter-20` con 404 (T07); web.dev nombra las
  herramientas de contraste sin mostrar su salida y el registro del foro se dibuja con JavaScript (T09); dos
  páginas de Wikipedia con 404 (T10); kaggle.com (docs, learn, code) solo título y ficha de descarga del INEGI con
  error (T11); Khan «Client Challenge» y error de carga, AprendeSQL «Cargando ejercicios…» y progreso con sesión de
  GitHub (T02); Natas ECONNREFUSED para un juez, netacad solo título, laboratorios de PortSwigger sin marca
  «Solved», HTB Academy con cuenta (T14).
- **Hallazgos sobre las rutas que v2.2.1 no vio:** T02 cita diapositivas de respuestas con otro número (38–41, no
  37–40) y otros estados de transacción; T07 cita una comparación que la guía no trae; T13 cita un contador de
  SCITEL que no existe; T10 dice que la cronología está al final del capítulo y está al inicio; T03: la guía de kind
  no trae lo que el paso 21 dice, y el crédito de Azure dura 30 días.

## Costo
16.20 USD por las 17 instancias (0.95 por juez; v2.2.1: 0.74), medido con `tools/gen_stats.py` sobre las
transcripciones. De 173 a 762 segundos activos por juez. No incluye la sesión orquestadora.

## Qué no dice esta calificación
- No dice si un alumno real aprende más. El juez es un modelo que hace de alumno.
- No dice que r3 tenga mejor práctica que los cursos de referencia: el juez no pudo ver las comprobaciones de esos
  cursos (`../../benchmark/resultados-v2.3.md`).
- T15–T20 no se abrieron ni se usaron. No se empezó una ronda 4 ni se cambió el playbook.
