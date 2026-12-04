# Ronda r4 · generación (2026-12-04)

**14 de 14 rutas generadas (T01–T14); las 14 pasan G1–G7, la auditoría de procedencia de recursos y la de páginas de
comprobación. 0 reintentos.** Esta carpeta **no tiene puntajes**: calificar r4 es una sesión aparte. Lo de abajo son
hechos contados por script y lo que cada generador reportó; nada es una calificación.

- Playbook: v4 (`../../PLAYBOOK.md`, reglas 43–56, commit `2b380a2`). Brief: `generator-brief.md`, congelado y subido
  en el commit `8159b44` antes de lanzar el primer generador; el mismo texto para los 14 temas. Cada prompt agregó
  solo la fila del tema, la ruta del temario fijado (T01, T02, T07, T13) y su subcarpeta de archivos temporales.
- Generador: un subagente nuevo de `claude-sonnet-5-5` por tema, 3 a la vez, 14 lanzados. Ningún generador fue
  detenido por un clasificador de seguridad.
- Herramientas nuevas (no califican): `../../tools/r4_fields.py` revisa la forma de los campos de v4;
  `../../tools/audit_checks.py` audita en la transcripción la procedencia de las páginas de comprobación.

## Compuertas y auditorías (por script)
- `python evals/check.py evals/runs/r4` → `ALL PASS: 14 route(s)`.
- `tools/audit_provenance.py` contra la transcripción de cada generador: todas las URL de recursos están en
  resultados de WebSearch o WebFetch (41/41, 25/25, 42/42, 7/7, 21/21, 11/11, 20/20, 23/23, 23/23, 9/9, 46/46,
  13/13, 32/32, 21/21).
- `tools/audit_checks.py`: todas las URL de `chequeo`, las escritas en las prácticas y las de `proyecto.destino`
  están en resultados de WebSearch o WebFetch o fueron abiertas con WebFetch (44/44, 16/16, 26/26, 8/8, 26/26, 2/2,
  25/25, 16/16, 18/18, 24/24, 34/34, 12/12, 41/41, 35/35).
- `tools/r4_fields.py`: `OK` en las 14, con aviso de estudio bajo el piso de 25 % en T03, T06, T08, T09 y T12.

## Tamaño y horas contra r3

| Tema | Pasos r3 → r4 | Recursos r3 → r4 | Horas r3 → r4 (pedidas) | r4 % de lo pedido | Estudio r4 | Costo de la ruta USD |
|---|---|---|---|---|---|---|
| T01 | 34 → 18 | 40 → 41 | 43.5 → 47.71 (48) | 99 % | 35 % | 0 |
| T02 | 17 → 17 | 34 → 25 | 40.5 → 47.41 (50) | 95 % | 30 % | 0 |
| T03 | 28 → 19 | 61 → 42 | 96.4 → 76.12 (extensa; tope 96) | — | 21 % | 59 |
| T04 | 7 → 5 | 7 → 7 | 6.07 → 5.94 (6) | 99 % | 28 % | 0 |
| T05 | 13 → 14 | 24 → 21 | 45.68 → 46.45 (48) | 97 % | 27 % | 0 |
| T06 | 10 → 6 | 24 → 11 | 14.73 → 16.73 (18) | 93 % | **14 %** | 0 |
| T07 | 22 → 9 | 28 → 20 | 20.56 → 22.61 (24) | 94 % | 25 % | 0 |
| T08 | 13 → 11 | 26 → 23 | 33.4 → 37.5 (40) | 94 % | 21 % | 0 |
| T09 | 18 → 14 | 28 → 23 | 47.9 → 58.99 (60) | 98 % | 23 % | 33.89 |
| T10 | 8 → 8 | 10 → 9 | 23.6 → 22.47 (24) | 94 % | 33 % | 0 |
| T11 | 30 → 23 | 66 → 46 | 76.8 → 72.63 (extensa; tope 120) | — | 29 % | 0 |
| T12 | 11 → 8 | 17 → 13 | 10.7 → 11.47 (12) | 96 % | **12 %** | 0 |
| T13 | 20 → 16 | 45 → 32 | 50.8 → 55.14 (60) | 92 % | 32 % | 0 |
| T14 | 13 → 12 | 26 → 21 | 47.9 → 56.33 (60) | 94 % | 27 % | 0 |
| **Total** | **244 → 180** | **436 → 334** | | | | |

