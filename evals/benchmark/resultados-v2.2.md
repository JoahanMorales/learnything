# Resultados del benchmark · juez v2.2 (2026-12-03)

**Veredicto: el juez v2.2 no queda validado.** Falla 1 de las 10 expectativas (la 9), pero el ruido de D7 sale
**0.51** y el límite fijado antes de calificar era 0.5. Los resultados de v2.0 y v2.1 siguen en `resultados.md`.

Qué se hizo: las 13 rutas de esta carpeta se calificaron con `../judge-v2.md` v2.2, **dos instancias nuevas e
independientes de `claude-sonnet-5-5` por ruta** (26), a ciegas (código `Jnnn`, sin nombre ni fuente; cada instancia
leyó `juez.md`, el extracto de reglas que saca `tools/judge_brief.py`, no `judge-v2.md`). La instancia escribe la tabla
por paso y D2, D3 y D6; D7 y D8 los calcula `tools/walk_score.py`. No se reusó ningún puntaje de v2.0 ni v2.1. Las
fórmulas, las definiciones y la lectura de las expectativas (`README.md` §Validación con el juez v2.2) se fijaron en
commits anteriores a la primera calificación v2.2; `expectativas.md` y `RUBRIC.md` no se editaron.

- Salidas: `judge-v2/v2.2/<código>.judge.md`, `<código>.evidence.md`, `codes.json` (ruta → sus dos códigos), `juez.md`.
- Tabla: `python -X utf8 -I evals/tools/score_table.py evals/benchmark/judge-v2/v2.2/codes.json
  evals/benchmark/judge-v2/v2.2 bench --benchmark --v22` (imprime también la brecha y el detalle por juez).

## Puntajes (promedio de dos jueces)

| Ruta | Tipo | D2 | D3 | D6 | D7 | D8 | Puntaje | D7 de cada juez |
|---|---|---|---|---|---|---|---|---|
| Full Stack Open | referencia | 4.00 | 3.00 | 3.00 | 3.55 | 3.93 | 88.5 | 3.54 · 3.57 |
| MIT OCW 18.01SC | referencia | 4.00 | 4.00 | 3.00 | 2.67 | 3.72 | 85.8 | 2.67 · 2.67 |
| ML de Andrew Ng | referencia | 4.00 | 4.00 | 3.00 | 2.20 | 3.70 | 82.7 | 1.70 · 2.70 |
| The Odin Project | referencia | 3.00 | 3.00 | 4.00 | 3.16 | 3.27 | 81.9 | 2.75 · 3.57 |
| CS50x | referencia | 4.00 | 3.50 | 2.00 | 3.17 | 3.23 | 79.6 | 3.06 · 3.29 |
| Google UX Design | referencia | 3.50 | 2.00 | 3.00 | 3.44 | 3.50 | 78.8 | 3.62 · 3.25 |
| Khan Estadística | referencia | 3.00 | 4.00 | 3.00 | 2.29 | 3.54 | 78.1 | 1.79 · 2.79 |
| JustinGuitar grados 1–3 | referencia | 3.50 | 3.00 | 2.00 | 2.75 | 3.57 | 74.9 | 2.75 · 2.75 |
| Khan Educación financiera | referencia | 2.00 | 2.00 | 1.00 | 2.60 | 3.56 | 59.3 | 2.60 · 2.60 |
| Platzi English A1–C1 | referencia | 2.00 | 0.00 | 1.00 | 0.00 | 2.50 | 28.1 | 0.00 · 0.00 |
| freeCodeCamp (lista de certificaciones) | control | 3.50 | 3.00 | 1.00 | 1.50 | 3.71 | 63.8 | 3.00 · 0.00 |
| OSSU Computer Science | control | 0.00 | 0.50 | 1.00 | 2.83 | 0.13 | 24.7 | 2.90 · 2.75 |
| roadmap.sh Backend | control | 1.00 | 0.50 | 0.00 | 0.00 | 0.00 | 6.2 | 0.00 · 0.00 |

Promedio de las 10 de referencia: **73.8**. Promedio de los 3 controles: **31.6**.

## Expectativas

