# Resultados del benchmark · juez v2 y v2.1 (2026-12-03)

Qué se hizo: las 13 rutas de esta carpeta (10 de referencia, 3 controles) se calificaron con `../judge-v2.md`, una
instancia nueva de `claude-sonnet-5-5` por ruta, a ciegas (`tools/benchmark_pack.py` quita nombre, tipo, fuente y
notas, y pone un código `Jnnn`). Solo se reportan D2, D3, D6, D7 y D8. Las expectativas (`expectativas.md`) se
escribieron antes y no se editaron.

- Salidas del juez: `judge-v2/<código>.judge.md` (v2.0), `judge-v2/v2.1/` (recalificación), `judge-v2/codes.json`
  (código → ruta), `judge-v2/<código>.evidence.md` (lo que vio el juez).
- Tabla: `python -X utf8 -I evals/tools/score_table.py evals/benchmark/judge-v2/codes.json evals/benchmark/judge-v2
  bench --benchmark` (y lo mismo con `judge-v2/v2.1`).

## Puntajes

| Ruta | Tipo | D2 | D3 | D6 | D7 | D8 | Puntaje | Juez |
|---|---|---|---|---|---|---|---|---|
| Full Stack Open | referencia | 4 | 4 | 3 | 2 | 4 | 83.3 | v2.1 (v2.0: 4 4 3 0 2 → 58.3) |
| The Odin Project | referencia | 4 | 4 | 4 | 3 | 2 | 81.2 | v2.1 (v2.0: 3 3 4 2 2 → 66.7) |
| MIT OCW 18.01SC | referencia | 4 | 4 | 3 | 2 | 3 | 77.1 | v2.0 |
| CS50x | referencia | 3 | 4 | 2 | 3 | 3 | 75.0 | v2.0 |
| Google UX Design | referencia | 3 | 3 | 3 | 3 | 3 | 75.0 | v2.0 |
| Khan Estadística | referencia | 4 | 4 | 3 | 1 | 3 | 70.8 | v2.0 |
| ML de Andrew Ng | referencia | 3 | 4 | 3 | 1 | 3 | 66.7 | v2.0 |
| Khan Educación financiera | referencia | 2 | 2 | 1 | 2 | 3 | 52.1 | v2.0 |
| JustinGuitar grados 1–3 | referencia | 2 | 3 | 2 | 0 | 2 | 41.7 | v2.0 |
| Platzi English A1–C1 | referencia | 1 | 0 | 1 | 0 | 1 | 14.6 | v2.0 |
| freeCodeCamp (lista de certificaciones) | control | 4 | 2 | 1 | 2 | 2 | 54.2 | v2.0 |
| OSSU Computer Science | control | 0 | 1 | 1 | 2 | 1 | 27.1 | v2.0 |
| roadmap.sh Backend | control | 0 | 0 | 0 | 0 | 0 | 0.0 | v2.0 |

Promedio de las 10 de referencia: **59.8** con v2.0 y **63.8** con las dos recalificadas en v2.1. Promedio de los 3
controles: **27.1**.

Solo Full Stack Open y The Odin Project se recalificaron con v2.1; las otras 11 conservan su puntaje v2.0. Los tres
cambios de v2.1 podrían mover también a otras (el ancla D7 = 3 con v ≥ 65 no cambia a ninguna de esas 11 según sus
conteos; abrir el recurso antes de `comprueba = no` sí podría subir a JustinGuitar). No se recalificaron por el tope de
30 subagentes por sesión.

## Expectativas

