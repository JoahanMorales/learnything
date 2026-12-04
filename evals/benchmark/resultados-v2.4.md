# Resultados del benchmark · juez v2.4 (2026-12-04)

Este archivo tiene dos partes. La **parte 1** (qué cambia, muestra y criterios de éxito) se escribió y se subió
**antes de correr ningún juez v2.4**; no se edita después. La **parte 2** (resultados) se agrega al terminar. Los
resultados de v2.3 siguen en `resultados-v2.3.md`, los de v2.2 en `resultados-v2.2.md` y los de v2.0 y v2.1 en
`resultados.md`.

## Parte 1 · Qué cambia, qué se va a correr y qué cuenta como éxito (fijado antes de calificar)

### Qué es v2.4
`../judge-v2.md` §«v2.4» y su historial. v2.3 no cumplió sus criterios porque los jueces vieron 9 % de las
comprobaciones de las cinco rutas de referencia. v2.4 no cambia cuánto vale cada cosa: cambia **qué puede ver el
juez** y cierra tres reglas que v2.3 dejó abiertas.

1. **Evidencia de comprobación leída una vez, con navegador** (`../tools/check_evidence.py`). Antes de calificar, un
   Chromium real abre cada página de comprobación de la ruta, espera a que corra su JavaScript y guarda el texto que
   quedó en la página, sin resumir, en el paquete del juez (`<código>.checks.md` y `<código>.checks/`). Los dos jueces
   de una ruta reciben el mismo paquete. Una página que no se pudo leer queda anotada con su motivo. El juez verifica
   **todos** los pasos contra el paquete; sus aperturas en vivo bajan de 14 a 4 y no dan crédito de comprobación.
2. **Las cinco rutas de referencia se retranscriben** en `transcripciones-v2.4/`, con las mismas unidades (los mismos
   pasos, en el mismo orden) que la transcripción anterior, y con un campo nuevo por paso, `comprobacion`: la URL
   donde vive la comprobación de esa unidad (la página del problema, la lección del proyecto, la página de ejercicios,
   el ejercicio o la prueba de unidad), qué hay ahí y cómo se encontró esa URL. La `practica` se reescribe solo con lo
   que esas páginas dicen; no se agrega nada que el curso no tenga. Las transcripciones anteriores no se tocan.
3. **Umbral de `abierta`** con ejemplos, **regla del integrador** cuando hay varios candidatos y **ajuste
   proporcional** por práctica `abierto` en el primer tercio (`../judge-v2.md` §«v2.4», puntos 2 a 4).

### Qué páginas entran al paquete (regla fija, igual para todos)
- **Ruta de referencia retranscrita:** las URL de `comprobacion` de cada paso y las de `proyecto.destino`.
- **Ruta generada (r3, r2):** no tiene ese campo y no se edita. Entran, por paso, la URL de cada recurso y toda URL
  escrita en su `practica`; y toda URL escrita en el bloque `proyecto`. Sin elegir: todas.
- Una URL se lee una vez por ruta aunque la usen varios pasos. Sin iniciar sesión, sin crear cuentas, sin aceptar
  avisos de consentimiento y sin responder verificaciones de robot: una página que pide cualquiera de esas cosas
  queda como la página la mostró y, si no trae contenido, `no leída`. No se interactúa con la página (no se contesta
  ningún ejercicio): se guarda lo que muestra al cargar.
- Un PDF se guarda como el texto de sus páginas (`pdf_text.py`); si no tiene texto, `no leída`.

### Qué se vio antes de fijar esto
- Todos los resultados de v2.3 (`resultados-v2.3.md`), que son la razón de estos cambios.
- La aritmética v2.4 sobre las 30 salidas v2.3 ya publicadas (no es una calificación v2.4): cambia una sola, el
  segundo juez de CS50x, de 1.02 a 1.77 (un paso `abierto` de cuatro en el primer tercio: −0.25 en vez de −1).