- **Pasos:** 244 → 180 (−26 %). Ninguna ruta pasa de 23 pasos (r3: 34, 30 y 28). **Recursos:** 436 → 334 (−23 %).
- **Horas declaradas:** las 12 rutas de duración fija quedan entre 92 y 99 % de lo pedido (r3: entre 80 y 101 %, 7
  de ellas debajo de 90 %). Las horas de r4 se midieron con la tabla de la regla 50 (video × 1.25 o × 1.5, texto
  técnico a 100 palabras por minuto, tiempos por ejercicio, instalación, cuenta y persona); las de r3 eran minutos
  crudos más la práctica declarada. **No son la misma medida:** que r4 declare más horas que r3 con menos pasos y
  menos recursos es el efecto buscado, pero si esas horas se parecen a las que toma recorrer la ruta solo lo dirá
  quien la recorra.
- **«Estudio»** es la parte de las horas en recursos según la tabla (columna de `r4_fields.py`); `check.py` cuenta
  minutos crudos y da cifras más bajas (T08 14 %, T09 17 %, T12 11 %). Cinco rutas quedan bajo el piso de 25 % de la
  regla 28. La regla 51 prohibía cumplirlo bajando el total y ningún generador lo bajó; tampoco encontraron más
  contenido. T06 (14 %) y T12 (12 %) son los casos claros: la práctica es casi toda la ruta.
- T03 y T11 («extensa»): 76.1 y 72.6 h, por debajo del tope de 12 semanas (96 y 120 h).

## Comprobaciones (reglas 43–46)
Cada uno de los 180 pasos trae `chequeo` con su tipo. Conteo de `r4_fields.py` y `audit_checks.py`:

| Tema | Pasos | Pasos con página de comprobación abierta y citada | Páginas distintas (todas abiertas en la transcripción) | Tipos |
|---|---|---|---|---|
| T01 | 18 | 18 | 9 | respuestas 17 · publicacion 1 |
| T02 | 17 | 3 | 4 | autocontenida 13 · respuestas 2 · publicacion 1 · persona 1 |
| T03 | 19 | 9 | 10 | autocontenida 9 · laboratorio 7 · publicacion 2 · persona 1 |
| T04 | 5 | 2 | 3 | autocontenida 3 · publicacion 1 · dato_conocido 1 |
| T05 | 14 | 7 | 5 | persona 4 · autocalificador 3 · autocontenida 3 · publicacion 3 · dato_conocido 1 |
| T06 | 6 | 1 | 1 | autocontenida 4 · dato_conocido 1 · persona 1 |
| T07 | 9 | 5 | 5 | autocontenida 3 · dato_conocido 2 · respuestas 2 · publicacion 1 · persona 1 |
| T08 | 11 | 7 | 7 | autocontenida 3 · respuestas 3 · dato_conocido 2 · publicacion 2 · persona 1 |
| T09 | 14 | 7 | 7 | persona 5 · publicacion 3 · dato_conocido 2 · autocontenida 2 · respuestas 1 · autocalificador 1 |
| T10 | 8 | 7 | 6 | autocontenida 3 · publicacion 2 · dato_conocido 2 · persona 1 |
| T11 | 23 | 9 | 10 | autocontenida 13 · respuestas 6 · publicacion 2 · dato_conocido 1 · persona 1 |
| T12 | 8 | 3 | 5 | autocontenida 4 · publicacion 1 · respuestas 1 · dato_conocido 1 · persona 1 |
| T13 | 16 | 12 | 11 | respuestas 8 · autocontenida 4 · dato_conocido 2 · publicacion 2 |
| T14 | 12 | 5 | 6 | autocontenida 5 · laboratorio 2 · persona 2 · respuestas 1 · publicacion 1 · autocalificador 1 |
| **Total** | **180** | **95** | **89** | autocontenida 69 · respuestas 41 · publicacion 22 · persona 19 · dato_conocido 15 · laboratorio 9 · autocalificador 5 |

