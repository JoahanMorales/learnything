# Ronda r3 · calificada con el juez v2.2.1 (2026-12-03)

**r3 = 78.6 / 100 en 14 temas; 79.2 en los 13 temas que comparte con r2 (r2 = 76.4). D7 promedio 3.81 (r2 2.59).**
Las 14 rutas se calificaron; ningún juez falló y ningún paso quedó `sin dato`.

Tres cosas que hay que leer junto con ese número:

1. **El juez no está validado formalmente.** v2.2 falló 1 de 10 expectativas del benchmark y midió ruido de D7 de 0.51
   contra un límite de 0.5 (`../../benchmark/resultados-v2.2.md`); la regla v2.2.1 (`sin dato` con menos de 3 pasos)
   se agregó después de ver el benchmark. El dueño decidió seguir. Estos puntajes son mediciones con ese instrumento.
2. **D7 llegó al techo.** 7 de 14 rutas sacan 4.00 y la más baja 3.39. En las 28 salidas, `comprueba` es `sí` en los
   244 pasos de cada juez (488 de 488 celdas) y `proyecto = real` con inicio antes del último tercio en las 28. Con D7
   pegada al tope ya no separa rutas de r3 entre sí. Casi toda la subida del total contra r2 viene de aquí
   (D7 +1.20 de 4 con peso 15 = +4.5 puntos; el resto de las dimensiones suma −1.6).
3. **La comparación con r2 no es de igual a igual.** r2 se recalculó sobre una sola instancia v2.1 por ruta (tablas
   escritas con las definiciones de v2.1); r3 lleva dos instancias nuevas v2.2.1 por ruta. T14 no existe en r2.

## Cómo se corrió
- Mismo procedimiento que `../r2/scores-judge-v2.2.md` y el benchmark v2.2; `judge-v2.md`, `RUBRIC.md` y las rutas no
  se tocaron. `tools/judge_evidence.py` por ruta con código aleatorio (dos códigos por ruta), `tools/judge_brief.py`
  para `juez.md` (solo las reglas) y el mismo prompt de instancia que en v2.2, con la fila del tema y, en T01, T02,
  T07 y T13, el temario fijado.
- 28 instancias nuevas de `claude-sonnet-5-5` (2 por ruta, 3 a la vez, 0 reintentos). Ninguna recibió puntajes de r2,
  la salida del otro juez ni las notas del generador (`route.json` va sin `generador`, `notas`, costo ni bitácora).
- Salidas, evidencia y mapa de códigos: `judge-v2.2/` (`codes.json`). El mapa se publicó al terminar los 28.
- Comando: `python -X utf8 -I evals/tools/score_table.py evals/runs/r3/judge-v2.2/codes.json evals/runs/r3/judge-v2.2 r3 --v22`

