# Ronda r1 · fase 1 · agente libre · temas de desarrollo T01–T14

- **Fecha:** 2026-12-01/02 · **Playbook:** v0 (esta ronda produjo v1) · **Rúbrica:** v1 (`RUBRIC.md`, sin cambios)
- **Generador:** `agente-r1`: un subagente `claude-sonnet-5-5` por tema con WebSearch/WebFetch y el mismo brief
  (PLAYBOOK v0 + reglas de procedencia), coordinado por una sesión `claude-opus-5-5`.
- **Juez:** `evals/judge.md` **v0, sin calibrar** (§5 de la rúbrica pendiente: el humano aún no calificó 5 rutas a mano).
  Cuatro instancias `claude-sonnet-5-5` con contexto limpio, ninguna fue generador: A = T01 T02 T07 T13 ·
  B = T03 T05 T09 T11 · C = T04 T06 T08 T10 T12 · D = T14. Justificaciones por dimensión en `judge/judge-*.md`.
  No se midió el acuerdo entre jueces, y difieren en severidad y en evidencia: media A ≈ 61.9 (abrió temarios y
  comprobó videos con oEmbed), B ≈ 70.6 (no abrió nada), C ≈ 73.8 (oEmbed en 5 videos por ruta), D 61.2 (oEmbed).
  **Por eso el orden de los temas está confundido con el juez que tocó**; las dimensiones débiles (D4, D3) salen
  bajas con todos los jueces y sí son confiables.
- **Generador y playbook:** el brief exacto está en `generator-brief.md`. Cambió a mitad de la corrida: el consejo de
  `allowed_domains` y "guarda temprano" llegaron después de que empezaran T01, T02 y T07, así que las otras 11 rutas
  corrieron con v0 + la regla 1 de v1. Herramientas de esta ronda: `evals/tools/audit_provenance.py` y
  `evals/tools/gen_stats.py` (leen las transcripciones locales de los subagentes, que no van al repo).
- **Prueba final (T15–T20):** no se tocó.

## Resultado
**Promedio de desarrollo: 68.6 / 100** (14 de 14 rutas pasan todas las compuertas).

| Tema | Juez | D1 Cob. | D2 Sec. | D3 No rep. | D4 Calidad | D5 Ajuste | D6 Contin. | D7 Práct. | Puntaje |
|---|---|---|---|---|---|---|---|---|---|
| T01 Cálculo diferencial | A | 3 | 3 | 2 | 2 | 3 | 3 | 3 | 65.0 |
| T02 Bases de datos (ESCOM) | A | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 61.2 |
| T03 Nube y DevOps | B | 3 | 3 | 2 | 2 | 3 | 3 | 4 | 66.2 |
| T04 Fotografía con celular | C | 3 | 4 | 3 | 2 | 3 | 3 | 4 | 75.0 |
| T05 Inglés para entrevistas | B | 3 | 4 | 3 | 3 | 3 | 3 | 4 | 80.0 |
| T06 Finanzas personales | C | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 78.8 |
| T07 Química orgánica | A | 2 | 3 | 2 | 1 | 3 | 3 | 3 | 55.0 |
| T08 Guitarra acústica | C | 3 | 4 | 3 | 3 | 4 | 3 | 4 | 82.5 |
| T09 Diseño UX/UI | B | 3 | 3 | 2 | 2 | 3 | 2 | 3 | 62.5 |
| T10 Historia de México s. XX | C | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 70.0 |
| T11 Machine learning | B | 3 | 3 | 2 | 3 | 3 | 4 | 4 | 73.8 |
| T12 Cocina y nutrición | C | 3 | 4 | 2 | 1 | 3 | 2 | 4 | 62.5 |
| T13 Estadística (FCPyS) | A | 3 | 3 | 2 | 2 | 3 | 3 | 4 | 66.2 |
| T14 Ciberseguridad y CTF | D | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 61.2 |
| **Promedio** | | **2.93** | **3.14** | **2.29** | **2.21** | **3.07** | **3.00** | **3.57** | **68.6** |

