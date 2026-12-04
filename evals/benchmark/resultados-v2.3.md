# Resultados del benchmark · juez v2.3 (2026-12-03)

Este archivo tiene dos partes. La **parte 1** (criterios de éxito y muestra) se escribió y se subió **antes de correr
ningún juez v2.3**; no se edita después. La **parte 2** (resultados) se agrega al terminar. Los resultados de v2.2
siguen en `resultados-v2.2.md` y los de v2.0 y v2.1 en `resultados.md`.

## Parte 1 · Qué cuenta como éxito y qué se va a correr (fijado antes de calificar)

### Qué es v2.3
`../judge-v2.md` §«v2.3» y su historial. En corto: `comprueba` distingue la comprobación que el juez vio (`sí`,
`abierta`) de la que la ruta solo declara (`declarada`, `sin abrir`) y de la que no detecta errores (`débil`); `valor`
no da crédito por etiquetas; el proyecto es graduado (p = d × f × m: destino, factible, inicio); el ajuste por último
tercio `guiado` es proporcional; los PDF se leen con `tools/pdf_text.py`. D1–D6 y D8 no cambian.

### Qué se vio antes de fijar la fórmula (y qué se cambió por eso)
La fórmula v2.3 se probó sobre las tablas **v2.2 ya publicadas** (celdas viejas: `sí` y `real` valen crédito
completo), sin correr ningún juez. Eso no es una calificación v2.3: es la misma tabla con otra aritmética.
- Con la primera versión de f (factible = promedio de `puedo`, con `con ayuda` = 0.5), CS50x bajaba de 3.17 a 2.80:
  su proyecto final es un solo paso y los dos jueces v2.2 lo dejaron `con ayuda`, así que p se partía a la mitad.
  `con ayuda` quiere decir «falta algo menor que una búsqueda rápida resuelve»: eso es factible. **f se cambió a
  «fracción de los pasos del proyecto que no están `atorado`»** antes de correr nada. Con ese cambio la fórmula v2.3
  sobre las tablas v2.2 deja CS50x en 3.17, The Odin Project en 3.16 y Full Stack Open en 3.55 (igual que v2.2).
- En Khan Estadística los dos jueces v2.2 difieren en `apoyo` (uno marca `guiado` todo el último tercio, el otro
  menos de la mitad): el ajuste proporcional no cierra esa brecha (1.00). Por eso v2.3 define los tres valores de
  `apoyo`. No se sabe si basta; se mide abajo.
- r3 con la fórmula v2.3 sobre sus tablas v2.2: D7 promedio 3.73 (antes 3.81), con T04, T05 y T09 todavía en 4.00.
  Es decir: la aritmética sola no quita el techo; lo que se pone a prueba es si los jueces, con las definiciones
  nuevas, dejan de dar `sí` a lo que no vieron.
Nada más se ajustó, y nada se ajustará después de ver puntajes v2.3.

### Presupuesto y muestra
La sesión tiene unos 30 subagentes (3 a la vez). Calificar todo con dos jueces serían 80 (13 del benchmark, 14 de r3
y 13 de r2, por dos). Se corren **30 instancias nuevas de `claude-sonnet-5-5`**, elegidas así antes de ver ningún
puntaje v2.3:

| Conjunto | Qué se corre | Instancias | Cómo se eligió |
|---|---|---|---|
| Benchmark | CS50x, The Odin Project, Full Stack Open, Khan Estadística, Khan Educación financiera, con **2 jueces** cada una | 10 | Son las 5 rutas que nombran las expectativas sobre D7 (2, 6 y 9) y la 5. Las otras 8 no se recalifican |
| r3 | Las 14 rutas con **1 juez**; un **segundo juez** en T01, T03 y T14 | 17 | Las 14 para ver la distribución completa. Las 3 con segundo juez salieron de `random.Random(20261203).sample(T01…T14, 3)` |
| r2 | T09, T05 y T11 con **1 juez** | 3 | Son las 3 rutas de r2 que con v2.2 quedaron arriba de CS50x y The Odin Project (las 3 de D7 más alto); con ellas se decide la expectativa 9 |

