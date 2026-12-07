# Prueba final (T15–T20) · calificada con el juez v2.4 (2026-12-06)

**Promedio de las seis rutas: 83.1** (rango 77.2–85.8). Por ruta: T15 85.8 · T16 82.1 · T17 85.4 · T18 85.0 ·
T19 83.1 · T20 77.2. D7 3.48 (verificado 3.20). Rondas anteriores con el mismo juez: r4 78.2 · r3 75.1 · r2 69.9.

- **Contra r4: la prueba final no queda por debajo.** Queda 4.9 puntos arriba. Con la regla fijada antes de generar
  (`README.md`) esa diferencia **sí supera** el piso de ruido (4.5) y la variación entre temas (3.9), por 0.4 puntos:
  la regla dice «se distingue de r4», hacia arriba y por poco. Lo que esto sostiene es que **el playbook v4 no rinde
  peor en temas que nunca vio**. No sostiene que rinda mejor: son temas distintos, y no hay forma de separar «estos
  seis temas son más fáciles de rutear» de «el método generaliza de más». Por dimensión, lo único que la regla
  distingue contra r4 es D4 (4.00 contra 3.57); D7 (+0.15) y las demás no se distinguen.
- **Contra r3 y r2: se distingue** (+8.0 y +13.2 puntos; D7 +0.38 y +1.80).
- **D7 sin el crédito de las páginas de `chequeo`:** 3.14 (total 81.8). El mismo número en r4: 2.92 (76.7). T16 es la
  ruta que más depende de ese crédito: de 4.00 a 2.71.
- **Horas:** los jueces estiman 14 % más que lo declarado (r4: 13 %); ninguna ruta queda dentro de ±10 %.

Antes de usar los números:
1. **Un solo montaje de juez** (v2.4, `claude-sonnet-5-5`), **no validado formalmente** y que no cumple sus propios
   criterios (`../../benchmark/resultados-v2.4.md`). Un juez por ruta en 5 de 6.
2. **Seis temas.** Una diferencia entre dos rutas de menos de unos 9 puntos está dentro de lo que dos jueces discrepan.
3. **Nadie recorrió una ruta:** no mide si alguien aprende.
4. r2, r3 y r4 vienen de otras corridas (otros jueces, otra captura) y de otros temas.
5. T16 se corrió con un temario elegido por esta sesión, no con fotos reales (ver «Desvíos»).

## Cómo se corrió
- Plan general en `README.md` (commit `0a0a026`, antes de generar) y plan de calificación al final de este archivo
  (commit `2a2fe1c`, antes del primer juez). Nada se ajustó después de ver puntajes.
- `../../judge-v2.md` v2.4 (`a11f167`), `RUBRIC.md`, calificador y rutas sin tocar. `tools/check_evidence.py capture`
  (versión `204cf05`) abrió cada página una vez con Chromium sin interfaz: 151 páginas, 150 leídas (`github.com/signup`
  no se leyó: 10 caracteres). `tools/judge_pack.py` armó los 7 paquetes.
- 7 instancias nuevas de `claude-sonnet-5-5`, a ciegas, cada una con solo su paquete. Las 7 entregaron una salida que
  el calificador lee; sin relanzamientos. Salidas, evidencia, índice de comprobaciones, prompt y códigos:
  `judge-v2.4/`. El texto de las páginas no está en el repo.
- `python -X utf8 -I evals/tools/score_table.py evals/runs/heldout/judge-v2.4/codes.json evals/runs/heldout/judge-v2.4 heldout --v24`