- Dos páginas de prueba para saber si el navegador servía: la del problema Cash de CS50x (el texto trae `check50`) y
  la página del curso de estadística de Khan Academy (cargó la lista de unidades, que a los jueces v2.3 no les cargó).
- La regla del integrador se escribió sabiendo que en v2.3 los dos jueces de The Odin Project eligieron proyectos
  distintos (portafolio en GitHub Pages desde el paso 2, `público`, p = 1; Odin-Book en el paso 10, `persona`,
  p = 0.56). La regla elegida («una colección no reúne; entre los que cumplen, el que reúne más pasos») sale de la
  definición que ya existía («un proyecto de unidad que no se reúne con los demás» no cuenta) y **no** es la que más
  favorece a esa ruta: un proyecto final tardío no pasa de m = 0.75. Publicar cada proyecto ya cuenta en `valor`.
- Ningún juez v2.4 se ha corrido. Nada de lo anterior se ajusta después de ver puntajes v2.4.

### Presupuesto y muestra
La sesión tiene unos 30 subagentes (3 a la vez). Se corren **30 instancias nuevas de `claude-sonnet-5-5`**, la misma
muestra que v2.3, para poder comparar versión contra versión:

| Conjunto | Qué se corre | Instancias | Cómo se eligió |
|---|---|---|---|
| Benchmark | CS50x, The Odin Project, Full Stack Open, Khan Estadística y Khan Educación financiera (retranscritas), con **2 jueces** cada una | 10 | Las 5 rutas que nombran las expectativas 2, 5, 6 y 9. Las otras 8 no se recalifican |
| r2 | T09, T05 y T11 con **1 juez** | 3 | Las mismas de v2.3: las 3 rutas de r2 con D7 más alto en v2.2, las que deciden la expectativa 9; T11 es la de la 10 |
| r3 | Las 14 rutas con **1 juez**; **segundo juez** en T01, T03 y T14 | 17 | Las 14 para la distribución (C3 y C4). Los 3 pares son los de v2.3 (salieron de `random.Random(20261203).sample`) |

- **Orden de prioridad** si el tope de subagentes corta antes de 30: benchmark (10), r2 (3), r3 primer juez (14) y al
  final los segundos jueces de r3 en el orden T01, T03, T14. Lo que no se corra se dice, y el criterio que dependa de
  ello se reporta con lo que haya, marcado como incompleto.
- Sin reserva. Si una instancia falla sin dejar salida, se repite una vez si el tope lo permite, y se dice.
- Cada instancia recibe solo su ruta a ciegas (código nuevo), su evidencia, su paquete de comprobaciones, la
  solicitud y `juez.md` (las reglas v2.4 que extrae `tools/judge_brief.py`). No ve puntajes anteriores, ni a otro
  juez, ni este archivo.
- **Lo que esta muestra no decide:** el ruido sobre las 13 rutas del benchmark; un promedio de r2 con v2.4 sobre sus
  13 rutas; las expectativas 1, 3, 4 y 7 (no se remiden); y la expectativa 9 **en firme** para las 10 rutas de r2 sin
  juez v2.4: para ellas solo hay una cota (abajo). Si una cota queda arriba de una referencia, la 9 cuenta como
  falla, igual que en v2.3, aunque un juez v2.4 quizá la bajaría.

### Cómo se leen las expectativas con v2.4 (`expectativas.md` no cambia; igual que en v2.3)
- El valor de una ruta es el promedio de sus instancias v2.4 (una o dos). «D7 ≥ 3» es ≥ 3.00.
- **Remedidas:** 2 (CS50x, Full Stack Open y The Odin Project con D7 ≥ 3.00) · 5 (The Odin Project y Full Stack Open
  con D6 ≥ 3) · 6 (las dos de Khan con D7 menor que The Odin Project) · 8 (ninguna de las 5 de referencia
  recalificadas promedia más de 2 `atorado`).