- Ruido (dos jueces de la misma ruta): **8 pares** (5 del benchmark y 3 de r3).
- No queda ninguna instancia de reserva. Si una falla sin dejar salida, se repite una vez y se dice.
- Cada instancia recibe solo su ruta a ciegas (código nuevo), su evidencia, la solicitud y `juez.md` (las reglas
  v2.3 que extrae `tools/judge_brief.py`). No ve puntajes anteriores, ni a otro juez, ni este archivo.
- Lo que la muestra no permite: medir el ruido sobre las 13 rutas del benchmark (el criterio de v2.2), dar un
  promedio de r2 con v2.3 sobre sus 13 rutas, ni remedir las expectativas 1, 3, 4 y 7.

### Cómo se leen las expectativas con v2.3 (`expectativas.md` no cambia)
- El valor de una ruta es el promedio de sus instancias v2.3 (una o dos). «D7 ≥ 3» es ≥ 3.00.
- **Remedidas:** 2 (CS50x, Full Stack Open y The Odin Project con D7 ≥ 3.00) · 5 (The Odin Project y Full Stack Open
  con D6 ≥ 3) · 6 (las dos de Khan con D7 menor que The Odin Project) · 8 (ninguna de las 5 de referencia
  recalificadas promedia más de 2 `atorado`).
- **9, sentido estricto con lo que hay:** T09, T05 y T11 de r2 (v2.3, un juez) quedan por debajo de CS50x **y** de
  The Odin Project (v2.3, dos jueces). Para las otras 10 rutas de r2 se reporta la fórmula v2.3 sobre su tabla v2.1,
  que con las mismas celdas es una cota superior (v2.3 no da más crédito que v2.2 a ninguna celda); si alguna cota
  queda arriba de las dos referencias, la 9 falla.
- **10:** T11 queda entre las 3 primeras de r2 en D7, contando las 3 rutas v2.3 y las cotas de las otras 10.
- **No remedidas (1, 3, 4, 7):** conservan su resultado v2.2 y se marcan así. La 1 se reporta además con las 5 rutas
  v2.3 y la fórmula v2.3 sobre las tablas v2.2 de las otras 8.

### Los cuatro criterios de éxito
v2.3 **cumple** solo si pasan los cuatro. Si falla alguno se dice cuál y qué se probaría después; no se ajusta el
juez para que pase.

| # | Criterio | Pasa si |
|---|---|---|
| C1 | Expectativas | La 9 pasa **y** fallan menos de 3 de las 10 (las no remedidas cuentan con su resultado v2.2) |
| C2 | Ruido de D7 | El promedio de la diferencia absoluta de D7 entre los dos jueces, en los 8 pares, es ≤ 0.50. Se reporta aparte el del benchmark (5) y el de r3 (3), y el máximo |
| C3 | r3 sin techo | En las 14 rutas de r3: a lo más 2 con D7 ≥ 3.90, y la desviación estándar de D7 (poblacional) es ≥ 0.30. Con v2.2.1 eran 9 rutas con D7 ≥ 3.90 y desviación 0.23 |
| C4 | Las referencias no quedan abajo sin razón | Para cada ruta de r3 con D7 mayor que el de CS50x o el de The Odin Project, su **D7 verificado** (solo `sí` y `abierta`; `persona` como `sin destinatario`) también es mayor que el D7 verificado de esa referencia. La razón escrita es, entonces, práctica que el juez vio. Si alguna ruta queda arriba solo por crédito no verificado, C4 falla y se dice cuántas |

## Parte 2 · Resultados

