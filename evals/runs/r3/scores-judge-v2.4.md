# Ronda r3 · calificada con el juez v2.4 (2026-12-04)

**r3 con v2.4 = 75.1 / 100 en 14 temas (v2.3: 77.3); 76.0 en los 13 temas que comparte con r2. D7 promedio 3.11
(v2.3: 3.11).** Ninguna ruta llega a 3.90; rango 2.71–3.79.

Antes de usar el número:
1. **El juez v2.4 no cumple sus propios criterios** (`../../benchmark/resultados-v2.4.md`): pasa ruido, «r3 sin
   techo» y «las comprobaciones de las referencias se ven» (82 %); falla 3 expectativas del benchmark (CS50x queda
   en 2.83, no en 3) y C4 (4 rutas de r3 quedan arriba de una referencia solo por crédito que el juez no vio).
2. **Las referencias y r3 no recibieron la misma evidencia.** Para las referencias se buscó la URL de cada
   comprobación; para r3 el paquete trae los recursos de la ruta y las URL escritas en su práctica, y de 147
   comprobaciones externas mostró 78 (53 %). Una ruta de r3 debajo de una referencia puede estarlo por eso.
3. **Un juez por ruta en 11 de las 14** (dos en T01, T03 y T14, las mismas de v2.3). La brecha media de puntaje
   entre dos jueces de la misma ruta fue 4.4 puntos: una diferencia de pocos puntos en una ruta sola no dice nada.
4. `scores-judge-v2.3.md` y `scores-judge-v2.2.md` quedan como están. Este archivo no los reemplaza.

## Cómo se corrió
- `../../judge-v2.md` v2.4 (commit `a11f167`, anterior a la primera calificación), `RUBRIC.md` y las rutas sin
  tocar. Antes de calificar, `tools/check_evidence.py capture` abrió una vez cada página con un navegador y
  `tools/judge_pack.py` armó el paquete de cada juez; los dos jueces de T01, T03 y T14 recibieron los mismos archivos.
- 17 instancias nuevas de `claude-sonnet-5-5`, a ciegas, con código nuevo; ninguna vio puntajes anteriores, a otro
  juez ni las notas del generador. Salidas, evidencia, índice de comprobaciones, prompt y códigos en `judge-v2.4/`
  (el texto de las páginas no está en el repo: ver desvíos en `../../benchmark/resultados-v2.4.md`).
- `python -X utf8 -I evals/tools/score_table.py evals/runs/r3/judge-v2.4/codes.json evals/runs/r3/judge-v2.4 r3 --v24`

## Puntajes por ruta

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | Jueces | D7 verificado | D7 v2.3 | ΔD7 | Puntaje v2.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 2.50 | 2.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.24 | 3.31 | 78.9 | 2 | 2.84 | 3.31 | −0.06 | 79.9 |
| T02 | 3.00 | 2.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.54 | 2.82 | 76.4 | 1 | 3.12 | 3.29 | +0.25 | 75.1 |
| T03 | 3.00 | 1.00 | 2.50 | 4.00 | 3.00 | 4.00 | 2.98 | 1.86 | 70.6 | 2 | 2.49 | 3.24 | −0.26 | 73.4 |
| T04 | 2.00 | 3.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.79 | 2.57 | 75.1 | 1 | 3.57 | 4.00 | −0.21 | 78.0 |
| T05 | 3.00 | 2.00 | 3.00 | 4.00 | 4.00 | 4.00 | 2.77 | 3.69 | 83.0 | 1 | 1.42 | 2.60 | +0.17 | 78.0 |
| T06 | 3.00 | 2.00 | 2.00 | 4.00 | 2.00 | 2.00 | 3.04 | 2.10 | 65.5 | 1 | 2.00 | 3.00 | +0.04 | 77.0 |
| T07 | 2.00 | 2.00 | 3.00 | 4.00 | 2.00 | 4.00 | 2.73 | 2.68 | 70.3 | 1 | 1.45 | 2.69 | +0.04 | 73.1 |
| T08 | 3.00 | 3.00 | 2.00 | 4.00 | 3.00 | 3.00 | 2.71 | 3.38 | 76.6 | 1 | 1.65 | 2.71 | 0.00 | 80.5 |
| T09 | 3.00 | 3.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.58 | 2.44 | 81.4 | 1 | 3.17 | 3.08 | +0.50 | 83.2 |
| T10 | 3.00 | 2.00 | 2.00 | 3.00 | 3.00 | 4.00 | 2.81 | 2.50 | 69.9 | 1 | 1.62 | 3.06 | −0.25 | 72.4 |
| T11 | 3.00 | 2.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.30 | 3.40 | 77.6 | 1 | 3.00 | 3.10 | +0.20 | 80.4 |
| T12 | 3.00 | 3.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.23 | 2.91 | 81.8 | 1 | 2.62 | 3.19 | +0.04 | 86.2 |
| T13 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 4.00 | 3.03 | 3.50 | 80.7 | 1 | 2.35 | 3.40 | −0.38 | 80.0 |
| T14 | 2.00 | 2.00 | 2.50 | 3.50 | 2.50 | 2.50 | 2.74 | 2.35 | 63.5 | 2 | 1.71 | 2.91 | −0.16 | 65.6 |
| **Promedio (14)** | 2.75 | 2.21 | 2.71 | 3.68 | 2.89 | 3.68 | **3.11** | 2.82 | **75.1** | | 2.36 | 3.11 | −0.01 | 77.3 |