- **9, sentido estricto con lo que hay:** T09, T05 y T11 de r2 (v2.4, un juez) quedan por debajo de CS50x **y** de
  The Odin Project (v2.4, dos jueces). Para las otras 10 rutas de r2 se usa la fórmula v2.4 sobre su tabla v2.1, que
  es una cota superior (celdas viejas con crédito completo); si alguna cota queda arriba de las dos referencias o de
  una, la 9 falla.
- **10:** T11 queda entre las 3 primeras de r2 en D7, contando las 3 rutas v2.4 y las cotas de las otras 10.
- **No remedidas (1, 3, 4, 7):** conservan su resultado v2.2 y se marcan así.

### Los criterios de éxito
C1 a C4 son los de v2.3, sin cambios. Se agrega C5, y la razón es esta: en v2.3, C4 pasaba en 13 de 14 rutas «según
la letra» solo porque el D7 verificado de las referencias era bajo por no haber podido ver sus comprobaciones. C5
mide eso directamente, para que un C4 aprobado signifique algo.

v2.4 **cumple** solo si pasan los cinco. Si falla alguno se dice cuál y qué se probaría después; no se ajusta el juez
para que pase.

| # | Criterio | Pasa si |
|---|---|---|
| C1 | Expectativas | La 9 pasa **y** fallan menos de 3 de las 10 (las no remedidas cuentan con su resultado v2.2) |
| C2 | Ruido de D7 | El promedio de la diferencia absoluta de D7 entre los dos jueces, en los 8 pares (5 del benchmark y 3 de r3), es ≤ 0.50. Se reporta aparte el del benchmark, el de r3 y el máximo |
| C3 | r3 sin techo | En las 14 rutas de r3: a lo más 2 con D7 ≥ 3.90, y la desviación estándar de D7 (poblacional) es ≥ 0.30 |
| C4 | Las referencias no quedan abajo sin razón | Para cada ruta de r3 con D7 mayor que el de CS50x o el de The Odin Project, su **D7 verificado** también es mayor que el D7 verificado de esa referencia. Si alguna ruta queda arriba solo por crédito no verificado, C4 falla y se dice cuántas |
| C5 | Las comprobaciones de las referencias se ven | En las 10 salidas del benchmark, al menos **60 %** de los pasos con dato en `comprueba` quedan `sí` o `abierta` (v2.3: 12 de 138, 9 %), **y** ninguna de las 5 rutas queda en 0 % |

Además de los criterios se reporta, sin umbral: por referencia, la parte de comprobaciones vistas antes (v2.3) y
después; la distribución de D7; qué se movió y por qué; el costo; las páginas que siguieron sin leerse; y los desvíos.

## Parte 2 · Resultados

**Veredicto: v2.4 no cumple sus propios criterios.** Pasa C2 (ruido), C3 (r3 sin techo) y C5 (las comprobaciones de
las referencias se ven: 82 %, antes 9 %); falla C1 (3 expectativas: la 2, la 9 y la 10) y C4 (4 rutas de r3). Las
fallas son ahora de margen corto y de otra causa que en v2.3: el juez ya ve las comprobaciones de las referencias, y
lo que queda es (a) CS50x en 2.83, a 0.17 del 3.00 que pide la expectativa 2, (b) una ruta de r2 (T09, un juez) 0.11
arriba de CS50x, y (c) crédito de r3 que el paquete no pudo mostrar. No se ajustó nada después de ver estos números.

Qué se corrió: las 30 instancias planeadas, 0 reintentos, todas `claude-sonnet-5-5`, 3 a la vez, en el orden de
prioridad fijado. Salidas, evidencia, índice de comprobaciones, prompt, `juez.md` y mapa de códigos en
`judge-v2/v2.4/` (benchmark), `../runs/r3/judge-v2.4/` y `../runs/r2/judge-v2/v2.4/`.
Tabla: `python -X utf8 -I evals/tools/score_table.py evals/benchmark/judge-v2/v2.4/codes.json
evals/benchmark/judge-v2/v2.4 bench --benchmark --v24`.