**Veredicto: v2.3 no cumple sus propios criterios.** Pasa C2 (ruido) y C3 (r3 sin techo); falla C1 (expectativas:
3 fallas, entre ellas la 9) y C4. La causa principal está medida abajo: el juez ya no da crédito a lo que no vio, y
lo que menos pudo ver fueron las comprobaciones de los cursos de referencia (autocalificadores detrás de JavaScript o
en páginas que la transcripción no cita). No se ajustó nada después de ver estos números.

Qué se corrió: las 30 instancias planeadas, 0 reintentos, todas `claude-sonnet-5-5`, 3 a la vez. Salidas, evidencia,
prompt y `juez.md` en `judge-v2/v2.3/` (benchmark), `../runs/r3/judge-v2.3/` y `../runs/r2/judge-v2/v2.3/`.
Tabla: `python -X utf8 -I evals/tools/score_table.py evals/benchmark/judge-v2/v2.3/codes.json
evals/benchmark/judge-v2/v2.3 bench --benchmark --v23`.

### Puntajes del benchmark (5 rutas, promedio de dos jueces)

| Ruta | D2 | D3 | D6 | D7 v2.3 | D7 de cada juez | D7 verificado | D7 v2.2 | D8 | Puntaje v2.3 | v2.2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Full Stack Open | 4.00 | 3.00 | 3.00 | 2.48 | 2.55 · 2.40 | 0.90 | 3.55 | 3.40 | 78.4 | 88.5 |
| The Odin Project | 3.50 | 2.50 | 3.50 | 2.45 | 3.10 · 1.80 | 1.24 | 3.16 | 3.00 | 73.7 | 81.9 |
| CS50x | 3.00 | 3.50 | 2.00 | 1.46 | 1.90 · 1.02 | 0.49 | 3.17 | 2.69 | 61.4 | 79.6 |
| Khan Estadística | 3.50 | 4.00 | 3.00 | 1.45 | 1.50 · 1.39 | 0.00 | 2.29 | 3.36 | 73.8 | 78.1 |
| Khan Educación financiera | 2.00 | 2.50 | 1.00 | 1.27 | 1.22 · 1.31 | 0.00 | 2.60 | 3.75 | 54.3 | 59.3 |
| **Promedio** | 3.20 | 3.10 | 2.50 | **1.82** | | 0.53 | 2.95 | 3.24 | 68.3 | 77.5 |

Qué clasificaron los 10 jueces en `comprueba` (138 pasos con dato): `declarada` 79, `sin abrir` 31, `abierta` 12,
`no` 10, `débil` 6, `sí` 0. Es decir, 9 % de las comprobaciones de las referencias se vieron.

Por qué no se vieron (lo que los jueces escribieron):
- **Khan Academy (las dos rutas, los 4 jueces):** todas las páginas devolvieron «A required part of this site
  couldn't load». 0 comprobaciones vistas de 40 intentadas. D7 verificado 0.00.
- **CS50x (los 2 jueces):** las URL transcritas son los índices `psets/N`, que listan los problemas pero no
  muestran `check50`; está en la página de cada problema. Cada juez abrió una sola página de problema (Cash,
  Scrabble), vio `check50`, `style50` y `submit50`, y dejó los demás pasos en `declarada`. Además el proyecto final
  quedó `débil` (requisitos de entrega, no de fondo), y un juez marcó `abierto` el paso 1 (−1).
- **Full Stack Open (los 2 jueces):** 10 de las 15 URL son portadas de parte sin ejercicios; `courses.mooc.fi`
  devolvió solo el título en 6 páginas. Los dos dicen que el sistema de entregas registra un conteo que el alumno
  declara. Proyecto `persona` en los dos: el sistema de entregas no abrió.
- **The Odin Project:** un juez vio 5 lecciones de proyecto con sus requisitos (`abierta` 5) y tomó como
  integrador el portafolio que empieza en el paso 2 y se publica en GitHub Pages (`público`); el otro exigió ver la
  comprobación de todo lo que la práctica nombra (`abierta` 1, `declarada` 8) y tomó Odin-Book, paso 10, con
  hosting «a elección» (`persona`). Las «Student Solutions» que la transcripción cita no aparecieron en ninguna
  lección abierta.