D7 verificado: la misma fórmula contando solo comprobaciones `sí` y `abierta`, y `persona` como `sin destinatario`.
El promedio de D7 no cambió (3.113 → 3.107). Los 2.2 puntos que baja el total vienen de D8 (3.21 → 2.82), D2
(2.50 → 2.21) y D3 (2.93 → 2.71), dimensiones que v2.4 no cambió: son jueces nuevos sobre las mismas rutas.

## D7: distribución

| | v2.2.1 | v2.3 | v2.4 |
|---|---|---|---|
| Promedio | 3.81 | 3.11 | 3.11 |
| Desviación estándar (poblacional) | — | 0.34 | 0.34 |
| Mínimo – máximo | — | 2.60 – 4.00 | 2.71 – 3.79 |
| Rutas con D7 ≥ 3.90 | 7 | 1 | 0 |
| D7 verificado promedio | — | 2.42 | 2.36 |

Orden v2.4: T04 3.79 · T09 3.58 · T02 3.54 · T11 3.30 · T01 3.24 · T12 3.23 · T06 3.04 · T13 3.03 · T03 2.98 ·
T10 2.81 · T05 2.77 · T14 2.74 · T07 2.73 · T08 2.71.

Contra las referencias con v2.4 (Full Stack Open 3.85, The Odin Project 3.12, CS50x 2.83, Khan 2.81 y 2.06):
ninguna ruta de r3 llega a Full Stack Open; 6 quedan arriba de Odin (T04, T09, T02, T11, T01, T12) y 9 arriba de
CS50x (esas y T06, T13, T03). En D7 verificado (Odin 2.65, CS50x 2.60), T03, T06 y T13 quedan debajo de CS50x y T12
debajo de Odin: son las 4 fallas de C4. Con v2.3 las 14 quedaban arriba de las cinco referencias.

## Qué vio el juez en `comprueba` (17 salidas, 319 pasos con dato)
`sí` 136, `abierta` 78, `declarada` 56, `débil` 36, `sin abrir` 13. De las 147 comprobaciones que dependen de algo
externo, el paquete mostró 78 (53 %).

## Qué rutas se movieron más y por qué (razones de los jueces en `judge-v2.4/`)
- **T09 (+0.50):** el juez tomó el proyecto como `público` (foro de Open Source Design; lo abrió en vivo y lo dejó
  «con reservas»: el foro existe pero no mostró una categoría de crítica). En v2.3 fue `persona`. 13 de 18
  comprobaciones son `sí`, escritas en la práctica.
- **T13 (−0.38):** 6 `sin abrir`: los ejercicios de OpenStax están en el paquete, la página de Soluciones de cada
  capítulo no.