## Puntajes por ruta (promedio de dos jueces)

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | Juez 1 | Juez 2 | Brecha | r2 | r3 − r2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 2.00 | 2.50 | 3.00 | 4.00 | 2.00 | 4.00 | 3.91 | 3.43 | 78.8 | 76.5 | 81.1 | 4.6 | 76.3 | +2.5 |
| T02 | 3.00 | 1.50 | 3.00 | 3.00 | 3.00 | 3.50 | 4.00 | 2.13 | 73.0 | 73.5 | 72.5 | 1.1 | 71.6 | +1.4 |
| T03 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.41 | 2.39 | 78.0 | 76.1 | 80.0 | 3.9 | 71.6 | +6.4 |
| T04 | 2.00 | 3.50 | 3.00 | 3.00 | 3.00 | 4.00 | 4.00 | 3.14 | 79.3 | 78.0 | 80.5 | 2.5 | 78.6 | +0.7 |
| T05 | 3.00 | 3.00 | 3.00 | 3.00 | 3.50 | 4.00 | 4.00 | 3.62 | 84.8 | 86.3 | 83.3 | 3.1 | 85.8 | −1.0 |
| T06 | 2.00 | 2.00 | 2.00 | 4.00 | 2.50 | 2.00 | 4.00 | 3.10 | 70.4 | 71.2 | 69.5 | 1.8 | 72.6 | −2.2 |
| T07 | 2.50 | 2.50 | 3.00 | 4.00 | 2.50 | 4.00 | 3.39 | 3.32 | 79.5 | 83.0 | 76.0 | 7.0 | 73.1 | +6.4 |
| T08 | 3.00 | 3.00 | 2.50 | 4.00 | 3.00 | 3.00 | 3.54 | 2.83 | 78.9 | 80.0 | 77.7 | 2.4 | 85.3 | −6.4 |
| T09 | 3.00 | 3.00 | 3.00 | 4.00 | 3.50 | 4.00 | 4.00 | 3.56 | 88.3 | 84.2 | 92.5 | 8.3 | 86.7 | +1.6 |
| T10 | 2.50 | 2.00 | 2.50 | 1.50 | 3.00 | 4.00 | 3.62 | 3.12 | 69.1 | 72.2 | 65.9 | 6.2 | 60.9 | +8.2 |
| T11 | 3.00 | 2.50 | 3.00 | 4.00 | 3.00 | 4.00 | 3.90 | 2.52 | 81.6 | 80.1 | 83.0 | 2.9 | 79.6 | +2.0 |
| T12 | 3.00 | 3.50 | 3.00 | 4.00 | 3.00 | 4.00 | 3.59 | 3.36 | 86.1 | 87.5 | 84.7 | 2.8 | 73.5 | +12.6 |
| T13 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 4.00 | 4.00 | 2.95 | 82.3 | 84.4 | 80.2 | 4.1 | 77.0 | +5.3 |
| T14 | 2.00 | 2.00 | 2.00 | 3.50 | 3.00 | 3.00 | 4.00 | 2.50 | 70.0 | 68.4 | 71.6 | 3.2 | — | — |
| **Promedio (14)** | 2.64 | 2.50 | 2.79 | 3.57 | 2.93 | 3.68 | **3.81** | **3.00** | **78.6** | | | 3.8 | | |

Juez 1 y Juez 2 son los códigos de `judge-v2.2/codes.json` en ese orden. La columna r2 es el puntaje de
`../r2/scores-judge-v2.2.md` (una instancia).

## r3 contra r2

| | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|---|---|---|
| r3, 14 temas | 2.64 | 2.50 | 2.79 | 3.57 | 2.93 | 3.68 | 3.81 | 3.00 | 78.6 |
| r3, 13 compartidos (T01–T13) | 2.69 | 2.54 | 2.85 | 3.58 | 2.92 | 3.73 | 3.80 | 3.04 | 79.2 |
| r2, 13 temas | 2.54 | 2.69 | 3.31 | 3.77 | 2.92 | 3.62 | 2.59 | 3.10 | 76.4 |
| r3 − r2 en los 13 | +0.15 | −0.15 | −0.46 | −0.19 | 0.00 | +0.12 | **+1.20** | −0.07 | **+2.9** |

- En los 13 temas compartidos: +2.9 puntos. 10 temas suben y 3 bajan (T08 −6.4, T06 −2.2, T05 −1.0).
- Con los 14: 78.6. T14 (70.0) es la segunda más baja de la ronda y baja el promedio 0.6; no tiene par en r2.
- Suben D7 (+1.20), D1 (+0.15) y D6 (+0.12). Bajan D3 (−0.46), D4 (−0.19), D2 (−0.15) y D8 (−0.07). D5 queda igual.
- El +2.9 es menor que la brecha media entre dos jueces de la misma ruta (3.8 puntos por ruta). Sobre un promedio de
  13 rutas el ruido es más chico que eso, pero no se midió aquí; la diferencia de D7 (+1.20) sí es mucho mayor que
  su brecha (0.16).

## D7: distribución y posición contra el benchmark

Orden: T02, T04, T05, T06, T09, T13, T14 = 4.00 · T01 3.91 · T11 3.90 · T10 3.62 · T12 3.59 · T08 3.54 · T03 3.41 ·
T07 3.39. Mínimo 3.39, mediana 3.96, promedio 3.81. En r2 el rango era 1.15–3.77.

| Referencia (benchmark v2.2) | D7 | Rutas de r3 por encima |
|---|---|---|
| Full Stack Open | 3.55 | 11 de 14 (quedan abajo T08 3.54, T03 3.41, T07 3.39) |
| Google UX Design | 3.44 | 12 de 14 (abajo T03 y T07) |
| CS50x | 3.17 | 14 de 14 |
| The Odin Project | 3.16 | 14 de 14 |
| Promedio de las 10 referencias | 2.58 | 14 de 14 |