### Puntajes del benchmark (5 rutas, promedio de dos jueces)

| Ruta | D2 | D3 | D6 | D7 v2.4 | D7 de cada juez | D7 verificado | D7 v2.3 | D7 verificado v2.3 | D8 | Puntaje v2.4 | v2.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Full Stack Open | 4.00 | 3.00 | 3.00 | 3.85 | 3.90 · 3.80 | 3.80 | 2.48 | 0.90 | 3.60 | 88.2 | 78.4 |
| The Odin Project | 3.50 | 2.50 | 4.00 | 3.12 | 3.18 · 3.07 | 2.65 | 2.45 | 1.24 | 3.00 | 79.9 | 73.7 |
| CS50x | 3.00 | 3.50 | 2.50 | 2.83 | 2.71 · 2.94 | 2.60 | 1.46 | 0.49 | 2.69 | 72.0 | 61.4 |
| Khan Estadística | 2.00 | 2.00 | 3.00 | 2.81 | 2.81 · 2.81 | 2.81 | 1.45 | 0.00 | 2.88 | 64.7 | 73.8 |
| Khan Educación financiera | 3.00 | 3.00 | 1.00 | 2.06 | 1.58 · 2.53 | 1.96 | 1.27 | 0.00 | 3.81 | 65.8 | 54.3 |
| **Promedio** | 3.10 | 2.80 | 2.70 | **2.93** | | 2.76 | 1.82 | 0.53 | 3.20 | 74.1 | 68.3 |

Khan Estadística sube 1.36 en D7 y baja 9 puntos en total: sus dos jueces nuevos contaron 3 violaciones de orden y 3
repeticiones cada uno (D2 2 y D3 2; en v2.3 fueron 3.5 y 4). Eso es variación de D2 y D3 entre jueces, no un cambio
de regla de v2.4.

### Parte de las comprobaciones vistas, por referencia (pasos con dato en `comprueba` que quedaron `sí` o `abierta`, sumando los dos jueces)

| Ruta | v2.3 | v2.4 | Qué quedó sin verse en v2.4 |
|---|---|---|---|
| CS50x | 2 de 26 (8 %) | 18 de 26 (69 %) | Semanas 9 y 12 no tienen práctica (`no`, 4 celdas); el proyecto final quedó `débil` en los dos jueces (la página da requisitos de entrega, no de fondo; el gradebook pide cuenta); un juez dejó `débil` los pasos 1 y 10 |
| The Odin Project | 6 de 22 (27 %) | 15 de 22 (68 %) | Paso 3 (el repositorio de ejercicios CSS muestra solo carpetas) y paso 9 (SQL Zoo: solo el índice) `declarada` en los dos; el sitio personal del paso 11 `débil` |
| Full Stack Open | 4 de 30 (13 %) | 28 de 30 (93 %) | Paso 1: las soluciones modelo están detrás de inicio de sesión |
| Khan Estadística | 0 de 28 (0 %) | 30 de 32 (94 %) | Paso 16 (Course challenge): la página solo trae «30 questions» y «Let's go» |
| Khan Educación financiera | 0 de 32 (0 %) | 26 de 32 (81 %) | Pasos 1 y 15 sin ejercicios (`no`); paso 16 `declarada` |
| **Total** | **12 de 138 (9 %)** | **117 de 142 (82 %)** | |

Las 10 salidas juntas: `abierta` 117, `declarada` 9, `débil` 7, `no` 9, `sin abrir` 0, `sí` 0. Las 233 páginas de
comprobación de las cinco referencias se leyeron (Khan Academy y `courses.mooc.fi` incluidos, que en v2.3 no
cargaron). Aperturas en vivo en el benchmark: 4 en total (CS50x, 2 por juez), ninguna con crédito.