## Puntajes por ruta

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | Jueces | D7 verificado | D7 sin páginas de `chequeo` | Puntaje con ese D7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T15 Contabilidad | 3.00 | 3.00 | 4.00 | 4.00 | 3.00 | 4.00 | 3.75 | 2.80 | 85.8 | 1 | 3.50 | 3.75 | 85.8 |
| T16 Electromagnetismo | 3.00 | 2.00 | 3.00 | 4.00 | 2.00 | 4.00 | 4.00 | 3.57 | 82.1 | 2 | 4.00 | 2.71 | 77.3 |
| T17 Piano | 3.00 | 4.00 | 3.00 | 4.00 | 3.00 | 4.00 | 2.98 | 3.45 | 85.4 | 1 | 2.30 | 2.71 | 84.4 |
| T18 Kubernetes | 3.00 | 3.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.50 | 3.50 | 85.0 | 1 | 3.50 | 3.38 | 84.5 |
| T19 Redacción y tesis | 3.00 | 3.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.25 | 3.25 | 83.1 | 1 | 2.50 | 3.06 | 82.4 |
| T20 Hiragana y katakana | 3.00 | 2.00 | 2.00 | 4.00 | 3.00 | 4.00 | 3.42 | 2.83 | 77.2 | 1 | 3.42 | 3.25 | 76.6 |
| **Promedio (6)** | 3.00 | 2.83 | 3.00 | 4.00 | 2.83 | 4.00 | **3.48** | 3.23 | **83.1** | | 3.20 | 3.14 | 81.8 |

«D7 sin páginas de `chequeo`» es la misma cota por script de r4: cada `abierta` de un paso cuya `chequeo.url` no es
un recurso de la ruta se cuenta como `declarada`. En T16 cambia las 18 celdas de cada juez.

## Comparación con las rondas (grupos no pareados, regla de `README.md`)
d = promedio de la prueba final − promedio de la ronda. Piso de ruido = 2.5 × g / √6. Variación entre temas =
2 × √(s_h² / 6 + s_r² / n_r). «Se distingue» solo si |d| supera las dos.

| | Prueba final | r4 (14) | d | Piso | Variación | | r3 (14) | d | Variación | | r2 (13) | d | Variación | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Puntaje** | 83.1 | 78.2 | **+4.9** | 4.5 | 3.9 | se distingue | 75.1 | +8.0 | 4.2 | se distingue | 69.9 | +13.2 | 4.3 | se distingue |
| D1 | 3.00 | 2.68 | +0.32 | 0.34 | 0.25 | no | 2.75 | +0.25 | 0.23 | no | 2.54 | +0.46 | 0.29 | se distingue |
| D2 | 2.83 | 2.68 | +0.15 | 0.22 | 0.71 | no | 2.21 | +0.62 | 0.69 | no | 2.31 | +0.53 | 0.71 | no |
| D3 | 3.00 | 2.82 | +0.18 | 0.57 | 0.59 | no | 2.71 | +0.29 | 0.56 | no | 3.23 | −0.23 | 0.57 | no |
| D4 | 4.00 | 3.57 | +0.43 | 0.11 | 0.35 | se distingue | 3.68 | +0.32 | 0.25 | se distingue | 3.69 | +0.31 | 0.27 | se distingue |
| D5 | 2.83 | 3.18 | −0.35 | 0.45 | 0.43 | no | 2.89 | −0.06 | 0.42 | no | 2.92 | −0.09 | 0.37 | no |
| D6 | 4.00 | 3.71 | +0.29 | 0.34 | 0.33 | no | 3.68 | +0.32 | 0.36 | no | 3.15 | +0.85 | 0.50 | se distingue |
| D7 | 3.48 | 3.33 | +0.15 | 0.29 | 0.42 | no | 3.11 | +0.38 | 0.35 | se distingue | 1.69 | +1.80 | 0.46 | se distingue |
| D8 | 3.23 | 3.02 | +0.21 | 0.23 | 0.49 | no | 2.82 | +0.41 | 0.41 | se distingue | 2.98 | +0.25 | 0.47 | no |
| D7 verificado | 3.20 | 3.11 | +0.10 | — | 0.64 | — | 2.36 | +0.85 | 0.66 | — | 0.91 | +2.30 | 0.66 | — |

