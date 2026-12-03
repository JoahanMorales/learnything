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