Reservas que los jueces escribieron sobre lo «visto»:
- En Khan Academy la página de un ejercicio muestra la primera pregunta y el botón «Check»; ninguna página muestra
  una respuesta calificada. Los cuatro jueces aceptaron el botón y el umbral «Get 3 of 4 questions to level up!»
  como la señal, según el umbral de `abierta`. Las páginas de las pruebas de unidad no aportaron nada.
- En Full Stack Open los pasos 11 a 13 son `abierta` por requisitos y flujos de CI: un juez lo llama «el caso más
  generoso».
- La página índice de SQL Zoo trae una nota dirigida a asistentes de IA (que no den respuestas completas). El juez
  la trató como texto de la página y no la siguió.

### Expectativas

| # | Expectativa | v2.4 | Dato |
|---|---|---|---|
| 1 | Referencia arriba de controles | no remedida (v2.2: pasa) | — |
| 2 | CS50x, FSO y Odin con D7 ≥ 3 | **falla** | FSO 3.85 y Odin 3.12 pasan; CS50x 2.83 no (2.71 y 2.94). En v2.3 no pasaba ninguna |
| 3 | roadmap.sh D7 ≤ 1 y D8 ≤ 2 | no remedida (v2.2: pasa) | — |
| 4 | OSSU: duración o abandono | no remedida (v2.2: pasa) | — |
| 5 | Odin y FSO con D6 ≥ 3 | pasa | Odin 4.00 (4 y 4), FSO 3.00 (3 y 3) |
| 6 | Khan con D7 menor que Odin | pasa | 2.81 y 2.06 contra 3.12. Los dos jueces de Odin (3.18, 3.07) quedan arriba de los cuatro de Khan (1.58–2.81) |
| 7 | Google UX: credencial | no remedida (v2.2: pasa con reserva) | — |
| 8 | Ninguna de referencia con más de 2 `atorado` | pasa | Khan Estadística promedia 1.5 (2 y 1 pasos); las otras cuatro, 0 |
| 9 | r2 por debajo de CS50x y Odin en D7 | **falla** | r2 con v2.4 (un juez): T09 2.94, T11 2.34, T05 2.25. T09 queda 0.11 arriba de CS50x (2.83) y debajo de Odin (3.12); T05 y T11, debajo de las dos. Las cotas de las otras 10 (fórmula v2.4 sobre su tabla v2.1) quedan todas debajo de las dos: la más alta es 2.81 (T03 y T13) |
| 10 | T11 entre las 3 primeras de r2 | **falla** | T11 2.34 (v2.3: 1.80): séptima de 13, debajo de T09 y de cinco cotas (T03 2.81, T13 2.81, T04 2.78, T01 2.44, T08 2.41). Su juez dejó `relleno` 4 pasos y el integrador `sin destinatario` |

Fallas: **3** (2, 9 y 10), las mismas que en v2.3, con otro tamaño:
- **2:** en v2.3 las tres referencias quedaban debajo de 3 por 0.5 a 1.5; ahora solo CS50x, por 0.17. Lo que le
  falta no es evidencia sin ver: dos de sus 13 pasos no tienen práctica (crédito 0), el proyecto final quedó `débil`
  y empieza en el último paso (m = 0.75, p = 0.75). Con p = 0.75 necesitaría v = 0.75; sus jueces dieron 0.65 y 0.73.
- **9:** en v2.3, 3 rutas con juez y 7 cotas quedaban arriba de CS50x y 3 arriba de Odin. Ahora queda arriba de CS50x
  una sola ruta, con un solo juez y por menos que la brecha entre los dos jueces de CS50x (0.23). En sentido estricto
  falla; con esta muestra no se puede decir que T09 quede arriba de CS50x ni que quede abajo.
- **10:** la comparación sigue siendo desigual: T11 con juez v2.4 contra cotas con crédito completo de celdas viejas.