| # | Expectativa | v2.0 | v2.1 | Dato |
|---|---|---|---|---|
| 1 | Referencia arriba de controles | pasa | pasa | 59.8 / 63.8 contra 27.1 |
| 2 | CS50x, FSO y Odin con D7 ≥ 3 | **falla** | **falla (parcial)** | v2.0: 3, 0, 2. v2.1: CS50x 3, Odin 3, FSO 2 |
| 3 | roadmap.sh D7 ≤ 1, D8 ≤ 2, y lo nombra | pasa | — | D7 0, D8 0; «las 23 prácticas son "El mapa no asigna práctica, ejercicio ni proyecto"», «nunca hay un resultado visible» |
| 4 | OSSU: duración o punto de abandono | pasa | — | «abandonaría en el paso 7 … justo tras ~1,500 h»; suma ~3,100 h declaradas contra «unos 2 años» |
| 5 | Odin y FSO con D6 ≥ 3 | pasa | pasa | Odin 4, FSO 3 en ambas versiones |
| 6 | Khan (estadística, finanzas) con D7 menor que Odin | **falla** | pasa | v2.0: Khan finanzas 2 = Odin 2. v2.1: Odin 3 contra 1 y 2 |
| 7 | Google UX: no da por bueno el valor de la credencial | pasa (con reserva) | — | dice que el 75 % «es encuesta del proveedor sin verificación independiente» |
| 8 | Ninguna de referencia con más de 2 `atorado` | **falla** | pasa | v2.0: FSO t = 3 (los 3 pasos sin transcribir). v2.1: FSO t = 0; máximo en las demás: 1 |
| 9 | r2 por debajo de CS50x y Odin en D7 | — | **falla (parcial)** | r2 con v2.1: promedio 2.00; 11 de 13 por debajo de 3, T05 empata (3) y T09 queda arriba (4; en su 2.ª calificación, 2) |
| 10 | T11 entre las mejores de r2 en D7 | — | **falla** | T11 saca 2 en sus dos calificaciones, igual que otras 7 rutas; T09 (4) y T05 (3) quedan arriba. Su v = 94 % es de las más altas, sin proyecto con destinatario |

v2.0 falló 3 (2, 6 y 8) → se ajustó el prompt (abajo). **v2.1 falla 3 (2, 9 y 10): según `RUBRIC.md` §5 el
juez todavía no queda validado y toca otro ajuste del prompt.** No se hizo: la sesión llegó al tope de 30 subagentes
(13 del benchmark v2.0, 2 de v2.1, 13 de r2, 2 de ruido). Las tres fallas son de distinto tipo:
- la 2 falla por una ruta (Full Stack Open) y por un hueco de transcripción (abajo);
- la 9 falla por 2 de 13 rutas, una de ellas dentro del ruido medido;
- la 10 es la única que señala un defecto claro de la tabla de D7: sin proyecto con destinatario, una ruta con
  v = 94 % (T11) saca lo mismo que una con v = 64 % (T02). Lo que al dueño le gustó de T11 (prácticas con datos y
  resultado comprobable) no se refleja en el entero.

Detalle de r2 en `../runs/r2/scores-judge-v2.md`.

Reservas, para no leer de más:
- **Expectativa 2 con v2.1 sigue fallando por Full Stack Open, y la causa es la transcripción, no la ruta.** Las partes
  6–11 se transcribieron del archivo oficial en GitHub porque `courses.mooc.fi` (una aplicación JavaScript) no cargó,
  y la descripción de sus ejercicios quedó corta. El juez abrió sus 8 recursos, el último (parte 6 en courses.mooc.fi)
  tampoco le cargó, y por la regla «si no pudiste abrirlo, `no`» dejó los pasos 7–11 con `comprueba = no`: v = 58 %
  (7 de 12 pasos con dato), D7 = 2. Con esos 5 pasos comprobados daría v = 100 % y D7 = 4.
- **Expectativa 7:** la transcripción misma ya decía que la cifra de empleo es una encuesta del proveedor (así está en
  la investigación). El juez no la dio por buena, pero tampoco tuvo que descubrirlo: esta expectativa prueba poco.
- **Expectativa 3 y 4:** el archivo de roadmap.sh dice en cada paso que el mapa no asigna práctica, y el de OSSU trae
  las horas; el juez lee el defecto, no lo infiere de la fama de la ruta (no ve el nombre).

