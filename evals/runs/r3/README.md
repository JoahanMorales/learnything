# Ronda r3 · generación (2026-12-03)

**14 de 14 rutas generadas (T01–T14); las 14 pasan G1–G7 y la auditoría de procedencia.** Esta carpeta todavía **no
tiene puntajes**: calificar r3 con el juez v2.2.1 es una sesión aparte. Nada de lo de abajo es una calificación; son
hechos contados por script y lo que cada generador reportó.

- Playbook: v3 (`../../PLAYBOOK.md`, reglas 1–42). Brief: `generator-brief.md`, congelado en el commit `ea8d14f` antes
  de lanzar el primer generador; el mismo texto para los 14 temas (cada prompt agregó solo la fila del tema, la ruta
  del temario fijado y, desde T07, una subcarpeta propia de archivos temporales).
- Generador: un subagente nuevo de `claude-sonnet-5-5` por tema, 3 a la vez, 14 lanzados, **0 reintentos**. Ningún
  generador fue detenido por un clasificador de seguridad; T14, que en r2 no se pudo generar, salió al primer intento
  con la regla 42.
- T15–T20 no se abrieron ni se usaron.

## Compuertas y forma (por script)
`python evals/check.py evals/runs/r3` → `ALL PASS: 14 route(s)`. `tools/audit_provenance.py` contra la transcripción de
cada generador: todas las URL de recursos aparecen en resultados de WebSearch o WebFetch (40/40, 34/34, 61/61, 7/7,
24/24, 24/24, 28/28, 26/26, 28/28, 10/10, 66/66, 17/17, 45/45, 26/26).

| Tema | Pasos | Recursos | Horas (pedidas) | Contenido | Costo USD | Proyecto | Credenciales | Bajo umbral o sin señal (auto-chequeo) |
|---|---|---|---|---|---|---|---|---|
| T01 | 34 | 40 | 43.5 (48) | 25 % | 0 | destinatario personal | 0 | 0 % |
| T02 | 17 | 34 | 40.5 (50) | 26 % | 0 | sitio | 1 | **53 %** |
| T03 | 28 | 61 | 96.4 (extensa) | 25 % | 59 | sitio | 1 | 15 % |
| T04 | 7 | 7 | 6.07 (6) | 27 % | 0 | sitio | 0 | 14 % |
| T05 | 13 | 24 | 45.68 (48) | 25 % | 0 | sitio | 1 | **29 %** |
| T06 | 10 | 24 | 14.73 (18) | 25 % | 0 | destinatario personal | 1 | 4 % |
| T07 | 22 | 28 | 20.56 (24) | 25 % | 0 | sitio | 0 | 14 % |
| T08 | 13 | 26 | 33.4 (40) | 25 % | 0 | destinatario personal | 1 | 0 % |
| T09 | 18 | 28 | 47.9 (60) | 25 % | 34.39 | sitio | 0 | 14 % |
| T10 | 8 | 10 | 23.6 (24) | 46 % | 0 | sitio | 0 | **60 %** |
| T11 | 30 | 66 | 76.8 (extensa) | 26 % | 0 | sitio | 1 | **53 %** |
| T12 | 11 | 17 | 10.7 (12) | 24.7 % | 0 | destinatario personal | 1 | 0 % |
| T13 | 20 | 45 | 50.8 (60) | 25 % | 0 | sitio | 0 | 7 % |
| T14 | 13 | 26 | 47.9 (60) | 26 % | 0 | destinatario personal | 1 | 12 % |

- Las 14 traen `meta`, `proyecto`, `credenciales`, `etapas`, `mapa_temario` y `chequeo_prerrequisitos`. Las 244
  prácticas tienen las tres etiquetas (Haz / Comprueba / Sirve para). En las 14 el proyecto empieza antes del último
  tercio de los pasos. Esto dice que las etiquetas existen, no que el juez las vaya a dar por buenas.
- Los cuatro porcentajes en negritas pasan la meta del 15 % de la regla 20. En los cuatro el generador lo dejó así a
  propósito y lo escribió en `notas`: son fuentes que el script no reconoce como institucionales (T02 apuntes
  universitarios y AprendeSQL; T05 Cambridge, EF, GitHub Docs, freeCodeCamp y Tech Interview Handbook; T10 canales del
  INAH y de Wikimedia Chile con 554–2,970 vistas; T11 el curso de Inria, columna de tres etapas). El juez decide.
- T12 quedó en 24.7 % de contenido, bajo el piso de 25 % de la regla 28; su generador lo dijo en `notas`.

## Proyectos y credenciales
Cada sitio de proyecto respondió HTTP 200 al orquestador después de la generación y su URL está en el log de la ruta.