- Con la fórmula del benchmark (solo D2, D3, D6, D7, D8, sobre 60): r3 = 79.9 en 14 temas; referencias 73.8,
  controles 31.6; r2 da 75.7 con la misma fórmula sobre su tabla. Por ruta: T05 89.3, T09 88.9, T04 88.4, T12 87.2,
  T01 85.4, T07 81.5, T13 80.9, T11 79.7, T10 77.6, T08 75.2, T03 73.8, T02 71.7, T14 69.8, T06 69.4.
- La expectativa 9 del benchmark pedía que las rutas generadas quedaran por debajo de CS50x y The Odin Project en D7.
  Con r2 fallaba por 3 rutas; con r3 las 14 quedan arriba. O r3 tiene mejor práctica que todas las rutas públicas de
  referencia, o el juez premia la forma en que r3 escribe la práctica. Lo medido no permite distinguirlo:
  - De dónde sale el 4.00: v = 100 % en 15 de las 28 salidas; p = 1 en las 28; ningún ajuste (−1) en ninguna.
  - Las 244 prácticas de r3 traen las etiquetas Haz / Comprueba / Sirve para (`README.md`), que corresponden una a
    una con las columnas `produce`, `comprueba` y `valor` del juez. Como la práctica la escribe la ruta, la regla
    `sin dato` no aplica y el juez califica lo que la ruta dice: varios jueces anotaron que no pudieron verificar la
    clave, la página o el indicador que la práctica cita (PDF ilegibles, videos sin contenido; lista abajo).
  - Los únicos pasos fuera de v son `produce = sigue` o `consume` (T03 4 y 7 pasos, T07 3 y 6, T08 1 y 3, T10 2 y 0,
    T12 1 y 2) y un paso `relleno` en T01, T08, T11 y T12.
  - Esta lectura (el techo puede ser efecto de las etiquetas) es interpretación de quien corrió la calificación, no
    algo que los jueces hayan escrito.

## Ruido entre los dos jueces

| | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|---|---|---|
| Brecha media | 0.14 | 0.57 | 0.14 | 0.14 | 0.29 | 0.07 | **0.16** | 0.49 | 3.8 |
| Brecha máxima | 1.00 | 2.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.75 | 1.62 | 8.3 |
| Benchmark v2.2 (media) | — | 0.23 | 0.23 | 0.00 | — | — | 0.51 | 0.37 | 4.6 |

- **D7: 0.16, dentro del límite de 0.5** (máxima 0.75 en T10: un juez dejó dos pasos como `sigue` y `consume`, el otro
  ninguno). El dato vale menos de lo que parece: 8 de las 14 brechas son 0.00 porque los dos jueces están en el tope.
- **D2 es la dimensión más ruidosa (0.57)**: 8 de 14 rutas difieren en un punto y T09 en dos (un juez contó 2
  violaciones de orden, el otro 0).
- **D8: 0.49.** Los jueces casi nunca marcan `atorado` el mismo paso: T01 paso 15 / ninguno; T02 ninguno / 2, 3 y 12;
  T03 14 y 16 / ninguno; T08 10 / ninguno; T11 4 y 25 / 8; T13 ninguno / 5 y 10. Solo en T14 coinciden (paso 8, Burp
  Suite sin enseñar). Brechas mayores: T02 1.62, T03 1.36, T13 1.10.
- Puntaje: brecha media 3.8, máxima 8.3 (T09), después T07 7.0 y T10 6.2.

## Qué bajó contra r2 y la razón que dan los jueces

Puntaje: T08 −6.4, T06 −2.2, T05 −1.0. Por dimensión (r3 − r2; razones tomadas de las salidas en `judge-v2.2/`):

