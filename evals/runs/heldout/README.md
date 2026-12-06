# Prueba final · temas T15–T20 (2026-12-05)

Medición única con los seis temas reservados de `../../topics.md`. No es una ronda de mejora: el playbook (v4, reglas
1–56), el juez (v2.4), `RUBRIC.md`, las referencias y las herramientas quedan como están. Nada se ajusta después de ver
estos puntajes. Aprobada por el dueño el 2026-12-05.

## Plan (fijado en este commit, antes de lanzar el primer generador)

### Generación
- Brief: `generator-brief.md`, el de r4 con solo la lista de temas, la carpeta de salida, la carpeta del auto-chequeo,
  la etiqueta `generador` y la fecha cambiadas. El prompt de cada tema es el de r4: la ruta del brief, las carpetas, la
  fila del tema copiada de `topics.md` y su subcarpeta de archivos temporales.
- Un subagente nuevo de `claude-sonnet-5-5` por tema, 3 a la vez, como en r4.
- **Sin regenerar para mejorar.** Una ruta se vuelve a generar solo si no es JSON válido o no cumple el esquema, y se
  anota. Una ruta que no pasa una compuerta (G1–G7) después de lo que su propio generador corrigió se queda así y se
  reporta.
- Por ruta al terminar, lo mismo que en r4: `check.py`, `tools/r4_fields.py`, `tools/audit_provenance.py` y
  `tools/audit_checks.py` contra la transcripción; costo con `tools/gen_stats.py` y `tools/advisor_cost.py`.
- **T16** pide como entrada «📷 fotos de una clase» y ese material no existe (`evals/inputs/` no está en el repo), y
  `../../syllabi.md` no fija un temario para T16. Se preguntó antes de lanzarla y la sesión que coordina el método (no
  el dueño directamente) decidió seguir el precedente de r1 con T02 y T07: fijar el programa oficial público de un
  curso de electromagnetismo de una universidad pública mexicana, el primero que cargue y liste sus unidades, sin
  comparar candidatos. Quedó en `syllabi.md` de esta carpeta (UNAM, ENES Juriquilla), subido antes de lanzar el
  generador de T16; el mismo texto va al generador y al juez. **Desvío:** el temario lo eligió esta sesión y la
  entrada por fotos reales no se prueba. El prompt de T16 agrega la línea del temario fijado, como en r4 con T01.

### Calificación
- Juez v2.4 con el procedimiento de `../r4/scores-judge-v2.4.md`: una captura de páginas con
  `tools/check_evidence.py capture` en un almacén nuevo, paquetes con `tools/judge_pack.py` (misma regla de páginas),
  instancias nuevas de `claude-sonnet-5-5` a ciegas, tres a la vez, `walk_score.py` y `score_table.py --v24`.
- Jueces por ruta como en r4: uno por ruta, y un segundo juez en la misma proporción (3 de 14 en r4 → **1 de 6**),
  elegido con `random.Random(2026120501).sample(["heldout/T15", …, "heldout/T20"], 1)`. La semilla se escribe aquí
  antes de ver el sorteo. En esa ruta el puntaje es el promedio de los dos jueces por dimensión. Códigos nuevos y
  orden de lanzamiento barajado con la misma semilla, el segundo juez al final.
- Si un primer juez no entrega una salida que el calificador lea, se relanza una vez usando el lugar del segundo
  juez si todavía no se lanzó, y se anota; si no, la ruta se reporta como no calificada.
- Un juez no ve las notas del generador, otros puntajes ni a otro juez (`judge_evidence.py` quita `generador`,
  `notas`, `costo_generacion` y `log_busquedas`).

### Cómo se compara con r4, r3 y r2 (regla fijada aquí)
Los temas son distintos de T01–T14, así que no hay diferencias por tema: se comparan promedios de grupos distintos.
Con g = 4.4 puntos (brecha media entre dos juicios de la misma ruta, los 9 pares de `../r4/scores-judge-v2.4.md`;
0.28 en D7), n = 6 y d = promedio de la prueba final − promedio de la otra ronda:
- **Piso de ruido:** 2.5 × g / √6 = 4.5 puntos (0.29 en D7). Es la misma fórmula de r4 con n = 6.
- **Variación entre temas:** 2 × √(s_h² / 6 + s_r² / n_r), con s_h y s_r las desviaciones estándar de los puntajes por
  ruta de la prueba final y de la otra ronda. Es la versión para grupos no pareados de la «consistencia entre temas».
