# Benchmark del juez · rutas públicas transcritas

Sirve para validar al juez v2 (`../RUBRIC.md` §5, `../judge-v2.md` §Benchmark). Las expectativas están en
`expectativas.md` (escritas antes de calificar) y los resultados en `resultados.md`.

Un JSON por ruta, en la forma de `RUBRIC.md` §2 hasta donde aplica:
- `tipo_benchmark`: `referencia` (10) o `control` (3: OSSU, roadmap.sh Backend, freeCodeCamp solo como lista).
- `perfil`: el alumno al que la ruta dice dirigirse; es la «solicitud» que recibe el juez.
- `pasos`: las unidades de la propia ruta, en su orden, con su objetivo, sus recursos (URL y título reales; `minutos`
  solo cuando la página oficial los da) y la práctica o proyecto que la ruta asigna en esa unidad, descrita en breve.
- `fuente`: páginas oficiales abiertas el 2026-12-03 y la sección de `docs/research/pedagogia/validated-roadmaps.md`.
- `notas`: qué no se pudo leer. Lo que no cargó o la página no dice queda en `null` o dicho en el texto; no se inventó
  ninguna unidad, proyecto ni cifra.
- `por_que` de cada recurso: lo que la ruta dice (o deja ver por su orden) sobre el lugar de esa unidad. Cuando la
  fuente no da ninguna razón (listas de cursos o de enlaces), el texto lo dice tal cual.

No llevan `log_busquedas` ni pasan por `check.py`: no son rutas generadas, y solo se califican D2, D3, D6, D7 y D8.

## Validación con el juez v2.2
Cada ruta la califican 2 instancias a ciegas; D7 y D8 los calcula `tools/walk_score.py` de la tabla por paso
(`../judge-v2.md` §Fase B). Resultados en `resultados-v2.2.md`; los de v2.0 y v2.1 siguen en `resultados.md`.

**Cómo se leen las expectativas con v2.2** (fijado antes de calificar; `expectativas.md` no cambia):
- El valor de una ruta en cada dimensión es el promedio de sus dos instancias. «D7 ≥ 3» es ≥ 3.00, «D7 ≤ 1» es ≤ 1.00.
- 3, 4 y 7 (lo que el juez dice): pasan si las dos instancias lo dicen.
- 8: falla si alguna ruta de referencia promedia más de 2 `atorado` entre sus dos instancias (se reporta también el
  máximo de una sola instancia).
- 9: sentido estricto, igual que con v2.1: las 13 rutas de r2 por debajo de CS50x y de The Odin Project en D7. Se
  reporta además cuántas quedan abajo y el promedio de r2.
- 10: T11 queda entre las 3 primeras de las 13 de r2 en D7.
- Ruido de una dimensión = promedio, sobre las 13 rutas del benchmark, de la diferencia absoluta entre sus dos
  instancias (se reporta también el máximo).
- **Validado** si falla menos de 3 expectativas y el ruido de D7 es ≤ 0.5.

## Validación con el juez v2.3
D7 graduado según lo que el juez pudo ver (`../judge-v2.md` §v2.3). Los criterios de éxito, la muestra (5 de las 13
rutas, dos jueces cada una) y cómo se leen las expectativas se fijaron antes de calificar y están en la parte 1 de
`resultados-v2.3.md`; los resultados, en la parte 2. Salidas en `judge-v2/v2.3/`. v2.3 no cumple sus criterios: falla
las expectativas 2, 9 y 10 porque no pudo ver las comprobaciones de las rutas de referencia.

## Validación con el juez v2.4
v2.3 falló porque el juez no podía ver las comprobaciones de las rutas de referencia. v2.4 (`../judge-v2.md` §v2.4)
le da evidencia que sí puede leer:
- `transcripciones-v2.4/`: las cinco rutas de referencia que nombran las expectativas sobre D7 (CS50x, The Odin
  Project, Full Stack Open y las dos de Khan Academy), retranscritas con las mismas unidades y un campo `comprobacion`
  por paso: la URL donde vive la comprobación de la unidad, qué muestra y cómo se encontró. Los JSON de esta carpeta
  (v2.0) no se tocaron.
- `../tools/check_evidence.py`: lee una vez, con un Chromium real, cada página de comprobación y guarda su texto para
  el paquete de todos los jueces de la ruta. El procedimiento está en el encabezado del script.
- `../tools/judge_pack.py`: arma el paquete de una instancia (ruta a ciegas, evidencia, comprobaciones y prompt).
- El texto de las páginas no está en el repositorio (es contenido de terceros y pesa): quedan el índice de cada
  paquete (`<código>.checks.md`: URL, estado y caracteres) y el script para volver a leerlas.

Criterios, muestra y resultados: `resultados-v2.4.md`. Salidas en `judge-v2/v2.4/`.