| Dimensión | Rutas que bajan | Razón escrita por los jueces |
|---|---|---|
| D3 repetición (−0.46) | T08 −1.5 · T01, T03, T05, T06 −1 · T10 −0.5 | T08: bolero repetido entre pasos 6 y 7, valores de nota en el 3, y el curso del paso 13 repite los pasos 1–3, 8 y 9. T01: OpenStax 1.4 repite lo de uno a uno del video del paso 4. T03: segundo whitepaper de AWS repite azul/verde (paso 16); Prometheus «Getting started» repite el video del paso 24. T05: videos largos de entrevistas simuladas que repiten otros pasos (pasos 9 y 11). T06: video del pago mínimo y cuaderno de Crédito (paso 3); guía de jóvenes contra cuaderno de Fraudes (paso 9); r = 0.20–0.30. |
| D4 autoridad (−0.19) | T10 −2.5 · T04, T05 −1 | T10: 4 sesiones de INAH TV con 554–867 vistas; ninguno de los dos jueces pudo comprobar que el canal sea el oficial del INAH (p = 40 % y 60 %). T04: el único recurso del paso 7 tiene 485 vistas (p = 14 %). T05: freeCodeCamp no cargó y quedan 3 de 24 sin señal (p = 12.5 %). |
| D2 orden (−0.15) | T02 −1.5 · T05, T06 −1 · T11 −0.5 | T02: la práctica del paso 2 usa CREATE TABLE, INSERT y WHERE antes de enseñarlos; el 3 pide ALTER, LIKE y BETWEEN; el 12 HAVING y LEFT JOIN. T05: el paso 6 usa el condicional que se enseña en el 10. T06: el paso 5 usa (1+p)^n (interés compuesto, paso 6) y el 6 clasifica CETES (paso 7). T11: LogisticRegression en el paso 4 antes del 5; `nn.TransformerEncoderLayer` sin recurso (paso 25). |
| D8 recorrido (−0.07) | T02 −0.87 · T11 −0.73 · T08 −0.55 · T13 −0.43 · T04 −0.26 | Pasos `atorado` por lo mismo que D2 (T02, T11); T08 paso 10 parte B (elegir acordes para una melodía propia, sin método); T13 pasos 5 y 10 (clasificar fuentes que el recurso no nombra; tabla en wikitexto sin tutorial). Muchos pasos `con ayuda`. |
| D1 cobertura | T06, T09 −1 | T06: faltan Buró de Crédito, estrategia de pago de deudas, fondos y acciones, ISR de rendimientos, seguros. T09: patrones de interfaz móvil e íconos, personas o mapa de recorrido, responsive. |
| D5 ajuste | T01 −1 · T06, T07 −0.5 | Ritmo: T01 60 y 61.6 h de los jueces contra 48 pedidas (la ruta declara 43.5); T07 30 h contra 24; T06 un curso de unas 8 h presupuestado en 1 h y exponentes sin enseñar. |
| D6 continuidad | T06, T08 −1 · T02 −0.5 | T06: solo 2 de 7 pasos después del primer tercio usan 2 o más pasos previos (i = 29 %). T08: 3 `por_que` que solo repiten el título (g = 11.5 %). |

En las 13 rutas compartidas, los jueces estimaron más horas que las declaradas en la mayoría (T03 145 y 122 h contra
96.4; T11 94 y 97 h contra 76.8; T13 66 y 64 h contra 50.8).

## Las tres preguntas

**(a) ¿Los proyectos cuyo destinatario es «una persona que conoces» (T01, T06, T08, T12, T14) sacan distinto D7 que
los que tienen sitio público? No.**
- D7 promedio: destinatario personal 3.81 (T01 3.91, T06 4.00, T08 3.54, T12 3.59, T14 4.00); sitio público 3.81
  (9 rutas, de 3.39 a 4.00).
- Los 10 jueces de las cinco rutas personales escribieron `proyecto=real` y p = 1. La razón se repite casi igual:
  el destinatario «existe y está al alcance del alumno» y «no hay sitio ni convocatoria que verificar» (T06, T08,
  T12, T14 en `Proyecto:`).
- Las diferencias de D7 dentro de cada grupo vienen de v (pasos `sigue` o `relleno`), no del destinatario.
- Una sola reserva escrita: en T01 un juez anota que «el destinatario no influye en el modelo, solo recibe la caja».
- Con el techo de D7 esta comparación tiene poca fuerza: p vale 1 punto de 4 y los dos grupos lo reciben completo.
  Para esos mismos temas r2 tenía 2.02 (personales, 4 temas) contra 2.85 (resto).

**(b) ¿Las rutas más largas (T01 34 pasos, T11 30, T03 28) perdieron en D6 o D8? En D6 no; en D8, T11 sí, T03 apenas
y T01 no.**