- Los jueces avisan que la herramienta web entrega un resumen hecho por un modelo pequeño, no la página: «no
  muestra check50» quiere decir que el resumen no lo reportó.

### Expectativas

| # | Expectativa | v2.3 | Dato |
|---|---|---|---|
| 1 | Referencia arriba de controles | no remedida (v2.2: pasa) | Con las 5 rutas v2.3 y la fórmula v2.3 sobre las tablas v2.2 de las otras 8: referencias 70.1 (10), controles 15.1 sobre las 2 con D7 (freeCodeCamp queda `sin dato`; con su puntaje renormalizado, 72.6, el promedio de los 3 es 34.3) |
| 2 | CS50x, FSO y Odin con D7 ≥ 3 | **falla** | CS50x 1.46, FSO 2.48, Odin 2.45. Ninguna llega; un solo juez de Odin pasa de 3 (3.10) |
| 3 | roadmap.sh D7 ≤ 1 y D8 ≤ 2 | no remedida (v2.2: pasa) | Con la fórmula v2.3 sobre su tabla v2.2 sigue en D7 0 y D8 0 |
| 4 | OSSU: duración o abandono | no remedida (v2.2: pasa) | — |
| 5 | Odin y FSO con D6 ≥ 3 | pasa | Odin 3.50 (3 y 4), FSO 3.00 (3 y 3) |
| 6 | Khan con D7 menor que Odin | pasa | 1.45 y 1.27 contra 2.45. El juez más bajo de Odin (1.80) queda arriba de los cuatro jueces de Khan (1.22–1.50) |
| 7 | Google UX: credencial | no remedida (v2.2: pasa con reserva) | — |
| 8 | Ninguna de referencia con más de 2 `atorado` | pasa | 0 pasos `atorado` en las 5 rutas con los 10 jueces |
| 9 | r2 por debajo de CS50x y Odin en D7 | **falla** | r2 con v2.3 (un juez): T09 2.94, T05 2.25, T11 1.80. T09 queda arriba de las dos (1.46 y 2.45); T05 y T11 arriba de CS50x. Las cotas de las otras 10 (fórmula v2.3 sobre su tabla v2.1): 7 quedan arriba de CS50x y 3 arriba de Odin (T03 2.81, T13 2.81, T04 2.78; ver `../runs/r2/scores-judge-v2.3.md`) |
| 10 | T11 entre las 3 primeras de r2 | **falla** | T11 1.80: tercera de las 3 recalificadas y por debajo de las cotas de 7 de las otras 10. Su juez dejó `relleno` 5 pasos (ningún paso posterior los usa) y el integrador `sin destinatario` |

Fallas: **3** (2, 9 y 10). Con v2.2 fallaba 1 (la 9).

Nota sobre la 9: con v2.2 fallaba porque 3 rutas de r2 quedaban arriba de las referencias con D7 3.3–3.8. Con v2.3
esas tres bajan (3.61 → 2.33 en promedio), pero las referencias bajan más (CS50x 3.17 → 1.46, Odin 3.16 → 2.45).

### Ruido (diferencia absoluta entre los dos jueces)

| Par | ΔD7 | Causa |
|---|---|---|
| The Odin Project | 1.30 | Proyecto distinto (`público` desde el paso 2 contra `persona` en el paso 10: p = 1 contra 0.56) y criterio distinto de `abierta` (5 contra 1) |
| CS50x | 0.88 | Mismo v (38 % y 42 %); un juez marcó `apoyo = abierto` en el paso 1 (Scratch) y el script restó 1 |
| r3 T14 | 0.58 | Los laboratorios (Natas, PortSwigger) cargaron para un juez y no para el otro: `abierta` 2 contra 5 |
| r3 T03 | 0.30 | Uno listó 5 comprobaciones externas y el otro 2; un paso `atorado` de diferencia en el proyecto |
| Full Stack Open | 0.15 | — |
| Khan Estadística | 0.11 | — |
| Khan Educación financiera | 0.09 | — |
| r3 T01 | 0.08 | — |

