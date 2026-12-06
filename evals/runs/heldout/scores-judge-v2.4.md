# Prueba final (T15–T20) · juez v2.4

**Sin puntajes todavía.** Este archivo se subió con el plan de calificación antes de lanzar el primer juez.

## Plan de calificación (fijado antes de calificar)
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