| Tema | Pasos r3 (r2) | D6 r3 (r2) | D8 r3 (r2) | Pasos `atorado` (juez 1 · juez 2) | Horas de los jueces contra declaradas |
|---|---|---|---|---|---|
| T01 | 34 (16) | 4.00 (4) | 3.43 (3.25) | 15 · ninguno | 60 y 61.6 contra 43.5 (pedidas 48) |
| T11 | 30 (16) | 4.00 (4) | 2.52 (3.25) | 4 y 25 · 8 | 93.6 y 96.8 contra 76.8 |
| T03 | 28 (16) | 4.00 (4) | 2.39 (2.50) | 14 y 16 · ninguno | 145 y 121.8 contra 96.4 |

- D6: las tres sacan 4 con los dos jueces (g = 0 %; i de 84 % a 100 %). No hay pérdida.
- D8: promedio de las tres 2.78 contra 3.06 de las otras 11. La correlación entre número de pasos y D8 en las 14
  rutas es −0.17 (débil). Los `atorado` de T11 y T03 son de pasos concretos sin recurso (red de Azure en Terraform,
  CD por SSH contra un NSG cerrado, API de PyTorch, una comprobación que no se puede cumplir), no de la longitud.
- Donde la longitud sí se ve es en las horas: T01 pierde un punto de D5 contra r2 por ritmo, y en T03 y T11 los
  jueces estiman de 22 % a 50 % más horas que las declaradas. Los puntos de abandono que nombran son pasos cargados
  (T01 pasos 3 y 26; T03 paso 16; T11 pasos 4 y 8).

**(c) Qué dicen los jueces de las cuatro rutas sobre la marca del 15 % de fuentes con poca señal y del 24.7 % de
contenido de T12.**

| Tema | Auto-chequeo del generador | D4 (juez 1 · juez 2) | Qué dicen |
|---|---|---|---|
| T02 | 53 % | 3 · 3 | Los dos reclasifican 11 recursos como universitarios (Sevilla 7, Veracruzana 2, U. de Chile 1, Editorial Unimagdalena 1). Quedan 7 de 34 (21 %): los 6 de AprendeSQL («autor conocido no es un hecho escrito») y un video de 724 vistas. |
| T05 | 29 % | 3 · 3 | Los dos reclasifican Cambridge. Difieren en el resto: uno acepta el Tech Interview Handbook (cargos de los autores verificados en la página) y deja GitHub Docs y EF; el otro al revés. Los dos terminan en 3 de 24 (12.5 %); freeCodeCamp no cargó. |
| T10 | 60 % | 2 · 1 | Ninguno acepta INAH TV como canal oficial: «el oEmbed solo confirma el nombre del canal». Uno reclasifica Wikimedia Chile (capítulo de la Fundación Wikimedia), el otro no. p = 40 % y 60 %. Es la mayor caída de D4 contra r2 (4 → 1.5). Los dos dicen que con una página del INAH que declare el canal D4 subiría a 3 o 4. |
| T11 | 53 % | 4 · 4 | Los dos reclasifican los recursos de Inria (MOOC oficial de scikit-learn, instituto público) y los de McKinney. Un juez escribe que sin esa reclasificación p sería 47 % y D4 bajaría a 2; la página que abrió no mostraba autores. |

- La marca del 15 % solo costó puntos donde el juez no pudo escribir un hecho de autoridad (T10 claramente; T02 y T05
  un punto). En T11 no costó nada.
- **T12 (24.7 % de contenido):** los jueces no reciben ese porcentaje y ninguno lo menciona. Lo que escriben del
  reparto de horas: núcleo de 12.5 y 12.2 h contra 12 pedidas; D5 = 3 en los dos por ritmo (semana 4 con el paso 11
  opcional llega a 5.5–5.8 h contra 3). El paso 11 es el único `relleno`. T12 es la segunda mejor ruta de la ronda
  (86.1) y la que más sube contra r2 (+12.6). No hay castigo visible por estar 0.3 puntos bajo el piso de 25 %.

## Costo de calificar

Medido de las transcripciones de los subagentes con `tools/gen_stats.py` (precios de lista de `claude-sonnet-5-5`
que usa ese script: entrada 2, salida 10, lectura de caché 0.10, escritura de caché 2.50 USD por millón).