| | D2 | D3 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|
| 8 pares (criterio C2) | — | — | — | **0.44** | — | — |
| Benchmark, 5 pares | 0.40 | 0.60 | 0.20 | 0.51 | 0.39 | 3.7 |
| r3, 3 pares | 0.00 | 0.00 | 0.67 | 0.32 | 0.48 | 5.8 |
| Benchmark v2.2, 13 pares | 0.23 | 0.23 | 0.00 | 0.51 | 0.37 | 4.6 |

- El ajuste por último tercio `guiado`, que con v2.2 explicaba dos brechas de 1.00, no apareció en ningún par.
- Las dos brechas grandes que quedan vienen de un solo dato cada una: qué proyecto es el integrador (Odin) y un
  −1 entero por `abierto` en el primer tercio (CS50x). Las dos son reglas que v2.3 no cambió o no cerró bien.
- En las cinco del benchmark solas el ruido es 0.51, igual que v2.2 sobre 13. C2 pasa por los tres pares de r3.

### Los cuatro criterios

| # | Criterio | Resultado | Dato |
|---|---|---|---|
| C1 | La 9 pasa y fallan menos de 3 | **falla** | Fallan 3 (2, 9 y 10) |
| C2 | Ruido de D7 ≤ 0.50 en los 8 pares | pasa | 0.44 (benchmark 0.51, r3 0.32, máximo 1.30) |
| C3 | r3 sin techo: a lo más 2 rutas con D7 ≥ 3.90 y desviación ≥ 0.30 | pasa | 1 ruta (T04, 4.00); desviación 0.34; rango 2.60–4.00 (`../runs/r3/scores-judge-v2.3.md`) |
| C4 | Ruta de r3 arriba de CS50x u Odin solo si su D7 verificado también lo está | **falla** | Las 14 rutas de r3 quedan arriba de las dos referencias en D7. En D7 verificado, 13 también (referencias: CS50x 0.49, Odin 1.24); T05 no (2.60 contra 2.45 en D7, 1.19 contra 1.24 en verificado) |

Sobre C4: pasa en 13 de 14 según la letra del criterio, pero la letra no cuenta lo que pasó. El D7 verificado de las
referencias es bajo porque el juez no pudo abrir sus autocalificadores, no porque no existan. Que r3 quede arriba de
CS50x con v2.3 no dice que su práctica sea mejor: dice que las comprobaciones de r3 están escritas en la ruta o en
páginas y PDF que la herramienta sí lee, y las de CS50x y Khan no.

### Qué sí arregló v2.3
- **El techo de r3:** D7 promedio 3.81 → 3.11; de 7 rutas en 4.00 a 1; de `comprueba = sí` en 488 de 488 celdas a
  70 % con crédito completo (`sí` 126 y `abierta` 97 de 319), 14 % `débil`, 13 % `declarada`, 2 % `sin abrir`.
- **Los PDF:** los jueces leyeron con `tools/pdf_text.py` las guías de la UNAM, el CCH, la U. de Chile, la U.
  Veracruzana, CONDUSEF, la Secretaría de Salud y el INEGI, y encontraron errores que v2.2 no veía (diapositivas de
  respuestas con otro número, una clave que no trae lo que la práctica cita).
- **El proyecto:** las cinco rutas de r3 con destinatario «una persona que conoces» quedan `persona` (d = 0.75), y
  también T03 y T11, cuyo destino público no abrió (datos.gob.mx 403, Kaggle solo título), y T05 (un compañero de
  Tandem o un colega).
- **El ajuste de apoyo** dejó de producir brechas de 1.00.