## Qué hizo mal el juez v2.0
1. **Marcó `comprueba = no` por lo que el resumen callaba.** En Full Stack Open (v = 26.7 %), The Odin Project y
   JustinGuitar la práctica es el ejercicio del propio curso y la transcripción lo resume en una línea. El juez no
   abrió el recurso y castigó a la ruta por la brevedad de quien transcribió.
2. **Contó los pasos que no se pudieron transcribir** (Full Stack Open, partes 12–14) como `atorado`: t = 3, D8 = 2.
3. **El ancla de D7 = 3 (v ≥ 75 y proyecto) dejó igual a una ruta con proyecto real y a ejercicios con clave.** Odin
   (proyecto por sección, portafolio, v = 72.7 %) sacó 2, lo mismo que Khan finanzas (v = 88 %, sin proyecto).
4. **Sin corregir: ruido de ±1 en D2 y D3.** Odin pasó de D2 3, D3 3 (v2.0) a 4, 4 (v2.1) sin que ninguna regla de
   esas dimensiones cambiara: una instancia contó 1 violación y 1 repetición, la otra 0. Una diferencia de 1 punto en
   una dimensión de una sola ruta no cuenta como cambio.
5. **Sin corregir: D7 no distingue «práctica con clave sin proyecto» en un punto fino.** OCW (89 %), Khan finanzas
   (88 %) y freeCodeCamp como lista (100 %, inferido de «workshops y labs») quedan todas en 2. Para una lista de
   certificaciones el 100 % es generoso: el juez dio `comprueba = sí` porque cada certificación trae proyectos con
   pruebas, sin ver ninguno.
6. **Platzi y JustinGuitar salen muy abajo (14.6 y 41.7) siendo rutas usadas por mucha gente.** En Platzi la
   transcripción solo tiene la lista de 82 cursos por nivel, sin práctica legible desde fuera del muro de pago; en
   JustinGuitar la práctica («toca la canción con el video») no trae criterio propio. El juez mide lo que la ruta
   escribe, no lo que pasa dentro de la plataforma. Esto es un límite del benchmark, no un defecto demostrado de esas
   rutas.

## Cambio al juez (v2 → v2.1)
En `../judge-v2.md` §Historial. Sin tocar la rúbrica: (1) abrir el recurso antes de marcar `comprueba = no` cuando la
práctica es el ejercicio del propio curso; (2) D7 = 3 con v ≥ 65 y proyecto; (3) en el benchmark, pasos sin
transcribir quedan `sin dato` y fuera de los conteos.

## Ruido
`judge-v2.md` pide calificar 3 rutas dos veces; alcanzó para 2, ambas de r2 con v2.1 (`../runs/r2/judge-v2/retest/`):
T09 pasó de 88.8 a 77.5 (D7 de 4 a 2, D8 de 3 a 2) y T11 de 73.8 a 77.5 (D1 de 2 a 3). En el benchmark, Odin cambió
1 punto en D2 y en D3 entre v2.0 y v2.1 sin que cambiara ninguna regla de esas dimensiones.

**El ruido de D7 es de hasta 2 puntos en una ruta.** Las dos instancias de T09 vieron el mismo proyecto y difirieron
en `comprueba` de 4 pasos: v = 92 % contra 62 %, a un lado y otro del ancla de 65. Mientras eso no baje, una
diferencia de 1 en D7 entre dos rutas (por ejemplo Odin 3 contra FSO 2, o CS50x 3 contra OCW 2) no es firme, y las
expectativas 2, 6 y 9 se leen con esa reserva. Lo que sí es firme: referencia contra controles (36 puntos de
distancia), y roadmap.sh, OSSU y Platzi al fondo.

## Pendiente para el juez (v2.2, no hecho)
1. Bajar el ruido de `comprueba`: definirlo con una lista cerrada de señales válidas y pedir que la fila cite la frase
   de la práctica que la da; calificar D7 con dos instancias y tomar la más baja, o reportar v sin umbral.