| Tema | USD (2 jueces) | Segundos activos (juez 1 · juez 2) |
|---|---|---|
| T01 | 2.42 | 695 · 403 |
| T02 | 1.43 | 271 · 237 |
| T03 | 1.77 | 337 · 333 |
| T04 | 0.78 | 118 · 186 |
| T05 | 1.17 | 215 · 274 |
| T06 | 1.14 | 235 · 220 |
| T07 | 2.75 | 418 · 478 |
| T08 | 1.04 | 202 · 220 |
| T09 | 1.13 | 222 · 220 |
| T10 | 1.21 | 218 · 338 |
| T11 | 2.26 | 461 · 570 |
| T12 | 1.06 | 225 · 227 |
| T13 | 1.50 | 222 · 436 |
| T14 | 1.11 | 242 · 199 |
| **Total** | **20.77** | promedio 1.48 USD por ruta (0.74 por juez) |

No incluye la sesión orquestadora.

## Páginas que no cargaron y desvíos de procedimiento

Ningún paso quedó `sin dato`: en las 14 rutas la práctica la escribe la ruta y dice cómo se comprueba, así que la
regla no aplica. Pero los jueces no pudieron leer varias fuentes y calificaron lo que la ruta dice de ellas:

- **PDF que la herramienta web devolvió en binario** (algunos jueces los leyeron después con `pdftotext` o `pypdf`
  sobre la copia guardada; otros no): T01 guía UNAM `32_CD.pdf` (un juez la leyó, el otro no); T02 `guiaAlgebra.pdf`
  (U. de Chile), dos PDF de la U. Veracruzana, `EjercicioParquesNaturales.pdf` y `BD_problemas_6.pdf` (Sevilla), y el
  libro de Unimagdalena (más de 10 MB); T06 Guía familiar, Cuaderno Crédito 2023, Cuaderno Fraudes y Guía para
  jóvenes (un juez no leyó ninguno; el otro leyó dos); T07 `quimica_4.pdf`, guía `QUIMICA_IV_PLAN_2016` y la norma
  NMX-E-232 (un juez no las leyó, el otro sí); T12 `GUI_A_ALIM_MEXICO.pdf` (ninguno de los dos).
- **YouTube:** toda página de video abierta devolvió solo el título (T01, T04, T07, T08, T09, T10, T12). Los jueces
  usaron el oEmbed de la evidencia.
- **Otros:** Khan Academy (3 páginas de T02: «A required part of this site couldn't load»); AprendeSQL (ejercicios
  sin cargar); freeCodeCamp B1 (vacía, los dos jueces de T05); una lección de Coursera que devolvió la página del
  curso (T05); peachpit.com HTTP 503 (los dos jueces de T09); datos.gob.mx HTTP 403 (los dos de T03); registro de
  Terraform `azurerm_linux_virtual_machine` solo título (T03); cetesdirecto, INEGI y CONSAR sin campos de la
  calculadora (T06); kaggle.com/learn y kaggle.com/docs solo título, y una ficha de descarga del INEGI que dice «El
  archivo que estás buscando no existe» (T11); netacad.com solo título y HTB Academy con cuenta (los dos de T14);
  páginas largas cortadas en 100,000 caracteres (T03, T10, T13); una URL de OpenStax armada por el juez dio 404 (T13).
- **Desvíos que los jueces declararon:** dos abrieron 9 recursos en lugar de 8 (T01 juez 1; T11 juez 2, que dejó el
  noveno fuera del puntaje: contarlo bajaría su D2 de 3 a 2); siete escribieron la lista de bloques de D1 después de
  leer la ruta o junto con ella, y no antes (T01, T04, los dos de T06, T10, los dos de T11); uno leyó `judge.md` completo y no solo las dos secciones (T07
  juez 2: ese archivo no trae puntajes de r2 ni expectativas); uno contó una violación de D2 y dejó el paso en
  `con ayuda` en vez de `atorado` (T05 juez 2). Los puntajes se dejaron como cada juez los escribió.

## Qué no dice esta calificación
- No dice si un alumno real aprende más con r3. El juez es un modelo que hace de alumno, sin validar.
- No dice que la práctica de r3 sea mejor que la de CS50x o Full Stack Open: D7 al tope en la mitad de las rutas, con
  comprobaciones que el juez no pudo verificar en la fuente, es una señal de que la medida se saturó.
- T15–T20 no se abrieron ni se usaron. No se empezó una ronda 4 ni se cambió el playbook.
