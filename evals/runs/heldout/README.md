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