- **Contra r4, dicho sin adornos:** con n = 6 la regla marca la diferencia de puntaje como distinguible, pero el
  margen sobre el piso es de 0.4 puntos y la dirección es a favor de la prueba final. La pregunta de esta prueba era si
  el método se cae fuera de los temas con los que se afinó: **no se cae**. Si de verdad es mejor aquí que en r4 no se
  puede decir: los temas son otros, hay un juez por ruta, y r4 se calificó en otra corrida.
- La diferencia de puntaje no viene de D7 (+0.15, 0.6 puntos de los 4.9): viene de sumar D4 (+1.6 puntos), D1 (+1.2),
  D6 (+0.7), D8 (+0.8), D2 y D3 (+0.4 cada una), con D5 en contra (−0.9). De esas, solo D4 pasa la regla.
- D5 baja contra r4 (2.83 contra 3.18, sin pasar la regla): cinco rutas tienen 3 y T16 tiene 2 (nivel y ritmo).
- D4 = 4 y D6 = 4 en las seis rutas, y D1 = 3 en las seis: el juez no separa a estas rutas en esas tres dimensiones.
- Con el segundo número (sin crédito de las páginas de `chequeo`): 81.8 contra 76.7 de r4, +5.1.

## Ruido
| Par | ΔD1 | ΔD2 | ΔD3 | ΔD4 | ΔD5 | ΔD6 | ΔD7 | ΔD8 | ΔPuntaje |
|---|---|---|---|---|---|---|---|---|---|
| T16 (dos jueces, mismo paquete) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.10 | 0.4 |

Un solo par, y es la ruta con la tabla más uniforme (18 `respuestas` de OpenStax): los dos jueces listaron los mismos
18 pasos como `abierta`. No cambia la g de 4.4 puntos de los nueve pares anteriores, que es la que usa la regla; un
par de 0.4 no prueba que el ruido aquí sea menor.

## D7 y lo que el juez pudo ver
- Celdas `comprueba` de las 7 salidas (87 pasos): `sí` 27 · `abierta` 51 · `débil` 6 · `declarada` 3 · `sin abrir` 0 ·
  `no` 0. De 54 comprobaciones externas, el paquete mostró 51 (**94 %**; r4: 86 %).
- Las 3 `declarada` son de T17: las dos páginas de musictheory.net cargaron solo el contador y el enlace de
  configuración, sin las opciones que la práctica pide elegir. Las 6 `débil`: 4 en T19 y 2 en T17.
- Proyecto: `público` en 5 rutas y `persona` en T15 (privado, con razón escrita). En T20 el juez tomó como proyecto
  solo la hoja final del paso 9 (las fotos de los pasos anteriores son ejercicios sueltos), así que empieza en el
  último tercio. En T17 el script restó 0.33 por último tercio guiado.
- `produce` distinto de `sí`: 3 pasos (los pasos 1 y 2 de T18 y el paso 2 de T20, `sigue`). `atorado`: 1 (T20, paso 6: pide
  la consonante doble っ y ningún recurso citado la enseña antes). Ninguna práctica `relleno`.
- En T16 el juez J622 hizo una apertura en vivo (precios de GitHub) y J191 dos en T18 (etiqueta de la imagen y API
  de podinfo). Los demás, ninguna.

### Contra las cinco referencias (solo D7; valores de `../../benchmark/resultados-v2.4.md`)
| Referencia | D7 | D7 verificado | Rutas de la prueba final arriba en D7 | Arriba en D7 y en verificado | Arriba con el segundo número |
|---|---|---|---|---|---|
| Full Stack Open | 3.85 | 3.80 | 1 (T16) | 1 | 0 |
| The Odin Project | 3.12 | 2.65 | 5 | 4 | 3 |
| CS50x | 2.83 | 2.60 | 6 | 4 | 4 |
| Khan Estadística | 2.81 | 2.81 | 6 | 4 | 4 |
| Khan Educación financiera | 2.06 | 1.96 | 6 | 6 | 6 |