- «La prueba final se distingue de la ronda X» solo si |d| supera **las dos**. Si no, se escribe «no se distingue
  de X con 6 temas». No distinguirse no prueba que sean iguales: con 6 temas solo se vería una diferencia grande.
- Se reportan además: D1–D8 por ruta, D7 verificado, D7 sin el crédito de las páginas de `chequeo` (la misma cota por
  script de r4), horas declaradas contra horas estimadas por el juez, y D7 contra las cinco referencias.

### Límites conocidos antes de empezar
- Un solo montaje de juez (v2.4, `claude-sonnet-5-5`), no validado formalmente y que no cumple sus propios criterios
  (`../../benchmark/resultados-v2.4.md`); un juez por ruta en 5 de 6.
- Seis temas. Nadie recorre las rutas: no mide aprendizaje.
- Las rondas r2, r3 y r4 se calificaron en otras corridas (otros jueces, otra captura).

## Resultados de la generación (2026-12-05 y madrugada del 2026-12-06)

**6 de 6 rutas generadas; las 6 pasan G1–G7, la auditoría de procedencia de recursos y la de páginas de comprobación.
0 rutas regeneradas.** Aquí no hay puntajes: están en `scores-judge-v2.4.md`. Lo de abajo son hechos contados por
script y lo que cada generador reportó.

- Brief y plan: commit `0a0a026`, subido antes del primer generador. Temario de T16: commit `ea456ee`, subido antes
  de lanzar su generador. Un subagente de `claude-sonnet-5-5` por tema, 3 a la vez, 6 lanzados.
- `python evals/check.py evals/runs/heldout` → `ALL PASS: 6 route(s)`.
- `tools/audit_provenance.py` contra la transcripción: 6/6, 44/44, 20/20, 22/22, 11/11, 17/17 (T15 a T20).
- `tools/audit_checks.py`: 4/4, 63/63, 16/16, 16/16, 17/17, 17/17; páginas de comprobación distintas, todas abiertas
  en la transcripción: 2, 14, 5, 5, 4, 8 (38).
- `tools/r4_fields.py`: `OK` en las 6, con aviso de estudio en el piso de 25 % en T15.

| Tema | Pasos | Recursos | Horas (pedidas) | % de lo pedido | Estudio | Pasos con página de comprobación abierta y citada | Tipos de comprobación | Proyecto | Empieza | Costo de la ruta USD |
|---|---|---|---|---|---|---|---|---|---|---|
| T15 Contabilidad | 5 | 6 | 16.49 (18) | 92 % | 25 % | 2 | autocontenida 2 · respuestas 1 · dato_conocido 1 · persona 1 | carpeta de 6 hojas con las cuentas de un negocio, **privado** (ventas y deudas reales) | paso 1 | 0 |
| T16 Electromagnetismo | 21 | 44 | 56.03 (60) | 93 % | 32 % | 18 | respuestas 17 · autocontenida 3 · publicacion 1 | problemario resuelto en un repositorio de GitHub | paso 2 | 0 |
| T17 Piano | 11 | 20 | 28.97 (32) | 91 % | 25 % | 5 | autocontenida 5 · autocalificador 3 · publicacion 2 · persona 1 | lista de YouTube con 4 videos y una presentación en vivo | paso 3 | 0 |
| T18 Kubernetes | 12 | 22 | 34.4 (36) | 96 % | 25 % | 5 | autocontenida 7 · laboratorio 3 · publicacion 2 | repositorio de GitHub con manifiestos, Kustomize y un flujo de Actions | paso 3 | 0 |
| T19 Redacción y tesis | 8 | 11 | 22.01 (24) | 92 % | 26 % | 3 | autocontenida 3 · publicacion 2 · persona 2 · respuestas 1 | protocolo de titulación en un registro de Zenodo | paso 1 | 0 |
| T20 Hiragana y katakana | 9 | 17 | 11.83 (12) | 99 % | 27 % | 7 | autocalificador 3 · autocontenida 2 · respuestas 2 · publicacion 2 | repositorio de GitHub con fotos de hojas escritas a mano | paso 2 | 0 |
| **Total** | **66** | **120** | | | | **40** | autocontenida 22 · respuestas 21 · publicacion 9 · autocalificador 6 · persona 4 · laboratorio 3 · dato_conocido 1 | 5 públicos, 1 privado | | |

- Las seis declaran entre 91 y 99 % de las horas pedidas (r4: 92–99 %). Ninguna credencial entró en ninguna ruta.
- 40 de 66 pasos citan una página de comprobación abierta por el generador (r4: 95 de 180).
- T16: `mapa_temario` cubre las 27 líneas del temario fijado; `temario_fuente` es su URL.