Puntaje = Σ (Dn / 4 × peso), pesos D1 20 · D2 15 · D3 20 · D4 20 · D5 10 · D6 10 · D7 5.

### Lo más débil
- **Dimensiones:** D4 calidad de recursos (2.21), D3 no repetición (2.29) y D1 cobertura (2.93). D4 y D3 pesan 20 %
  cada una: juntas explican 17.5 de los 31.4 puntos perdidos en promedio (D4 8.9, D3 8.6, D1 5.4).
- **Temas:** T07 química orgánica (55.0), T02 bases de datos (61.2) y T14 ciberseguridad (61.2), los tres calificados
  por los jueces más severos (A y D); con el mismo juez el orden podría cambiar.
- **Patrones** (detalle y regla correctiva en `PLAYBOOK.md` v1, reglas 8–13):
  - D3: casi cada paso trae un artículo y un video que explican el mismo subtema; cursos largos que se traslapan con
    los pasos siguientes (T03, T09, T10); hasta tres introducciones a lo mismo (T05 STAR, T12 inocuidad, T14 nmap).
  - D4: videos de canales con menos de 1,000 vistas elegidos por ajuste al tema; señales vacías en el 100 % de T07,
    el 93 % de T11 y el 76 % de T12; un solo canal da 20 de 42 recursos en T09.
  - D2: prácticas que usan lo que se enseña después (T02 SQL, T06 liquidez, T12 hervir y asar, T14 nc/openssl/nmap en
    Bandit) y secciones de libro saltadas (T01 derivadas de eˣ y ln; T13 la t de Student).
  - D1: bloques del temario sin paso (T07 aromáticos y petroquímica; T10 los años 70).

## Compuertas (`python evals/check.py evals/runs/r1`)
| Tema | G1 | G2 | G3 | G4 | G5 | G6 | G7 | Procedencia auditada* | Recursos | % es | Costo ruta USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | ok | ok | ok | ok | ok | ok | ok | 52/52 | 52 | 100 | 0 |
| T02 | ok | ok | ok | ok | ok | ok | ok | 39/39 | 39 | 100 | 0 |
| T03 | ok | ok | ok | ok | ok | ok | n/a (extensa) | 46/46 | 46 | 61 | 0 |
| T04 | ok | ok | ok | ok | ok | ok | ok | 14/14 | 14 | 100 | 0 |
| T05 | ok | ok | ok | ok | ok | ok | ok | 38/38 | 38 | 0 | 0 |
| T06 | ok | ok | ok | ok | ok | ok | ok | 30/30 | 30 | 100 | 21.95 |
| T07 | ok | ok | ok | ok | ok | ok | ok | 33/33 | 33 | 100 | 0 |
| T08 | ok | ok | ok | ok | ok | ok | ok | 18/18 | 18 | 100 | 0 |
| T09 | ok | ok | ok | ok | ok | ok | ok | 42/42 | 42 | 74 | 34.39 |
| T10 | ok | ok | ok | ok | ok | ok | ok | 19/21 + 2 rastreadas | 21 | 100 | 0 |
| T11 | ok | ok | ok | ok | ok | ok | n/a (extensa) | 54/54 | 54 | 2 | 0 |
| T12 | ok | ok | ok | ok | ok | ok | ok | 25/25 | 25 | 100 | 0 |
| T13 | ok | ok | ok | ok | ok | ok | ok | 57/57 | 57 | 100 | 0 |
| T14 | ok | ok | ok | ok | ok | ok | ok | 43/43 | 43 | 67 | 0 |

\* Auditoría aparte del checker: cada URL de la ruta se buscó literal en las **respuestas de WebSearch/WebFetch** de la
transcripción del subagente que la generó (no en el log que el propio agente escribió). En T10, `cap-5.php` y
`cap-7.php` del sitio de la *Nueva historia mínima* aparecieron como enlaces relativos en el fetch del índice
`carta.php` (que salió de una búsqueda); el agente los había registrado con un fetch de sí mismos y el orquestador
corrigió el log para que apunte al índice.