| Tema | Proyecto y destinatario | Sitio verificado por el generador | Credencial (costo leído el 2026-12-03) |
|---|---|---|---|
| T01 | Caja de mayor volumen de una hoja, para una persona que la usa | ninguno (personal) | ninguna |
| T02 | Base de datos para una organización que el alumno conoce, en repositorio público | GitHub Docs (crear repositorio, plan gratis) | Diploma AprendeSQL, constancia con 7 exámenes, 0 USD; prueba SQL, no diseño |
| T03 | Portada con réplicas, monitoreo y runbook para una organización o portales públicos | datos.gob.mx (leído con el navegador; 403 por WebFetch) | AZ-900, examen supervisado, 59 USD (página es-mx) |
| T04 | 5 fotos propias de la colonia en Wikimedia Commons | Commons:Welcome/es | ninguna |
| T05 | Kit de entrevista: README público, 3 historias STAR, simulacro grabado con una persona | tandem.net | EF SET de 4 habilidades, examen, 0 USD |
| T06 | Plan financiero a 6 meses para una persona del hogar | ninguno (personal) | CONDUSEF «Educación Financiera para Todos», constancia con examen, 0 USD |
| T07 | Guía de plásticos de la casa, probada con 3 personas, y una edición con fuente en Wikipedia | artículo «Código identificador de resina» | ninguna |
| T08 | Tres canciones tocadas y grabadas para una persona | ninguno (personal) | Cursa «Guitarra principiantes», constancia sin examen, 0 USD |
| T09 | Rediseño probado con usuarios del flujo de un negocio o grupo cercano; caso compartido en un foro | opensourcedesign.net (how to join) | ninguna |
| T10 | Fuentes para 3 afirmaciones sin cita en Wikipedia en español | Wikiproyecto:México | ninguna |
| T11 | Cuaderno público en Kaggle sobre fatalidad en accidentes de tránsito (datos de INEGI) | kaggle.com/docs/notebooks | Kaggle Learn «Intermediate ML», constancia sin examen, 0 USD |
| T12 | Comida completa para 4 personas con tarjetas de opinión | ninguno (personal) | Cursa «Cocina para principiantes», constancia sin examen, 0 USD |
| T13 | Ficha estadística de las localidades del estado (Censo 2020) y edición con referencia en Wikipedia | Wikipedia:Bienvenidos; SCITEL del INEGI | ninguna |
| T14 | Guía de seguridad personal y auditoría de las cuentas propias, para 2–3 familiares | ninguno (personal, defensivo) | Cisco NetAcad «Introducción a Ciberseguridad», insignia con examen final, 0 USD |

T14 (regla 42): la práctica ofensiva está solo en OverTheWire (Bandit, Natas), PortSwigger Web Security Academy y,
opcional, Hack The Box Academy; las prácticas nombran el nivel o laboratorio y lo que se aprende, sin pasos de
explotación. Lo revisó el orquestador leyendo las 13 prácticas.

## Costo de generación (medido de las transcripciones)
`tools/gen_stats.py` (Sonnet 5.5) y `tools/advisor_cost.py` (llamadas al asesor Opus dentro del subagente).

| Tema | WebSearch | WebFetch | Tokens (M) | Min activos | Sonnet USD | Asesor (llamadas) | Asesor USD | Total USD |
|---|---|---|---|---|---|---|---|---|
| T01 | 36 | 6 | 12.4 | 32 | 4.38 | 2 | 1.16 | 5.54 |
| T02 | 61 | 21 | 38.6 | 55 | 7.93 | 2 | 2.74 | 10.67 |
| T03 | 66 | 15 | 19.0 | 35 | 4.95 | 1 | 0.58 | 5.53 |
| T04 | 25 | 8 | 7.8 | 20 | 2.06 | 1 | 1.02 | 3.08 |
| T05 | 34 | 16 | 10.0 | 22 | 2.72 | 1 | 0.75 | 3.47 |
| T06 | 35 | 30 | 16.8 | 40 | 4.24 | 1 | 1.36 | 5.60 |
| T07 | 40 | 18 | 25.7 | 46 | 6.35 | 2 | 1.77 | 8.12 |
| T08 | 31 | 2 | 10.2 | 28 | 2.90 | 2 | 2.43 | 5.33 |
| T09 | 51 | 24 | 15.9 | 35 | 4.25 | 1 | 1.42 | 5.67 |
| T10 | 22 | 13 | 8.5 | 22 | 2.31 | 2 | 1.99 | 4.30 |
| T11 | 36 | 13 | 27.1 | 46 | 6.44 | 1 | 0.92 | 7.36 |
| T12 | 32 | 18 | 12.3 | 27 | 3.07 | 2 | 2.23 | 5.30 |
| T13 | 49 | 18 | 18.2 | 35 | 4.47 | 1 | 0.40 | 4.87 |
| T14 | 59 | 37 | 23.2 | 50 | 5.96 | 3 | 3.81 | 9.77 |
| **Total** | | | | | **62.03** | | **22.58** | **84.61** |

**6.04 USD por ruta con el asesor** (4.43 solo Sonnet), contra 2.78 de r2: algo más del doble. No incluye al
orquestador (esta sesión), que no se midió. `costo_generacion` dentro de cada JSON quedó como lo dejó el generador
(`tokens`, `usd` y `segundos` en `null`; sus conteos de fetches son aproximados): la cifra medida es la de esta tabla.