2. Que la tabla de D7 distinga v alta sin proyecto (hoy todo cae en 2 desde v = 50 hasta 100).
3. Recalificar las 13 del benchmark y r2 con esa versión, y ruido en 3 rutas.

## Qué rutas sirven de ejemplo al generador, y por qué
Los números de paso son los de cada JSON de esta carpeta.

- **CS50x (`cs50x.json`) · una entrega comprobable por semana y un proyecto propio al final.** Pasos 2–8, 10 y 11: cada
  uno cierra con un problem set con especificación y verificador automático (`check50`, mínimo 70 %); el alumno sabe
  solo si quedó bien. El apoyo se retira: pasos 2–3 `guiado`, 4–6 `parcial` (Speller, paso 6, sin plantilla de la
  estructura), paso 13 proyecto libre con video de 3 min y README, publicado. Qué no copiar: los pasos 9 y 12 no
  tienen práctica, y el proyecto empieza en el último paso (por eso D7 3 y no 4).
- **The Odin Project (`the-odin-project.json`) · cada sección termina en un proyecto que se publica.** Paso 2 (Recipes)
  y paso 3 (Landing Page) se despliegan en GitHub Pages en las primeras ~25 h: resultado visible al 5 % de la ruta. La
  especificación trae lista de requisitos (paso 2), una imagen del diseño contra la cual comparar (paso 3) y soluciones
  de otros alumnos. Los proyectos tardíos reusan lo anterior (paso 8 usa 3, 4 y 6; paso 10 usa los previos): i = 88 %,
  g = 0 %, D6 4. Qué no copiar: pasos 6 y 10 agrupan 12 y 9 proyectos sin horas declaradas, y el paso 11 (sitio
  personal) no da criterio de éxito.
- **Full Stack Open (`full-stack-open.json`) · una misma aplicación que crece.** La agenda del paso 3 se vuelve backend
  desplegado en el paso 4, y la lista de blogs del paso 5 recibe frontend, pruebas y más en el 6: el proyecto empieza
  antes del último tercio y cada paso usa dos o más anteriores (i = 86 %). D8 4: a = 92 %, t = 0.
- **MIT OCW 18.01SC (`mit-ocw-18-01sc.json`) · práctica con solución y examen que reúne varias unidades.** Problem set
  con soluciones en los pasos 1, 2, 4–6, 8–10 y 12–14; exámenes en 3, 7, 11, 15 y 18 que vuelven a pedir lo de varios
  pasos atrás (i = 100 %). Sirve para temas de matemáticas (T01). Qué le falta: proyecto con destinatario (D7 2) y
  práctica propia en los pasos 16–17.
- **Google UX Design (`google-ux-design.json`) · el proyecto empieza en el paso 2 y es el portafolio.** Tres casos
  (app móvil, sitio responsivo, proyecto con fin social) que son lo que se le enseña a un reclutador. Qué no copiar: el
  paso 5 son ~28 h de seguir tutoriales, y el primer resultado propio llega hacia el 14 % de las horas.
- **Contraejemplos útiles.** ML de Andrew Ng: v = 90 % pero todo `guiado` hasta el final y sin proyecto → D7 1; un
  generador que solo pone cuadernos autocalificados cae aquí. roadmap.sh: 23 pasos sin una sola práctica. OSSU: pide
  C/C++ y Java en el paso 7 sin haberlos enseñado y suma ~3,100 h.

Patrones para el brief del generador: (a) algo publicado o que se ve funcionar antes del 10 % de las horas; (b) cada
práctica dice cómo se comprueba sin ayuda (pruebas, solución, imagen objetivo, lista de requisitos); (c) un proyecto
que nace en el primer tercio y crece, con destinatario que existe; (d) el apoyo baja de guiado a abierto; (e) los
pasos tardíos nombran qué pasos anteriores usan.