### Ruido (diferencia absoluta entre los dos jueces)

| Par | ΔD7 | ΔD7 v2.3 | Causa en v2.4 |
|---|---|---|---|
| Khan Educación financiera | 0.95 | 0.09 | Mismo `comprueba` (13 `abierta`, 1 `declarada`, 2 `no` en los dos). Un juez marcó `relleno` los pasos 4, 8, 9 y 11 («solo el Course challenge los vuelve a preguntar») y `abierto` el paso 1 sin práctica (−0.20); el otro marcó `propósito` del 2 al 14. v = 0.59 contra 0.84 |
| CS50x | 0.23 | 0.88 | `abierta` 8 contra 10 (pasos 1 y 10) y un paso `relleno` |
| r3 T14 | 0.21 | 0.58 | Paso 8 (laboratorio de PortSwigger): `abierta` para uno (objetivo y solución en la página), `declarada` para el otro (no muestra «Solved») |
| r3 T01 | 0.13 | 0.08 | Guía en PDF con fórmulas sin símbolos: 7 `declarada` para uno, 0 para el otro |
| The Odin Project | 0.11 | 1.30 | Integrador distinto otra vez (sitio personal desde el paso 2, p = 1, contra Odin-Book en el paso 10, p = 0.75), pero los dos `público` |
| Full Stack Open | 0.10 | 0.15 | — |
| r3 T03 | 0.00 | 0.30 | — |
| Khan Estadística | 0.00 | 0.11 | — |

| | D2 | D3 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|
| 8 pares (criterio C2) | — | — | — | **0.22** | — | — |
| Benchmark, 5 pares | 0.60 | 0.40 | 0.20 | 0.28 | 0.35 | 3.6 |
| r3, 3 pares | 0.00 | 0.67 | 0.33 | 0.11 | 0.29 | 4.4 |
| v2.3, 8 pares | — | — | — | 0.44 | — | — |

- El ruido de D7 baja a la mitad (0.44 → 0.22). Con el mismo paquete, la columna `comprueba` casi coincide entre
  jueces; lo que más separa ahora es la columna `valor` (`relleno` contra `propósito`), que v2.4 no tocó.
- La regla del integrador no hizo que los dos jueces de Odin eligieran el mismo proyecto. Uno aplicó «el que reúne
  más pasos» (sitio personal, 9 pasos); el otro descartó el sitio personal porque su lección no pide un entregable
  y tomó Odin-Book. La brecha fue chica porque el destino salió igual, no porque la regla cerrara el caso.
- D2 sigue ruidoso en el benchmark (0.60; Khan Educación financiera 4 contra 2).

### Los cinco criterios

| # | Criterio | Resultado | Dato |
|---|---|---|---|
| C1 | La 9 pasa y fallan menos de 3 | **falla** | Fallan 3 (2, 9 y 10) |
| C2 | Ruido de D7 ≤ 0.50 en los 8 pares | pasa | 0.22 (benchmark 0.28, r3 0.11, máximo 0.95) |
| C3 | r3 sin techo: a lo más 2 rutas con D7 ≥ 3.90 y desviación ≥ 0.30 | pasa | 0 rutas; desviación 0.34; rango 2.71–3.79 (`../runs/r3/scores-judge-v2.4.md`) |
| C4 | Ruta de r3 arriba de CS50x u Odin solo si su D7 verificado también lo está | **falla** | 9 rutas de r3 quedan arriba de CS50x (2.83) y 6 arriba de Odin (3.12). Fallan 4: T03, T06 y T13 contra CS50x (verificado 2.49, 2.00 y 2.35 contra 2.60) y T12 contra Odin (2.62 contra 2.65) |
| C5 | ≥ 60 % de las comprobaciones de las referencias vistas y ninguna ruta en 0 % | pasa | 117 de 142 (82 %); la más baja, Odin con 68 % |