### Qué no arregló o empeoró
1. **Castiga lo que la herramienta no lee, sea de quien sea.** Khan Academy, las páginas de video y las aplicaciones
   con JavaScript quedan `declarada` siempre. Para una ruta generada eso es un defecto de la ruta a medias (el alumno
   sí puede abrir YouTube); para una referencia transcrita es un defecto de la medición.
2. **Las referencias se transcribieron para v2.0–v2.2**, con una URL de portada por unidad. v2.3 necesita la URL
   donde está la comprobación (la página del problema con `check50`, la lección del proyecto).
3. **Qué proyecto es el integrador** sigue abierto cuando hay un portafolio y un proyecto final (Odin).
4. **El −1 entero por `abierto` en el primer tercio** sigue siendo un escalón (CS50x).
5. **`abierta` no tiene umbral:** un juez la da si vio que el laboratorio existe; otro exige ver cada cosa citada.

### Qué probaría después (no hecho)
1. **Evidencia de comprobación leída una vez, con navegador.** Un paso previo que abra con un navegador real la
   página de comprobación de cada paso (las de Khan, CS50, Kaggle, calculadoras) y guarde el texto en el paquete de
   evidencia, igual para los dos jueces. Quita el ruido por carga y deja de castigar JavaScript. Es el punto 2 de
   «Qué cambiar después» de `resultados-v2.2.md`, que v2.3 tampoco hizo.
2. **Retranscribir las 5 referencias con la URL de la comprobación** de cada unidad y recalificar el benchmark antes
   de leer otra vez las expectativas 2 y 9. Hasta entonces, la 2 no mide al juez sino a la transcripción.
3. **Regla para el integrador** cuando hay varios candidatos, y **ajuste proporcional** para `abierto` en el primer
   tercio.
4. **Umbral de `abierta`:** vista si el juez vio la señal para al menos un ejercicio de los que la práctica nombra y
   ninguno lo contradice; escribirlo con ejemplos.
5. Solo después, **medir el ruido sobre las 13 rutas** del benchmark con dos jueces.

Mientras tanto, lo que se puede usar de v2.3: el orden de las rutas generadas entre sí (r3 ya no está pegada al
tope) y el **D7 verificado** como piso. No se puede usar para comparar rutas generadas contra las referencias.

### Costo, desvíos y páginas que no cargaron
- **Costo** (transcripciones de los subagentes, `tools/gen_stats.py`, precios de lista de `claude-sonnet-5-5`):
  23.99 USD por las 30 instancias, 0.80 por juez (v2.2.1: 0.74). Benchmark 5.58 (10), r3 16.20 (17), r2 2.21 (3).
  Entre 122 y 762 segundos activos por juez. No incluye la sesión orquestadora.
- **Subagentes de la sesión:** 30 de 30, ninguno repetido.
- **Desvíos que los jueces declararon:** uno (r3 T09) consultó la herramienta de asesor y corrigió cinco puntos de
  su salida antes de entregar; dos intentaron un paso que la regla de tramos dejaba fuera y lo marcaron `declarada`
  en vez de `sin abrir` (r3 T11 paso 3; CS50x segundo juez, paso 2); uno escribió la línea `Datos:` con `|` en vez
  de `·` (r3 T04, CS50x segundo juez: el script la lee igual). Los puntajes se dejaron como cada juez los escribió.
- **Páginas del benchmark que no cargaron:** Khan Academy (todas, 4 jueces); `courses.mooc.fi` (solo título, 6
  páginas por juez); portadas de parte de Full Stack Open sin ejercicios; dos URL de The Odin Project que los jueces
  armaron y dieron 404; SQLZoo sin verificador a la vista; la galería de CS50 cortada en 100,000 caracteres; un
  artículo de soporte de Khan con HTTP 403. Las de r3 y r2 están en sus archivos de puntajes.
- **Límites de esta validación:** 5 de 13 rutas del benchmark; r3 con un juez en 11 de 14 rutas; r2 con un juez en 3
  de 13; ruido sobre 8 pares; las expectativas 1, 3, 4 y 7 no se remidieron.