- **95 de 180 pasos** citan una página de comprobación que el generador abrió hoy, con lo que vio en `chequeo.vio`;
  son **89 páginas distintas** (la columna incluye las dos de `proyecto.destino`) y las 89 aparecen abiertas en la
  transcripción de su generador (WebFetch, navegador o descarga con curl).
- **85 pasos no dependen de una página:** 69 `autocontenida` (la respuesta esperada va escrita en la práctica) y 19
  `persona`, menos los que además citan una página. En T02, T03 y T11 los valores se calcularon ejecutando código
  (MySQL local, git, sqlite3, pytest, scikit-learn, PyTorch).
- Ninguna práctica ni proyecto trae una dirección de relleno (r3: 16 en T03 y una en T02), según `r4_fields.py`.
- **Lo que el script no puede decir:** que `vio` sea cierto. `audit_checks.py` prueba que la página se abrió, no que
  diga lo citado. Tres generadores reportaron haber corregido citas que no eran literales (T01, T04, T11).
- **Poca comprobación externa fuerte:** solo 5 pasos con autocalificador y 9 con laboratorio en las 14 rutas, y los 7
  «laboratorios» de T03 son páginas de documentación con una salida esperada, sin calificador (lo dijo su
  generador). T01 depende de un solo tipo: 17 de 18 son claves de OpenStax.

## Proyectos y credenciales

| Tema | Proyecto | Destino | Empieza | Credencial (costo leído el 2026-12-04) |
|---|---|---|---|---|
| T01 | Cuaderno público de cálculo resuelto | repositorio de GitHub | paso 5 de 18 | ninguna |
| T02 | Mercados públicos de la CDMX en MySQL normalizado | repositorio de GitHub | paso 3 de 17 | ninguna |
| T03 | Directorio de museos de México con Datasette, desplegado | repositorio de GitHub y sitio en una VM | paso 2 de 19 | AZ-900, examen supervisado, 59 USD |
| T04 | Serie de 5 fotos en Wikimedia Commons | Commons | paso 2 de 5 | ninguna |
| T05 | Kit público de entrevista técnica en inglés | repositorio de GitHub | paso 1 de 14 | EF SET, examen, 0 USD |
| T06 | Plan financiero de 6 semanas | **privado** (ingresos, gastos y deudas reales) | paso 1 de 6 | ninguna |
| T07 | Tres mejoras con fuente en Wikipedia en español | Wikipedia | paso 2 de 9 | ninguna |
| T08 | Tres canciones tocadas y publicadas en video | YouTube | paso 3 de 11 | ninguna |
| T09 | Rediseño de una tarea de un servicio real, como caso | página pública de Notion con prototipo de Figma | paso 1 de 14 | ninguna |
| T10 | Mejorar con fuentes un artículo de Wikipedia | Wikipedia | paso 2 de 8 | ninguna |
| T11 | Modelo sobre accidentes viales con datos del INEGI | repositorio de GitHub | paso 2 de 23 | Kaggle «ML Explainability», constancia sin examen, 0 USD |
| T12 | Recetario de comida completa y barata | dos recetas en Cookpad y una comida servida | paso 2 de 8 | ninguna |
| T13 | Lengua indígena y piso de tierra en las 32 entidades | repositorio de GitHub | paso 2 de 16 | ninguna |
| T14 | Guía de seguridad digital con bitácora y mini-CTF propio | repositorio de GitHub | paso 2 de 12 | ninguna |

- **13 de 14 proyectos tienen destino público** (r3: 8 con sitio y 6 con destinatario personal). T06 es el único
  privado y dice por qué. Las 14 empiezan en el primer cuarto de los pasos.
- **7 de los 13 públicos son un repositorio de GitHub.** Es un destino que cualquiera abre, pero en T01, T05, T13 y
  T14 el contenido no es código: se eligió por ser verificable.