Sobre C4: en v2.3 las 14 rutas de r3 quedaban arriba de las dos referencias y el criterio pasaba «según la letra»
en 13 porque el D7 verificado de las referencias era casi 0. Ahora el verificado de las referencias es 2.60 y 2.65,
5 rutas de r3 quedan debajo de CS50x y 8 debajo de Odin, y el criterio distingue: las 4 que fallan son rutas cuyo
D7 depende de comprobaciones `declarada` o `sin abrir` y de un destinatario `persona`.

### Qué sí arregló v2.4
- **El juez ve las comprobaciones de las referencias:** 9 % → 82 %; ninguna referencia en 0 %; las 233 páginas
  leídas. El D7 verificado promedio de las referencias pasa de 0.53 a 2.76.
- **El orden de las referencias se parece al esperado:** FSO 3.85, Odin 3.12, CS50x 2.83, Khan 2.81 y 2.06. En v2.3
  las 14 rutas de r3 quedaban arriba de las cinco.
- **El ruido de D7:** 0.44 → 0.22; las dos brechas grandes de v2.3 (Odin 1.30, CS50x 0.88) bajaron a 0.11 y 0.23.
- **El −1 entero por `abierto` en el primer tercio** ya no aparece: el ajuste proporcional restó 0.20 en un caso.
- **Los jueces casi no abren páginas:** 14 aperturas en vivo entre los 30 (tope 4 cada uno), ninguna con crédito.

### Qué no arregló o empeoró
- **CS50x no llega a 3** (arriba).
- **El paquete de las rutas generadas muestra menos que el de las referencias.** Para una ruta generada entran sus
  recursos y las URL escritas en la práctica; si la práctica cita una subpágina que no está escrita como URL, no
  entra. En r3, de 147 comprobaciones externas quedaron `abierta` 78 (53 %), `declarada` 56 y `sin abrir` 13. Lo
  que faltó: las páginas de soluciones de OpenStax (T13: 6 `sin abrir`; T07: «la clave es solo un enlace del
  menú»), las páginas de nivel de Bandit y Natas (T14), las páginas de ejercicios detrás de un índice de curso
  (r2 T11), y todo lo que vive dentro de un video (YouTube deja título, descripción y capítulos, sin transcripción).
  Esto baja el crédito de r3 respecto de las referencias, cuyas URL de comprobación se buscaron una por una.
- **La columna `valor` es ahora la mayor fuente de ruido** (Khan Educación financiera, 0.95).
- **La regla del integrador** no produjo acuerdo en Odin.
- **La herramienta marcó `leída` 7 páginas que eran un aviso de bloqueo** (6 de CONDUSEF en r3 T06, «Web Page
  Blocked!», y `datos.gob.mx` en r3 T03, «Access Denied»). Los jueces lo notaron y no dieron crédito. Corregido
  después de calificar (`check_evidence.py`: una página corta que solo es un aviso de bloqueo queda `no leída`, con
  prueba); no se recapturó nada.
- **Las advertencias `aviso` casi siempre son falsas** («404» y «captcha» como palabras del contenido o del banner
  de cookies): 13 jueces lo reportaron. Estorban más de lo que ayudan.

### Qué probaría después (no hecho)
1. **Paquete de rutas generadas con las subpáginas que la práctica nombra:** que el generador escriba la URL exacta
   de cada comprobación (como el campo `comprobacion` de las referencias) o que la herramienta siga un nivel de
   enlaces dentro del mismo sitio cuando la práctica cita «la clave», «las soluciones» o un ejercicio por nombre.
   Es lo que más pesa en C4 y en la comparación r3 contra referencias.
2. **Expectativa 2 con CS50x:** decidir si un paso sin práctica debe contar 0 en v (hoy sí) cuando el curso lo
   declara como semana de clase sin tarea, y si el proyecto final de CS50x es `débil`. Es una decisión de rúbrica, no
   de evidencia; no la tomé.