### Costo de generación (medido de las transcripciones)
`tools/gen_stats.py` (Sonnet 5.5) y `tools/advisor_cost.py` (llamadas al asesor Opus dentro del subagente).

| Tema | WebSearch | WebFetch | Tokens (M) | Min activos | Sonnet USD | Asesor (llamadas) | Asesor USD | Total USD |
|---|---|---|---|---|---|---|---|---|
| T15 | 24 | 10 | 28.1 | 42 | 6.64 | 1 | 1.20 | 7.84 |
| T16 | 31 | 26 | 41.1 | 61 | 8.76 | 2 | 3.10 | 11.86 |
| T17 | 25 | 10 | 18.2 | 35 | 4.14 | 2 | 2.83 | 6.97 |
| T18 | 32 | 27 | 18.5 | 44 | 5.05 | 2 | 1.53 | 6.58 |
| T19 | 24 | 41 | 33.6 | 51 | 7.36 | 2 | 2.38 | 9.74 |
| T20 | 58 | 57 | 35.5 | 58 | 8.04 | 1 | 1.29 | 9.33 |
| **Total** | | | | | **39.99** | | **12.33** | **52.32** |

**8.72 USD por ruta con el asesor** (6.67 solo Sonnet); r4: 7.87. No incluye al orquestador (esta sesión), que no se
midió. La columna WebFetch no cuenta las lecturas con curl ni con el navegador.

### Lo que no se pudo verificar (según cada generador)
- **Ningún generador vio un video.** Los tramos y lo que cada video enseña salen de títulos, descripciones y capítulos.
- **Cifras esperadas calculadas por el generador y no cotejadas con una fuente:** T15 (pasos 1 y 3, Python), T16
  (unos 50 valores recalculados; 5 claves de OpenStax que no coincidían se dejaron fuera), T17 (aritmética de tempo),
  T18 (base64, SHA1 y `kubectl kustomize`; **el clúster nunca se ejecutó**: los estados descritos son comportamiento
  estándar no visto ese día).
- **Fuentes que no cargaron o se cambiaron:** T15, la guía del SAT falló G2 y el generador la cambió por una de
  Prodecon de 2023 (no se sabe si la tabla de RESICO sigue igual); la página oficial de «Capacítate para el empleo»
  no cargó. T19, las partes de Zenodo en español: ningún recurso en español enseña a crear la cuenta. T20, las claves
  de JOSHU son imágenes y los cuestionarios de katakana del MIT dan 404.
- **Que el sitio acepte la entrega:** que una cuenta nueva de YouTube suba el mismo día (T17), que un registro nuevo de
  Zenodo se vea el mismo día (T19).
- **Autoridad según el auto-chequeo sobre 15 %:** T15 (50 %: unctad.org y nafin.com no reconocidos) y T19 (36 %: tres
  universidades no reconocidas; un video de 980 vistas sí está bajo umbral). Un autor sobre 40 %, declarado como base:
  T16 OpenStax 73 %, T17 un canal 80 %, T18 kubernetes.io 77 %.
- **Nivel:** T16 usa derivadas parciales en los pasos 18 y 19, por encima de «cálculo integral» (lo dijo su generador).
- **Fuentes viejas con razón escrita:** T15 (2004 y 2018), T16 (videos de 2014 y 2017), T17 (2018–2020).

### Desviaciones
- **T16:** temario elegido por esta sesión (`syllabi.md`); la entrada por fotos reales no se probó. La decisión de
  fijar un temario público la tomó la sesión que coordina el método, no el dueño directamente.
- **T18:** su generador quedó detenido unas 2.7 h en un aviso de permiso de la aplicación (pedía ejecutar
  `kubectl version --client`, `kubectl config get-contexts` y `docker info`). No se rodeó ni se relanzó: el dueño
  contestó el aviso y el mismo generador terminó. Por eso T18 se generó y se calificó después de las otras cinco.
- **T15 y T20:** el propio generador cambió un recurso que falló G2 antes de entregar (como permite el brief).
- **Regla 18:** T16 tiene 17 pasos con 2 o 3 recursos y T17 un paso con 3 videos, como en r4.
- El encabezado del brief dice que ninguno de los seis temas tiene temario fijado en `../../syllabi.md`; es cierto de
  ese archivo, pero T16 sí recibió uno (el de esta carpeta), decidido después de congelar el brief.