**Límites de las compuertas en r1:**
- G2 usa oEmbed de YouTube (público + incrustable), no `videos.list`: no hay clave de la API de YouTube.
- G4 confía en el `idioma` que declara el generador; no se detecta el idioma real.
- G3 comprueba la procedencia contra el log; la auditoría contra la transcripción no es parte del checker porque las
  transcripciones no viven en el repo.

## Costo y tiempo de generación (medidos en la transcripción de cada subagente)
| Tema | WebSearch | WebFetch | Bash** | Tokens | Salida | Min activos | Min de reloj | USD modelo |
|---|---|---|---|---|---|---|---|---|
| T01 | 43 | 4 | 17 | 5.2 M | 64 k | 32 | 32 | 2.07 |
| T02 | 34 | 5 | 25 | 5.4 M | 80 k | 40 | 40 | 2.26 |
| T03 | 47 | 0 | 15 | 4.0 M | 72 k | 11 | 11 | 1.55 |
| T04 | 12 | 0 | 14 | 1.8 M | 28 k | 5 | 5 | 0.65 |
| T05 | 33 | 7 | 22 | 5.3 M | 90 k | 47 | 1,105 | 2.44 |
| T06 | 37 | 18 | 20 | 6.6 M | 85 k | 41 | 1,099 | 2.30 |
| T07 | 35 | 3 | 14 | 3.2 M | 45 k | 34 | 34 | 1.47 |
| T08 | 30 | 0 | 30 | 5.0 M | 72 k | 28 | 1,092 | 1.98 |
| T09 | 29 | 7 | 23 | 4.4 M | 61 k | 13 | 13 | 1.38 |
| T10 | 35 | 13 | 47 | 12.3 M | 98 k | 26 | 26 | 2.73 |
| T11 | 50 | 4 | 13 | 4.3 M | 84 k | 13 | 13 | 1.69 |
| T12 | 33 | 20 | 24 | 5.9 M | 75 k | 13 | 13 | 1.77 |
| T13 | 34 | 2 | 25 | 4.9 M | 65 k | 16 | 16 | 1.62 |
| T14 | 41 | 8 | 20 | 5.2 M | 85 k | 16 | 16 | 1.82 |
| **Promedio** | **35.2** | **6.5** | | **5.2 M** | | **24** | | **1.84** |

- **Tokens:** suma de entrada, escritura y lectura de caché, y salida, de todas las peticiones del subagente; casi todo es
  lectura de caché del propio bucle.
- **USD modelo:** precios de lista de `claude-sonnet-5-5` por millón: entrada 2, salida 10, lectura de caché 0.10 y
  escritura de caché de 5 min a 1.25 × la entrada (2.50). No incluye el costo de las búsquedas web, ni al orquestador,
  ni a los jueces. Total de las 14 rutas: 25.73 USD.
- **Minutos activos:** suma de los intervalos entre eventos de la transcripción, con tope de 10 min por intervalo. T05,
  T06 y T08 tienen ~18 h de reloj por una pausa de la sesión, que no fue trabajo. Su `costo_generacion.segundos`
  (~65,900 s, medido con `date +%s` por el agente) es engañoso; vale esta tabla.
- \*\* Bash = sobre todo metadatos de video (oEmbed, página del video) y extracción de PDF; no es fuente de URLs.
- Contra la meta de fase 2 (≤ 0.05 USD por ruta), el agente libre cuesta ~37 veces más en modelo.

## Lo que esta ronda no probó
- **Entrada por fotos:** `evals/inputs/T02/` y `evals/inputs/T07/` no existen. T02 usó el programa público de Bases de
  Datos ISC 2020 de ESCOM (el PDF dice ESCOM/UPIIZ); T07 usó el programa público de Química IV del CCH-UNAM.
- **Calibración del juez** (§5) y acuerdo entre jueces.
- **Contenido de los videos:** ni generadores ni jueces los vieron; solo título, canal, descripción y señales.