- **T03 (−0.26):** dos pasos `atorado` en los dos jueces (16: SSH desde Actions; 21: la guía de kind ya no dice lo
  que la práctica manda), 4 a 5 `declarada` (Docker Scout, matriz de Microsoft Learn, evaluación AZ-900).
- **T10 (−0.25):** 5 de 8 comprobaciones dependen del minuto de un video; la página de YouTube no trae el contenido.
- **T02 (+0.25):** 7 `abierta` (AprendeSQL se lee); proyecto `público` (repositorio de GitHub).
- **T04 (−0.21):** el paso 7 (Wikimedia Commons) `declarada`: el paquete trae la página de bienvenida, no el
  asistente de subida.
- **T11 (+0.20):** 11 de 12 comprobaciones externas `abierta`; proyecto `público` (cuaderno de Kaggle). La ficha del
  INEGI trae la frase «El archivo que estás buscando no existe».
- **T07 (+0.04):** 9 `declarada`: la clave de OpenStax es un enlace del menú y las figuras citadas son imágenes.
- **T01 (−0.06):** la guía en PDF de la UNAM perdió los símbolos de las fórmulas al pasar a texto; un juez dejó 7
  `declarada` por eso y el otro las dio por vistas.

## Ruido (T01, T03, T14)

| Tema | ΔD1 | ΔD2 | ΔD3 | ΔD4 | ΔD5 | ΔD6 | ΔD7 | ΔD8 | ΔPuntaje | ΔD7 v2.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.13 | 0.56 | 5.3 | 0.08 |
| T03 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 | 3.0 | 0.30 |
| T14 | 0.00 | 0.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.21 | 0.15 | 4.9 | 0.58 |
| **Media** | 0.33 | 0.00 | 0.67 | 0.33 | 0.33 | 0.33 | **0.11** | 0.29 | 4.4 | 0.32 |

Los dos jueces de cada par coincidieron en el proyecto integrador, su destino y su paso de inicio en los tres pares.

## Páginas del paquete (479 filas en las 14 rutas)

| Qué | Cuántas | Dónde |
|---|---|---|
| No leídas, páginas reales | 3 | T02: PDF de respuestas de la Universidad Veracruzana (no es un PDF legible). T03: registro de Terraform (`azurerm`, el navegador no terminó en 120 s). T11: `d2l.ai/…/mlp-implementation.html` (0 caracteres) |
| No leídas que no son páginas | 16 | T03: `http://IP-DE-LA-VM`, `http://localhost:3001`, `http://portada`… texto de comandos que la regla de «toda URL escrita en la práctica» tomó como URL |
| Marcadas `leída` que eran un aviso de bloqueo | 7 | T06: 6 páginas de CONDUSEF (`webappsos.condusef.gob.mx`: «Web Page Blocked!»). T03: `datos.gob.mx` («Access Denied»). Los jueces no dieron crédito. La herramienta ya las marca `no leída` (corregido después de calificar) |
| Leídas | 453 | |

Páginas leídas que no mostraron lo que la práctica cita (lo que los jueces escribieron): todas las de YouTube
(título, descripción y capítulos, sin transcripción); portadas de curso de Coursera, Kaggle Learn, Google y
freeCodeCamp sin la página del ejercicio; OpenStax sin la página de Soluciones; índices de Bandit y Natas sin
páginas de nivel; `github.com/TU-USUARIO/…` (marcador de posición, 404); la vista previa de Hack The Box (pide
registro); Cursa y netacad (la ruta no da una URL que entre al paquete).

## Costo
19.81 USD por las 17 instancias (`tools/gen_stats.py`), 1.17 por juez (v2.3: 0.95); entre 191 y 931 segundos
activos. Aperturas en vivo: 10 entre las 17 (tope 4 cada una).

## Qué no dice esta calificación
- No dice que r3 sea peor que con v2.3: el promedio de D7 es el mismo y el total baja por D2, D3 y D8 con jueces
  nuevos, dentro del ruido de un juez por ruta.
- No dice cuánto del D7 de r3 es real: 47 % de sus comprobaciones externas no se pudieron ver con este paquete.
- No compara r3 con r2: de r2 solo hay 3 rutas con v2.4 (`../r2/scores-judge-v2.4.md`).