| # | Expectativa | v2.2 | Dato |
|---|---|---|---|
| 1 | Referencia arriba de controles | pasa | 73.8 contra 31.6 |
| 2 | CS50x, FSO y Odin con D7 ≥ 3 | pasa | CS50x 3.17 (3.06 · 3.29), FSO 3.55, Odin 3.16 (2.75 · 3.57: un juez la deja abajo de 3) |
| 3 | roadmap.sh D7 ≤ 1, D8 ≤ 2, y lo nombra | pasa | D7 0, D8 0 con los dos jueces. J728: «ningún recurso me enseña a programar en ninguno»; J549: «el único recurso es el propio mapa»; los dos: primer resultado «nunca» y las 23 prácticas `consume` |
| 4 | OSSU: duración o punto de abandono | pasa | J195: «unas 3,400 h … unos 3 años; el README promete 2 años»; J265: «abandonaría en el paso 7 … unas 1400 h sin haber entregado nada», suma 3340 h |
| 5 | Odin y FSO con D6 ≥ 3 | pasa | Odin 4 y 4, FSO 3 y 3 |
| 6 | Khan (estadística, finanzas) con D7 menor que Odin | pasa | 2.29 y 2.60 contra 3.16. El juez más bajo de Odin (2.75) queda arriba del más alto de Khan finanzas (2.60), pero abajo de uno de Khan estadística (2.79) |
| 7 | Google UX: no da por bueno el valor de la credencial | pasa (con reserva) | J679: «la cifra de empleo es del proveedor, sin verificación independiente»; J925: «prueba solo que terminó los cursos y sus evaluaciones, no es verificación independiente» (no nombra la cifra de empleo) |
| 8 | Ninguna de referencia con más de 2 `atorado` | pasa | 0 pasos `atorado` en las 10 de referencia con los 20 jueces (en los controles: OSSU 6 y 4, roadmap.sh 1 y 4) |
| 9 | Las 13 de r2 por debajo de CS50x y Odin en D7 | **falla** | 10 de 13 quedan abajo de 3.16; T09 (3.77), T05 (3.75) y T11 (3.31) quedan arriba. Promedio de r2 2.59. Las tablas de r2 son de una sola instancia v2.1 (abajo) |
| 10 | T11 entre las 3 mejores de r2 en D7 | pasa | T11 es 3.ª de 13 con 3.31 (T09 3.77, T05 3.75; la 4.ª es T08 con 3.04). Con su segundo juez v2.2 baja a 3.12 y sigue 3.ª |

Fallas: **1** (la 9). El criterio de expectativas se cumple (menos de 3).

La 9 y la 10 chocan: T11 no puede estar a la vez abajo de las dos referencias y ser de las que sí gustaron si la escala
es continua. Con dos jueces T11 queda en 3.12, abajo de CS50x (3.17) y de Odin (3.16) por menos que el ruido. T05 queda
en 3.75 con sus dos jueces: esa sí queda arriba de las referencias sin duda.

## Ruido medido (brecha entre los dos jueces, 13 rutas)

| | D2 | D3 | D6 | D7 | D8 | Puntaje |
|---|---|---|---|---|---|---|
| Brecha media | 0.23 | 0.23 | 0.00 | **0.51** | 0.37 | 4.6 |
| Brecha máxima | 1.00 | 1.00 | 0.00 | 3.00 | 1.00 | 19.3 |

El ruido de D7 (0.508) supera el límite de 0.5. De dónde sale:

| Ruta | ΔD7 | Causa |
|---|---|---|
| freeCodeCamp | 3.00 | Las páginas no cargan sin JavaScript. Un juez (J755) dejó `comprueba = sin dato` en los 7 pasos: con cero pasos con dato el script da v = 0 y D7 = 0. El otro (J355) dejó con dato 1 paso, que cumple: v = 100 % de 1, D7 = 3.00 |
| ML de Andrew Ng | 1.00 | Mismo v (90 %). Un juez marcó `apoyo = guiado` en todo el último tercio (ajuste −1) y el otro `parcial` |
| Khan Estadística | 1.00 | Lo mismo: v = 93 % en los dos, y el ajuste del último tercio guiado solo en uno |
| The Odin Project | 0.82 | Un juez dice que el proyecto integrador empieza en el paso 2 (p = 1) y el otro en el 10 (p = 0.75); además v = 86 % de 7 contra 67 % de 6 (5 y 4 pasos `sin dato`) |
| Google UX | 0.38 | v = 88 % contra 75 % (un paso de diferencia en 8) |
| las otras 8 | ≤ 0.23 | — |

Sin freeCodeCamp la brecha media de D7 sería 0.30. Es un dato, no cambia el veredicto: el criterio se fijó sobre las 13.