3. **`valor`:** una regla para «solo un examen final vuelve a preguntar esto» (`relleno` o `propósito`), con
   ejemplos, y medirla en los mismos pares.
4. **Integrador:** decir qué es «reunir» un paso (¿una colección que enlaza proyectos los reúne?) con el caso de
   Odin como ejemplo.
5. **Expectativas 9 y 10 en firme:** un juez v2.4 en las otras 10 rutas de r2 y un segundo juez en T09, T05 y T11.
6. **Videos:** capturar la transcripción cuando la página la ofrece sin sesión, o tratar «el minuto X del video»
   como comprobación no visible por regla.
7. Quitar «404» y «captcha» de los avisos o exigirlos en páginas cortas.

### Costo, desvíos y páginas que no se leyeron
- **Costo** (transcripciones de los subagentes, `tools/gen_stats.py`, precios de lista de `claude-sonnet-5-5`):
  32.99 USD por las 30 instancias, 1.10 por juez (v2.3: 0.80). Benchmark 10.57 (10), r3 19.81 (17), r2 2.61 (3).
  Entre 184 y 931 segundos activos por juez. El paquete hace cada juez más caro (lee archivos largos). No incluye
  la sesión orquestadora ni la captura (771 filas de paquete, navegador local, sin costo de modelo).
- **Subagentes de la sesión:** 30 de 30, ninguno repetido.
- **Desvíos:**
  - *El texto de las páginas no está en el repositorio.* Lo que cada página mostró se guardó en el paquete que
    leyeron los jueces, fuera del repo; aquí queda solo el índice `<código>.checks.md` (URL, estado, caracteres,
    aviso). Razón: es contenido de terceros (cursos y libros enteros) y pesa decenas de MB. El paquete se rehace con
    `check_evidence.py capture` y `pack`, pero una página puede haber cambiado.
  - *Jueces:* el prompt decía «no ejecutes scripts»; 22 de 30 usaron la terminal para buscar y leer por tramos los
    archivos del paquete, uno (r3 T03, primer juez) corrió un fragmento de Python de solo lectura para contar
    recursos y otro (r3 T01, segundo juez) intentó uno que falló. Un juez de CS50x hizo 2 aperturas en vivo y una
    falló. Dos escribieron la línea `Datos:` con `|` en vez de `·` (r2 T05, r2 T11: el script la lee igual). El juez
    de r2 T09 no abrió 7 de los 15 archivos de su paquete (verificó los 4 pasos que listó). Los puntajes se dejaron
    como cada juez los escribió.
  - *Corrección de la herramienta después de calificar* (avisos de bloqueo, arriba).
- **Páginas que no se leyeron:** benchmark y r2, ninguna. r3: 3 reales (un PDF de la Universidad Veracruzana en T02,
  el registro de Terraform en T03 por tiempo, un capítulo de d2l.ai en T11), las 7 de bloqueo (T06 y T03) y 16
  «URL» de T03 que no son páginas (`http://IP-DE-LA-VM`, `localhost`, texto de comandos que la regla tomó como
  URL). Detalle en `../runs/r3/scores-judge-v2.4.md`.
- **Páginas leídas que no mostraron lo que se buscaba:** arriba, en «Qué no arregló».
- **Límites de esta validación:** 5 de 13 rutas del benchmark; r3 con un juez en 11 de 14 rutas; r2 con un juez en 3
  de 13 y cotas en las otras 10; ruido sobre 8 pares; las expectativas 1, 3, 4 y 7 no se remidieron; las URL de
  comprobación de las referencias las buscó la misma sesión que corrió el juez (están en `transcripciones-v2.4/` con
  cómo se encontró cada una), y las de las rutas generadas no se buscaron: salen de la ruta tal como está. Esa
  diferencia favorece a las referencias y es la razón del punto 1 de «Qué probaría después».