Orden: T16 4.00 · T15 3.75 · T18 3.50 · T20 3.42 · T19 3.25 · T17 2.98. El promedio (3.48) queda arriba de Odin y
debajo de Full Stack Open, como r4 (3.33). T19 y T17 quedan arriba de CS50x en D7 con un verificado por debajo
(2.50 y 2.30): es crédito que el juez no vio. Las referencias recibieron otra evidencia (la URL de cada comprobación
buscada a mano): la comparación es de orden, no de décimas.

## Horas declaradas contra horas estimadas por el juez
| Tema | Pedidas | Declaradas | Juez | Juez / declaradas | Juez / pedidas |
|---|---|---|---|---|---|
| T15 | 18 | 16.49 | 18.4 | 1.12 | 1.02 |
| T16 | 60 | 56.03 | 68.6 (dos jueces: 67.7 y 69) | 1.22 | 1.14 |
| T17 | 32 | 28.97 | 32.1 | 1.11 | 1.00 |
| T18 | 36 | 34.4 | 39.4 | 1.15 | 1.09 |
| T19 | 24 | 22.01 | 24.4 | 1.11 | 1.02 |
| T20 | 12 | 11.83 | 13.6 | 1.15 | 1.13 |

Media 1.14 (r4: 1.13; r3: 1.24), de 1.11 a 1.22. Las seis rutas quedan por debajo de la estimación del juez y
ninguna dentro de ±10 %. Como declaran 91–99 % de lo pedido, el juez estima que T16, T18 y T20 se pasan de lo
pedido (9 a 14 %) y que T15, T17 y T19 caben justo.

## Puntos débiles (según los jueces)
- **T16 (D2 2, D5 2):** los pasos 18 y 19 usan derivadas parciales, integrales de superficie y de línea, divergencia
  y rotacional, que nadie enseña y que están por encima de «cálculo integral»; un juez cuenta además el problema 57
  del paso 14 (sección 13.6 saltada). 68 h contra 60. Falta medio subtema del temario (1.6, susceptibilidad
  eléctrica). El problema 67 del paso 14 no está en la página que la ruta cita.
- **T20 (77.2, la más baja; D2 2, D3 2):** el paso 6 pide っ sin enseñarla (`atorado`); el paso 4 usa vocales largas
  que se enseñan en el 6; un video de 27 min repite sílabas ya vistas; tiempos de escritura irreales (46 kana en
  25 min); el repositorio no es un proyecto que crezca.
- **T17 (D7 2.98):** tres comprobaciones con autocalificador que el paquete no pudo mostrar; silencios, compás y
  teclas negras no se enseñan antes del paso 10; no dice cómo conseguir un teclado con presupuesto 0.
- **T19:** cuatro comprobaciones `débil` (pasos 3, 5, 6 y 8: no detectan un error de fondo); el paso 5 pide
  antecedentes antes de que el 6 los enseñe; ningún recurso enseña a publicar en Zenodo.
- **T18:** git (instalar, autenticar, ramas) se usa sin enseñarse; el paso 11 busca nombres que el overlay cambia;
  faltan Jobs, CronJobs y namespaces; los pasos 1 y 2 son seguir el tutorial. El clúster nunca se ejecutó al generar.
- **T15:** el paso 2 son unas 7 h seguidas para quien parte de cero; faltan IVA y comprobantes fiscales; el paso 3
  pide una gráfica que ningún texto enseña a construir; la tabla fiscal es de 2023.
- En las seis: ningún juez vio el contenido de un video (las páginas de YouTube traen título y descripción).

## Costo (medido de las transcripciones)
| | USD | Por ruta |
|---|---|---|
| Generación: 6 generadores (Sonnet 39.99 + asesor Opus 12.33) | 52.32 | 8.72 |
| Calificación: 7 jueces (Sonnet 7.70 + asesor Opus 1.65 en dos de ellos) | 9.35 | 1.56 |
| **Total** | **61.67** | **10.28** |

Por juez: 1.10 USD solo Sonnet (r4: 1.20, cifra que no incluye asesor) y 1.34 con el asesor; entre 285 y 540
segundos activos. r4: 7.87 por ruta de generación. No incluye al orquestador (esta sesión), que no se midió.