- **Credenciales: 3 rutas** (r3: 8). Las que r3 traía de Cursa, CONDUSEF, Cisco y AprendeSQL no entraron: su página
  no mostró precio o constancia sin cuenta, o exigían un curso que no cabe en las horas.
- T14 (regla 42): la práctica ofensiva está solo en OverTheWire Bandit (niveles 0 a 9, con la página de cada nivel);
  los escaneos son contra el equipo propio (127.0.0.1); no hay pasos de explotación. Lo revisó el orquestador
  leyendo las 12 prácticas.

## Costo de generación (medido de las transcripciones)
`tools/gen_stats.py` (Sonnet 5.5) y `tools/advisor_cost.py` (llamadas al asesor Opus dentro del subagente).

| Tema | WebSearch | WebFetch | Tokens (M) | Min activos | Sonnet USD | Asesor (llamadas) | Asesor USD | Total USD | r3 USD |
|---|---|---|---|---|---|---|---|---|---|
| T01 | 39 | 33 | 32.4 | 50 | 7.46 | 1 | 1.52 | 8.98 | 5.54 |
| T02 | 42 | 15 | 46.7 | 58 | 9.20 | 1 | 1.35 | 10.55 | 10.67 |
| T03 | 57 | 12 | 28.9 | 51 | 6.90 | 1 | 0.84 | 7.74 | 5.53 |
| T04 | 32 | 21 | 13.8 | 28 | 3.05 | 2 | 2.43 | 5.48 | 3.08 |
| T05 | 35 | 35 | 23.1 | 30 | 4.74 | 1 | 1.19 | 5.93 | 3.47 |
| T06 | 30 | 27 | 19.9 | 36 | 4.78 | 2 | 1.95 | 6.73 | 5.60 |
| T07 | 27 | 26 | 44.9 | 64 | 9.58 | 2 | 2.79 | 12.37 | 8.12 |
| T08 | 42 | 13 | 19.0 | 38 | 4.68 | 2 | 1.64 | 6.32 | 5.33 |
| T09 | 39 | 23 | 22.6 | 39 | 5.34 | 1 | 1.35 | 6.69 | 5.67 |
| T10 | 35 | 21 | 17.5 | 35 | 4.53 | 2 | 1.42 | 5.95 | 4.30 |
| T11 | 29 | 45 | 35.0 | 65 | 8.04 | 2 | 2.03 | 10.07 | 7.36 |
| T12 | 23 | 27 | 18.0 | 32 | 4.08 | 1 | 1.70 | 5.78 | 5.30 |
| T13 | 56 | 42 | 36.1 | 61 | 8.69 | 2 | 1.20 | 9.89 | 4.87 |
| T14 | 59 | 38 | 27.1 | 50 | 5.73 | 2 | 2.01 | 7.74 | 9.77 |
| **Total** | | | | | **86.80** | | **23.42** | **110.22** | 84.61 |

**7.87 USD por ruta con el asesor** (6.20 solo Sonnet), contra 6.04 de r3: **+30 %**. Abrir y citar las páginas de
comprobación y las cuatro pasadas cuestan. No incluye al orquestador (esta sesión), que no se midió. La columna
WebFetch no cuenta las lecturas con curl ni con el navegador. `costo_generacion` dentro de cada JSON es lo que
escribió el generador y es aproximado.

## Lo que no se pudo verificar (según cada generador)
- **Contenido de los videos: ningún generador vio un video** (13 de las 14 rutas usan video). Ninguna comprobación
  depende de un minuto, pero los tramos y lo que el video «enseña» salen de títulos, descripciones y capítulos. En T04
  un posible traslape (regla de los tercios) quedó sin resolver por eso; en T08 no se confirmaron los acordes de
  tres lecciones.
- **Cifras esperadas calculadas por el generador y no cotejadas con una fuente:** T02 (13 pasos, MySQL 8.0.35 local),
  T11 (13 pasos, scikit-learn 1.6.1 y PyTorch 2.8.0, con tolerancia), T13 (pasos 4, 5, 7 y 10–16, Python), T06
  (pasos 1–4), T03 (plan de Terraform y despliegue por SSH sin ejecutar en la nube). T12: el margen de 10 % y los
  precios del paso 7 los fijó el generador.