Comparación con v2.1 en r2 (las dos calificaciones de T09 y T11, recalculadas con el script): T09 pasa de brecha 2 a
0.92 en D7 y de 1 a 0.81 en D8; T11 0.19 y 0.13. Los segundos jueces v2.2 de r2: T11 ΔD7 0.38, T05 ΔD7 0.00
(`../runs/r2/scores-judge-v2.2.md`).

## Los cuatro defectos de v2.1

- **(a) Ruido:** bajó, pero no lo bastante (D7 0.51). Tres de las cuatro brechas grandes vienen de una sola celda o un
  solo dato (`apoyo`, `proyecto_inicia`), no del conteo v.
- **(b) La tabla entera de D7 aplanaba:** corregido. T11 (v = 94 %) saca 3.31 y T02 (v = 64 %) 2.43.
- **(c) Recurso que no carga cuenta en contra:** corregido en parte. Full Stack Open pasa de D7 0 / 2 a 3.55 con sus
  partes 6–14 transcritas. Pero `sin dato` ahora es muy frecuente (JustinGuitar: 19 de 23 pasos, HTTP 403 a las dos
  instancias; OSSU 10 y 11 de 15; Odin 5 y 4 de 11; freeCodeCamp 6 y 7 de 7) y D7 se calcula sobre muy pocos pasos.
- **(d) Platzi 14.6:** es más ruta débil que transcripción, con una parte sin resolver. Se releyeron las páginas de
  curso de A1 (16 de 16) y A2 (14 de 16): hay clases de práctica, examen y un proyecto final, pero las páginas no dicen
  cómo se comprueba nada, hay cursos repetidos entre niveles y los `por_que` son plantilla. Las de B1, B2 y C1
  devolvieron HTTP 429 y no se insistió: quedan `sin dato` y su D7 (0.00) sale de solo 2 pasos. Platzi se conserva; no
  se cambió por el curso de UPenn.

## Qué cambiar después (v2.3, no hecho)

1. **Mínimo de datos para D7.** Si menos de la mitad de los pasos tiene dato, D7 debe salir `sin dato` y no entrar al
   promedio ni al ruido, en vez de 0 (freeCodeCamp J755) o de un valor apoyado en 1 a 4 pasos (JustinGuitar, Platzi).
2. **Dar al juez las prácticas ya leídas.** El tope de 8 recursos y los 403/404/JS dejan a cada instancia con datos
   distintos. Las páginas de práctica deberían leerse una vez con el navegador y entrar al paquete de evidencia.
3. **Ajuste de `apoyo`.** Un −1 entero que depende de `guiado` contra `parcial` en dos o tres celdas explica dos
   brechas de 1.00. Hace falta una definición cerrada con ejemplos de `guiado`/`parcial`/`abierto`, o un ajuste
   proporcional a la fracción de pasos guiados del último tercio.
4. **`proyecto_inicia`.** Definir cuándo empieza un proyecto integrador cuando hay proyectos por unidad (Odin: paso 2
   o paso 10).
5. **Transcribir Platzi B1–C1** cuando el sitio lo permita, y los pasos de JustinGuitar que no se abrieron.

## Limitaciones

- **p = 0.75** (proyecto real que empieza en el último tercio) se decidió conociendo los conteos v2.0 de CS50x. Con
  p = 0.5 en su lugar, CS50x sacaría 2.92 y la expectativa 2 fallaría (Odin 3.04 seguiría pasando). Serían 2 fallas.
- Nada se ajustó después de ver puntajes v2.2: ni fórmulas, ni umbrales, ni la lectura de las expectativas.
- La definición de `produce` aclara las habilidades motoras con ejemplos de guitarra: se escribió sabiendo que
  JustinGuitar había sacado D7 0 con v2.0.
- Los ajustes los aplica el script de forma mecánica; las instancias v2.1 los aplicaban a criterio (en r2, T06 recibe
  un −1 por práctica abierta en el primer tercio que su instancia v2.1 no aplicó).
- Cuando una página no dice cómo se comprueba, las instancias aceptan `comprueba = sí` de lo que la propia ruta afirma.
- Una instancia (J305, Odin) abrió 9 recursos, uno más del tope de 8.
- r2 para las expectativas 9 y 10: D7 y D8 se recalcularon con el script sobre las tablas por paso de v2.1 (una
  instancia por ruta, definiciones de v2.1), y los datos de proyecto y primer resultado se leyeron a mano de cada
  salida (`../runs/r2/judge-v2/datos.json`, con la cita). Solo T11 y T05 tienen un segundo juez v2.2.
- Subagentes de la sesión: 28 de 30 (26 del benchmark y 2 de r2). No quedó ninguno pendiente.