## Desvíos del plan
1. **T16 con temario elegido por esta sesión** (`syllabi.md`): la entrada «fotos de una clase» no existe en el repo.
   Lo decidió la sesión que coordina el método, no el dueño directamente; el temario se fijó y se subió antes de
   generar T16 y el mismo texto fue al generador y al juez. La entrada por fotos reales **no se probó**.
2. **T18 después de las otras cinco.** Su generador quedó detenido unas 2.7 h en un aviso de permiso; no se rodeó ni
   se relanzó, y terminó cuando el dueño contestó. Mientras tanto se capturaron y calificaron las otras cinco rutas,
   así que el orden real de lanzamiento fue J622, J689, J902, J591, J729, J957 y al final J191 (el plan ponía J191
   en tercer lugar y el segundo juez al final). La captura de T18 se hizo aparte, con la misma herramienta y almacén.
3. **Jueces de a dos y no de a tres** al principio, porque el generador detenido ocupaba un lugar.
4. **Un reintento de captura**, previsto en el plan: 8 páginas volvieron con 0 caracteres (7 de OpenStax y una de
   YouTube); releídas una vez, una por una, las 8 se leyeron.
5. **Los jueces usaron la terminal** pese a «no ejecutes scripts»: 5 de 7, 82 órdenes, todas de lectura o búsqueda
   en su paquete salvo tres: J902 (T20) y J591 (T17) corrigieron **su propia salida** con un script de Python después
   de una llamada al asesor. Ninguno tocó otro archivo. J957 editó su salida dos veces con la herramienta de edición.
6. Sin regeneraciones y sin relanzar jueces. El playbook, el juez, `RUBRIC.md`, las referencias, las herramientas y
   las rondas anteriores no se tocaron.

## Qué no dice esto
- No dice que alguien aprenda con estas rutas: nadie recorrió una.
- No dice que el playbook v4 sea mejor en temas nuevos que en los de desarrollo: dice que no es peor, con seis temas
  y un juez no validado.
- No valida las cifras de las prácticas `autocontenida`, lo que dicen los videos, ni que T18 funcione en un clúster.
- No prueba la entrada por fotos (T16).
- D4, D6 y D1 no separan a las seis rutas: buena parte del puntaje alto es un juez que da el máximo en dos dimensiones.

## Plan de calificación (fijado antes de calificar; texto del commit `2a2fe1c`, sin cambios)
El plan general está en `README.md` (commit `0a0a026`, antes de generar). Aquí queda lo que salió del sorteo:

- Semilla `2026120501`, escrita antes de sortear. `random.Random(2026120501).sample([...], 1)` → **segundo juez en T16**.
- Códigos nuevos (ninguno usado antes) y orden de lanzamiento barajado con la misma semilla, el segundo juez al final:
  J622 T16 · J689 T19 · J191 T18 · J902 T20 · J591 T17 · J729 T15 · J957 T16.
- 7 instancias de `claude-sonnet-5-5`, tres a la vez, cada una con solo su paquete de `tools/judge_pack.py` (ruta a
  ciegas, evidencia, índice y texto de las páginas de comprobación, la fila del tema; en T16, además, el temario fijado
  de `syllabi.md`). El prompt es el de `judge_pack.py`, sin cambios.
- Evidencia: una captura con `tools/check_evidence.py capture` (versión `204cf05`) en un almacén nuevo, un proceso a la
  vez. Una página bloqueada, con error o sin texto queda `no leída` y no se rodea. Como en la corrida de r4, toda
  página que vuelva con `sin texto (0 caracteres)` o sin terminar se relee **una vez**, por regla mecánica.
- Juez `../../judge-v2.md` v2.4 (`a11f167`), `RUBRIC.md`, `walk_score.py` y `score_table.py --v24` sin tocar.
- Regla de comparación con r4, r3 y r2: la de `README.md` (piso de ruido 4.5 puntos con n = 6 y variación entre temas
  para grupos no pareados; hay que superar las dos).