- **Que el sitio acepte la entrega:** que una cuenta nueva publique el mismo día en Cookpad (T12) o en Commons
  (T04; el asistente de subida pide sesión y la ruta lo dice); que una edición de Wikipedia no se revierta (T07,
  T10); si el plan gratuito de Notion publica (T09); alta y presupuesto de la cuenta de prueba de Azure (T03).
- **Ejemplo publicado «por alguien de ese nivel»:** en T03, T05, T08, T10 y T14 el ejemplo abierto es de una
  organización o de un profesional, o no se pudo saber el nivel de su autor.
- **Pasos sin recurso que enseñe algo que la práctica pide**, declarados por los generadores: T03 (instalar Git y
  Terraform solo por URL, CLI de Azure, venv, curl), T04 (crear la cuenta de Commons, instalar el editor), T10
  (crear la cuenta, con una guía de 2016), T11 (`F.cross_entropy` y `load_digits` en el paso 20; dos modelos usados
  antes de explicarse), T13 (guardar como CSV, pasos de menú escritos por el generador), T08 (un acorde mencionado
  sin enseñar; un pulso a 70 con un metrónomo fijo en 60), T14 (dos comandos de Bandit sin confirmar en el recurso).
- **Cobertura:** T02 declara subtemas del temario sin recurso (2.3.2, 2.3.3, 3.4.1, transformación EER a
  relacional, 5.4.1, 5.4.2 y partes de 4.4 y 5.2.1). T07 no tiene recurso para «polímeros naturales modificados». T06
  deja fuera seguros, acciones y fiscalidad. T14 se queda en el nivel 9 de Bandit.
- **Datos que no cargaron:** T03 no pudo leer el CSV real de museos (el sitio bloqueó la descarga y no se rodeó).
- **Señales de autoridad:** el auto-chequeo marca sobre 15 % a T02 (68 %), T05 (62 %), T11 (54 %), T03 (38 %), T06
  (27 %) y T09 (26 %), casi todo por dominios que el script no reconoce (apuntes universitarios, documentación del
  dueño de la herramienta, el curso de Inria). Bajo umbral de verdad: 2 videos en T02 y 1 en T09.
- **Fuentes viejas con razón escrita:** T02, T04 (6 de 7 videos de 2015–2020), T07 (1987 y 2002), T12 (2009).

## Desviaciones del brief
- **Regla 18** (máximo 2 recursos por paso, 3 si el tercero es `ejercicios`): con pasos más grandes, T01, T03, T07 y
  T11 tienen pasos con 2 o 3 recursos sin `funcion`, y T03 y T08 usan `funcion` en recursos que también explican. La
  regla 51 (pasos de 2.5 a 6 h con 2–4 ideas) y la 18 chocan; el brief no lo resolvió.
- **T12** midió los videos a × 1.25 aunque la práctica se hace siguiéndolos; la tabla pide × 1.5 en ese caso.
- **T04, T10 y T14** registraron en `log_busquedas` solo las búsquedas de las que salió una URL usada, no todas.
- **T02** levantó un MySQL local para calcular las respuestas y lo apagó al terminar. Varios generadores leyeron
  páginas con el navegador integrado o con scripts de descarga; esas lecturas no cuentan como fuente de URL.
- **Orquestador:** al buscar las filas T01–T14 en `topics.md`, un `grep` mostró los primeros 80 caracteres de las
  filas T15 y T16 (el nombre de esos dos temas). No se abrieron, no se usaron y no entraron en el playbook ni en el
  brief.
- **Campo `chequeo` y no `comprobacion`:** `tools/check_evidence.py` trata como ruta de referencia a toda ruta cuyos
  pasos traen `comprobacion`. Para no cambiar cómo se arma la evidencia de una ruta generada, la página de
  comprobación va en `chequeo` y, además, escrita en el texto de la práctica.