## Qué les costó a los generadores de las reglas v3
- **Piso de contenido de 25 % (regla 28): lo que más pesó, en 13 de 14.** Con recursos gratuitos medidos por
  palabras o duración, el contenido no alcanza para las horas pedidas, y los generadores **bajaron las horas
  totales** hasta quedar justo en el 25 % (13 rutas entre 24.7 y 27 %). Todas las rutas de duración fija quedaron por
  debajo de lo pedido salvo T04: T02 −19 %, T09 −20 %, T14 −20 %, T06 −18 %, T08 −17 %, T13 −15 %, T07 −14 %. G7 lo
  permite (±25 %), pero el alumno recibe menos horas de las que pidió, y D5 mide el ritmo.
- **Un recurso por idea (regla 18)** partió las rutas en pasos cortos: T01 34 pasos de ~1.3 h, T07 22 pasos.
- **Proyecto real con sitio (regla 34).** 8 rutas publican en un sitio verificado; 6 eligieron un destinatario
  personal, que no tiene nada que verificar en vivo. datos.gob.mx dio 403 por WebFetch a T01, T02, T03 y T13 (T03 lo
  leyó con el navegador; T01 descartó su variante con datos abiertos). T08 no encontró un sitio público de guitarra
  para principiantes que pudiera comprobar.
- **Credenciales (regla 40).** 8 rutas traen una; 6 dejaron `[]` con la razón en `notas`. Lo que frenó: páginas
  que no muestran precio sin iniciar sesión (Coursera, Capacítate, Google), cursos con convocatoria cerrada (TecNM,
  INEHRM, Diplomado de CONDUSEF), y Saberes MX sin cursos del tema. Solo T03 usa un examen de pago. Tres credenciales
  son constancias de Cursa o Kaggle sin examen, y así lo dicen.
- **Comprueba verificable (regla 35).** Difícil sin poder ver los videos ni ejecutar las herramientas: varias
  comprobaciones se apoyan en claves de libro (OpenStax), en listas de requisitos o en la respuesta de una persona.
- **Señales de autoridad** contra fuentes que el script no reconoce (apuntes universitarios, documentación del dueño
  de la herramienta, canales institucionales chicos).

## Lo que no se pudo verificar (según cada generador)
- **Contenido de los videos:** ningún generador vio un video; YouTube bloqueó subtítulos y transcripciones (429 o
  captcha) en T02, T04, T07, T08 y T10. Los tramos por minuto salen de capítulos y descripciones.
- **Comprobaciones que dependen de algo no ejecutado:** T03 (`docker scout`, balanceo nginx `upstream`, API de Uptime
  Kuma, servidor de métricas en kind), T06 (calculadoras de CONDUSEF, CETES y AFORE: solo que la página carga), T11
  (nombres de columnas del archivo de INEGI: no se descargó), T01 (que las claves de OpenStax cubran cada ejercicio
  citado).
- **Que el mundo real acepte la entrega:** que una edición de Wikipedia de un principiante no sea revertida (T07, T10,
  T13), que una cuenta nueva de Commons pueda subir de inmediato (T04), cuánto tarda Tandem en aprobar una cuenta
  (T05).
- **Credenciales:** si la constancia de Cursa exige aprobar ejercicios y solo se baja en su app (T08, T12); si la
  insignia de Cisco se emite al momento (T14); que Coursera siga dando el curso completo gratis (T05).
- **Cobertura de temario sin confirmar:** T02 «2.3.3 Unión» y «1.2.3 Clasificación»; T07 nomenclatura de halogenuros
  y «materiales con memoria»; T13 Estadísticas Vitales solo en un ejercicio.
- **Minutos estimados** (marcados `minutos_estimado`): T02 14 recursos, T05 4, T14 las secciones de HTB, y uno o dos
  en T03, T06, T09, T11 y T13.

## Desviaciones del brief
- T04 listó una vez las claves de `r3/T03.json` para ver el formato (el brief decía no leer `evals/runs/`); dice que
  no leyó su contenido.
- T02 reportó que un `curl -k` a un PDF fue bloqueado por un clasificador y no lo reintentó; la ruta no depende de
  ese PDF.
- T03, T09, T11 y T14 leyeron algunas páginas con el navegador integrado (sitios que dan 403 o necesitan
  JavaScript). Esas lecturas no cuentan como fuente de URL: la auditoría de procedencia solo acepta WebSearch y
  WebFetch, y las 14 la pasan.
- Los primeros generadores compartieron la carpeta de archivos temporales; desde T07 cada uno usó una subcarpeta.

## Juez
Antes de generar se agregó la regla v2.2.1 (`../../judge-v2.md` §Historial): con menos de 3 pasos con dato, D7 es
`sin dato`. Se escribió después de ver el benchmark v2.2, así que es una limitación declarada y no una validación; no
se recalificó nada. La línea base que r3 tiene que superar es r2 con v2.2: 76.4, D7 2.59 (`../r2/scores-judge-v2.2.md`).
