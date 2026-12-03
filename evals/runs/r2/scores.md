# Ronda r2 · fase 1 · agente libre · temas de desarrollo T01–T14

- **Fecha:** 2026-12-02 · **Playbook:** v2 (reglas 17–25; esta ronda deja pendiente v3) · **Rúbrica:** v1 sin cambios.
- **Generador:** `agente-r2`, un subagente `claude-sonnet-5-5` por tema con WebSearch/WebFetch y el brief congelado
  `generator-brief.md`, el mismo texto para los 14 temas: solo cambian la fila y, en T01, T02, T07 y T13, el temario
  fijado (`evals/syllabi.md`). Se lanzaron de a 3 a la vez, coordinados por dos sesiones `claude-opus-5-5`: la 1.ª
  llegó al tope de 30 subagentes y pasó a la 2.ª con T01–T09 listas.
- **Juez:** `evals/judge.md` **v1**, la misma configuración que recalificó r1 (`runs/r1/scores-judge-v1.md`):
  `claude-sonnet-5-5`, una instancia nueva por ruta, ruta a ciegas con código opaco y la evidencia de
  `evals/tools/judge_evidence.py`. Ninguna instancia de juez generó rutas ni usó el asesor. **Sin calibrar contra el
  humano** (`RUBRIC.md` §5 sigue pendiente).
- **Salidas:** `judge-v1/TXX.md` (conteos y justificación), `judge-v1/TXX.evidence.md` (lo que vio el juez),
  `judge-v1/codes.json` (código ciego → ronda/tema, r1 y r2), `judge-v1/retest/` (recalificaciones).
- **Prueba final (T15–T20):** no se tocó.

## Resultado
**r2 = 77.6 / 100 en 13 temas** (T01–T13). **r1 con el mismo juez y los mismos 13 temas = 58.1** → **+19.5**.
r1 en sus 14 temas daba 57.4; ese número **no** se compara con el de r2, porque a r2 le falta T14 (abajo).

**T14 no se generó.** Un clasificador de seguridad cortó al generador mientras escribía los pasos de práctica de
explotación y escalada de privilegios. La ruta no se volvió a lanzar, ni más suave ni armada por el orquestador desde
el log de búsquedas: eso habría rodeado el corte, roto el brief congelado y dejado la ruta sin transcripción para la
auditoría de procedencia. Si T14 sigue en el set de desarrollo, y cómo, lo decide el humano (ver §Lecciones).

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | r2 | r1 (juez v1) | Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 Cálculo diferencial | 2 | 1 | 3 | 4 | 4 | 4 | 4 | 73.8 | 66.2 | +7.5 |
| T02 Bases de datos | 2 | 3 | 3 | 3 | 3 | 3 | 4 | 71.2 | 51.2 | +20.0 |
| T03 Nube y DevOps | 2 | 2 | 3 | 3 | 2 | 3 | 4 | 65.0 | 58.8 | +6.2 |
| T04 Fotografía con celular | 3 | 3 | 2 | 3 | 4 | 3 | 4 | 73.8 | 68.8 | +5.0 |
| T05 Inglés para entrevistas | 3 | 2 | 3 | 4 | 3 | 3 | 4 | 77.5 | 65.0 | +12.5 |
| T06 Finanzas personales | 3 | 3 | 3 | 4 | 4 | 3 | 4 | 83.8 | 67.5 | +16.2 |
| T07 Química orgánica | 3 | 2 | 3 | 4 | 3 | 4 | 4 | 80.0 | 51.2 | +28.8 |
| T08 Guitarra acústica | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 96.2 | 66.2 | +30.0 |
| T09 Diseño UX/UI | 4 | 3 | 2 | 4 | 3 | 3 | 4 | 81.2 | 48.8 | +32.5 |
| T10 Historia de México s. XX | 3 | 4 | 3 | 4 | 3 | 3 | 4 | 85.0 | 76.2 | +8.8 |
| T11 Machine learning | 2 | 2 | 2 | 3 | 3 | 4 | 4 | 65.0 | 46.2 | +18.8 |
| T12 Cocina y nutrición | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 76.2 | 50.0 | +26.2 |
| T13 Estadística (FCPyS) | 3 | 2 | 3 | 4 | 3 | 4 | 4 | 80.0 | 38.8 | +41.2 |
| T14 Ciberseguridad y CTF | — | — | — | — | — | — | — | no generada | 48.8 | — |
| **Promedio (13 temas)** | **2.85** | **2.54** | **2.85** | **3.62** | **3.23** | **3.38** | **4.00** | **77.6** | **58.1** | **+19.5** |
| r1, 13 temas | 2.46 | 2.00 | 2.00 | 1.92 | 3.00 | 2.77 | 3.38 | 58.1 | | |
| **Δ por dimensión** | **+0.38** | **+0.54** | **+0.85** | **+1.69** | **+0.23** | **+0.62** | **+0.62** | | | |

Tabla generada con `python -I -X utf8 evals/tools/score_table.py evals/runs/r2/judge-v1/codes-13.json
"evals/runs/{round}/judge-v1" r2 r1`. `codes-13.json` es el mapa ciego sin T14 de ninguna ronda. Con `codes.json`
(el mapa completo) el script compara 13 rutas de r2 con 14 de r1 (57.4), y esa comparación no vale. Sin `-X utf8`,
la consola de Windows corta el script en la "Δ".
Puntaje = Σ (Dn / 4 × peso), pesos D1 20 · D2 15 · D3 20 · D4 20 · D5 10 · D6 10 · D7 5.

**Todos los temas suben.** Las subidas más grandes son T13 (+41.2), T09 (+32.5), T08 (+30.0) y T07 (+28.8). Las más chicas
son T04 (+5.0), T03 (+6.2) y T01 (+7.5).

## Ruido del juez y umbral de cambio
La regla fijada en r1 dice que una diferencia menor a **2 puntos** en el promedio, o menor a **0.2** en una dimensión,
no cuenta como cambio. Con ella, **cambian de verdad el promedio y las 7 dimensiones**; la de menor margen es D5
(+0.23).

r2 se recalificó en los mismos tres temas que r1, con instancias nuevas, el mismo prompt y la misma evidencia
(`judge-v1/retest/`):

| Tema | 1.ª | 2.ª | Δ | Dimensiones distintas |
|---|---|---|---|---|
| T02 | 71.2 | 71.2 | 0 | ninguna |
| T08 | 96.2 | 80.0 | −16.2 | D1 −1, D2 −1, D3 −1, D5 −1 |
| T11 | 65.0 | 72.5 | +7.5 | D3 +1, D5 +1 |

**En r2 el ruido es mayor que en r1.** Uniendo las 6 parejas de r1 y r2:
- 32 de 42 notas por dimensión coinciden y todas las diferencias son de 1 punto; |Δ| medio 0.24 por dimensión.
- Por ruta, |Δ| medio 4.8 puntos y máximo 16.2. En T08 el 2.º juez contó como violación tocar antes de afinar y las
  lecciones de una serie sin sus lecciones previas; el 1.º lo vio y no lo contó.
- De ahí sale una desviación de ≈ 5.4 puntos por calificación. El error estándar de la diferencia entre dos promedios
  de 13 rutas es ≈ 2.1 puntos, y ≈ 0.14 por dimensión.

El umbral de 2 / 0.2 queda en ≈ 1 error estándar: es corto. **Para r3 conviene subirlo a 4 puntos y 0.3 por dimensión**
(≈ 2 errores estándar). Con ese umbral el resultado de r2 casi no cambia: +19.5 y 6 de 7 dimensiones siguen siendo
cambio real, y solo D5 (+0.23) queda dentro del ruido. Si se usan las 2.as notas en T08 y T11, r2 da 76.9 (+18.8).

**Diferencias de prompt entre r1 y r2:**
- El paréntesis del temario en la 1.ª calificación de T02 citó la URL del PDF y no el texto de r1 ("…las fotos reales
  aún no existen"). La recalificación usó el texto de r1 y dio la misma nota (71.2), así que no se ve efecto.
- En T07 y T13 el texto es idéntico al de r1.

## Por qué +19.5 no es todavía +19.5 de calidad
Antes de leer este número como mejora de las rutas, hay tres reservas:
1. **La ruta a ciegas no está tan a ciegas.** `judge_evidence.py` quita `generador`, `notas`, costo y log, pero deja
   los campos que v2 introdujo: `mapa_temario`, `chequeo_prerrequisitos`, `funcion`, `tramo` y los `por_que` con
   "Agrega: … · Autoridad: …". El juez puede saber que es una ruta de v2, y además lee comprobaciones que escribió
   el propio generador. El juez de T13 escribe que "la tabla `chequeo_prerrequisitos` coincide con lo que leí".
2. **v2 se escribió con las reglas de conteo de v1 a la vista.** Hay un riesgo de Goodhart:
   - Un 2.º recurso con `funcion` declarada no cuenta en D3.
   - La fórmula "Agrega:" ataca justo lo que mide D6.
   - El generador validó D4 con el mismo script que lee el juez.
   - Todas las prácticas traen "Éxito:", que es lo que cuenta D7.
   Parte de la subida mide conformidad con la forma que el juez cuenta. Los jueces sí siguieron restando cuando el
   contenido no respaldaba la forma: el `por_que` de T09 decía "único dueño" y aun así cuenta D3, y en T05, T07 y T13
   las prácticas piden términos que ningún recurso enseña (D2).
3. **El juez sigue sin calibrar** (§5). Antes de r3, el paso que más vale es que el humano califique 5 rutas a mano: es
   lo único que dice cuánto de los +19.5 ve una persona.

Además, D4 es un porcentaje y las rutas de r2 traen la mitad de recursos que r1 (18.3 contra 36.1 por ruta), así que
llegar a "≤ 10 % bajo umbral" es más fácil.

## Qué ayudó y qué no (por regla de PLAYBOOK v2)
| Regla v2 | Dimensión | r1 → r2 | Veredicto | Evidencia en los jueces |
|---|---|---|---|---|
| 20–21 autoridad con umbral, señales observadas, auto-chequeo | D4 | 1.92 → 3.62 | **ayudó mucho** | p ≤ 10 % en 13 de 13; 0 recursos falsos. Pero 5 de 13 pierden −1 por vigencia (T02 MySQL 2013/2016, T03 GitHub Actions 2020, T04 2018/2020, T11 StatQuest 2018, T12 NOM-051 2020): el umbral de vistas empuja a videos viejos y populares |
| 18 un recurso por idea · 19 tramos | D3 | 2.00 → 2.85 | **ayudó** | r ≤ 0.15 en 10 de 13. Las repeticiones que quedan están dentro de un mismo curso base (T09 certificado de Google, T11 módulo de Inria de 6 h) o en videos de "básicos aplicados" (T04) |
| 25 `por_que` en dos partes | D6 | 2.77 → 3.38 | **ayudó** | g ≤ 15 % en 13 de 13; los genéricos se concentran en recursos que solo describen el contenido |
| 24 la práctica carga las horas | D7 / D5 | 3.38 → 4.00 / 3.00 → 3.23 | **ayudó en D7, riesgo en D5** | 100 % de prácticas con criterio en 13 de 13. El contenido es 6–34 % de las horas (mediana 21 %). T03 pierde D5 por "extensa" con 8.6 h de contenido; T05 87 % práctica autoevaluada; T07 y T13 minutos de lectura cortos para lo asignado |
| 23 pasada final de prerrequisitos escrita | D2 | 2.00 → 2.54 | **ayudó poco; sigue débil** | El chequeo lo declara el generador y no comprueba que el recurso enseñe lo que dice. Violaciones: T01 4 (secciones de OpenStax saltadas, 4.3, 5.1, 5.3, y optimización sin recurso); T03 3 (app con pruebas y SQL nunca enseñados); T07 3 (nomenclatura de halogenuros en ningún recurso); T13 2 (prueba de significancia de r) |
| 17 mapa temario → pasos | D1 | 2.46 → 2.85 | **ayudó poco** | El mapa es del generador y deja fuera subtemas: T02 no lista 1.1.4 ni 5.3.2 del temario. Con el tope de 16 pasos y un recurso por paso se recorta cobertura: T01 sin 4.10, 6.1, 6.5 y 6.6; T03 sin balanceo, autoscaling ni CD; T11 sin SVM ni RNN |
| 22 fuente local | D4 / D1 | — | ayudó donde aplica | T06: 14 de 17 recursos de instituciones mexicanas (CONDUSEF, Banxico, CONSAR, IPAB, SAT) |

**Lo más débil ahora:** D2 secuencia 2.54, D1 cobertura 2.85 y D3 2.85 (juntas pesan 55 %). Los temas más bajos son
T03 (65.0), T11 (65.0), T02 (71.2), T01 y T04 (73.8).

## Compuertas y auditoría (`python evals/check.py evals/runs/r2` → ALL PASS, 13 rutas)
| Tema | Procedencia auditada* | Pasos | Recursos | % es | Horas | % contenido | Costo ruta USD |
|---|---|---|---|---|---|---|---|
| T01 | 20/20 | 16 | 20 | 100 | 48.0 | 22 | 0 |
| T02 | 20/20 | 14 | 20 | 100 | 49.9 | 22 | 0 |
| T03 | 22/22 | 16 | 22 | 64 | 94.1 | 9 | 0 |
| T04 | 10/10 | 10 | 10 | 100 | 6.0 | 23 | 0 |
| T05 | 20/20 | 15 | 20 | 5 | 47.9 | 9 | 0 |
| T06 | 17/17 | 15 | 17 | 100 | 18.1 | 20 | 0 |
| T07 | 20/22 + 2 rastreadas | 16 | 22 | 100 | 24.0 | 18 | 0 |
| T08 | 14/14 | 13 | 14 | 100 | 40.1 | 6 | 0 |
| T09 | 15/15 | 13 | 15 | 80 | 60.0 | 21 | 0 |
| T10 | 15/15 | 15 | 15 | 100 | 24.1 | 34 | 0 |
| T11 | 17/17 | 16 | 17 | 12 | 111.2 | 27 | 0 |
| T12 | 16/16 | 16 | 16 | 100 | 12.0 | 21 | 0 |
| T13 | 32/32 | 16 | 32 | 100 | 60.0 | 18 | 0 |

\* `python -I evals/tools/audit_provenance.py <ruta> <transcripción del generador> evals`: cada URL se busca literal en
las respuestas de WebSearch/WebFetch de la transcripción, no en el log que escribió el agente.
- **T07:** `watch?v=wTRGiQU-NNM` (paso 1) y `watch?v=4Is5YjTHavI` (paso 3) están literales en el PDF oficial del temario
  del CCH (líneas 545 y 561 del texto extraído por el orquestador del PDF bajado con curl). Están registrados como el
  `web_fetch` del temario. Es el mismo caso que T10 en r1 ("19/21 + 2 rastreadas"): no se reemplazan.
- **T09:** el curso de Coursera va con `costo_usd` 0 porque la página dice "Enroll for free" (auditar sin certificado).
  El precio no se observó más allá de eso; si el humano quiere el certificado, el costo sube. G5 pasa igual: el
  presupuesto es de 60.
- `% contenido` = Σ minutos de recursos / horas totales. El checker lo avisa en cada ruta: el resto es práctica.

## Costo y tiempo
**Generación**, medida en la transcripción de cada subagente:
- **USD Sonnet:** `evals/tools/gen_stats.py`, precios de lista de `claude-sonnet-5-5`.
- **USD asesor:** llamadas del subagente a la herramienta de asesor (`claude-opus-5-5`, entrada 4 y salida 20 por
  millón). `gen_stats.py` no las ve: van en `usage.iterations`, con tipo `advisor_message`. Se miden con
  `evals/tools/advisor_cost.py` (nuevo en r2).

| Tema | WebSearch | Tokens | Salida | Min activos | USD Sonnet | USD asesor | USD total |
|---|---|---|---|---|---|---|---|
| T01 | 25 | 3.2 M | 92 k | 15 | 1.68 | 0.00 | 1.68 |
| T02 | 34 | 10.4 M | 128 k | 26 | 2.95 | 1.02 | 3.97 |
| T03 | 33 | 5.3 M | 87 k | 17 | 1.87 | 0.85 | 2.72 |
| T04 | 15 | 3.0 M | 43 k | 10 | 1.00 | 0.00 | 1.00 |
| T05 | 40 | 9.5 M | 99 k | 22 | 2.43 | 0.93 | 3.36 |
| T06 | 27 | 7.5 M | 80 k | 20 | 2.02 | 0.99 | 3.01 |
| T07 | 30 | 7.7 M | 97 k | 21 | 2.31 | 1.29 | 3.60 |
| T08 | 21 | 3.6 M | 46 k | 15 | 1.14 | 0.76 | 1.90 |
| T09 | 27 | 7.2 M | 84 k | 20 | 2.02 | 0.89 | 2.91 |
| T10 | 35 | 7.2 M | 90 k | 22 | 2.17 | 1.00 | 3.17 |
| T11 | 33 | 5.6 M | 87 k | 19 | 1.93 | 1.60 | 3.53 |
| T12 | 21 | 6.9 M | 77 k | 18 | 1.88 | 0.87 | 2.75 |
| T13 | 38 | 7.8 M | 118 k | 25 | 2.53 | 0.00 | 2.53 |
| **Promedio** | **29.2** | **6.5 M** | | **19** | **1.99** | **0.78** | **2.78** |

- **Contra r1:** r1 reportó 1.84 USD Sonnet por ruta (1.84 también en los 13 temas comunes). Sus generadores también
  llamaron al asesor (7 de 14, 6.41 USD en total, 0.46 por ruta), que r1 no contó. Comparable: **r1 2.30 → r2 2.78 USD
  por ruta** (+21 %), con la mitad de recursos por ruta. El costo extra es observar señales antes de elegir: 41–147
  fetches por ruta, casi todos metadatos de video con curl.
- **Intento fallido de T14:** 1.75 USD Sonnet, sin ruta.
- **Tiempo:** 19 min activos por ruta (r1: 24). `costo_generacion` de cada `TXX.json` trae tokens, USD, USD del asesor
  y segundos activos medidos.
- **Contra la meta de fase 2** (≤ 0.05 USD por ruta): ~56 veces más.

**Calificar:** 13 rutas por 4.06 USD (0.21–0.44, media **0.31 USD por ruta**, 1–2 min cada una). Recalificaciones:
0.94 USD. En r1 con juez v1 fue 0.39 por ruta.

## Regla de alto (`RUBRIC.md` §6.3)
Se para cuando dos vueltas seguidas no suben el promedio de desarrollo, o al llegar a 5 vueltas. r2 sube +19.5 sobre
r1, muy por encima del ruido con cualquiera de los dos umbrales. Van 0 vueltas sin subir y 2 de 5 vueltas, así que **la
regla no se dispara: toca r3, no la prueba final.**

## Lecciones para r3
Están en `PLAYBOOK.md` §"Pendiente para v3", sin aplicar. En orden de peso:
1. **D1 cobertura · el tope de pasos recorta.** Con un recurso por paso y 8–16 pasos se pierden bloques (T01 U6, T03
   balanceo y CD, T11 SVM y RNN, T02 cuatro subtemas). El tope debe crecer con las horas, o un paso debe poder cubrir
   2–3 ideas con un recurso cada una. El mapa copia **todos** los subtemas del temario, palabra por palabra, y la
   cobertura llega al 100 % antes de cerrar.
2. **D2 secuencia · el chequeo debe apuntar al recurso, no al paso.** Por cada cosa que usa la práctica, citar la
   sección o el minuto del recurso que la enseña; si no hay, se agrega el recurso o se quita de la práctica. No saltar
   secciones de libro de las que dependen las citadas (T01 4.3, 5.1, 5.3; T13 13.2).
3. **D5 · piso de contenido.** El contenido baja a 6–34 % de las horas. Un piso de ≥ 25–30 %, y en temas "extensa"
   recursos con profundidad: Kubernetes con videos de 5–13 min no es "a fondo".
4. **D4 · vigencia junto con autoridad.** Un recurso técnico de más de 6 años lleva razón escrita o se cambia (5 de 13
   rutas perdieron −1). Las vistas de un video viejo no lo hacen vigente.
5. **Fuentes universitarias válidas descartadas** (T02 descartó uv.mx y unrc.edu.ar porque el auto-chequeo no las
   reconoce). El brief debe decir que el juez reclasifica con un hecho escrito (lo hizo con UGR, CONEVAL, Inria y
   Grandes Maestros UNAM). Si se amplía la lista institucional de `judge_evidence.py` (`edu.*`, `ac.*`, dominios
   universitarios, organismos como CONEVAL), cambia la evidencia del juez: eso es juez v1.1 y obliga a recalificar r1
   y r2.
6. **Minutos estimados** en casi todos los artículos (`minutos_estimado`): medir con el conteo de palabras de la página
   y decirlo, o preferir recursos con duración publicada.
7. **Mezcla de formatos real.** T02 marcó como "libro" una tesis, apuntes y un manual, y no puso ningún recurso
   `ejercicio`; T10 tiene 12 videos y 3 libros. Cada formato pedido necesita al menos una instancia real.
8. **Del lado del juez** (cambios del humano o de una v2 del juez, no del playbook):
   - quitar de la ruta a ciegas los campos autodeclarados (`mapa_temario`, `chequeo_prerrequisitos`), o pedir que se
     verifiquen y no se lean como hechos;
   - subir el umbral de cambio a 4 puntos / 0.3;
   - calibrar con 5 rutas a mano antes de calificar r3.
9. **T14:** decisión del humano. Opciones: mantenerlo con la práctica redactada al nivel de "qué laboratorio o
   plataforma completar y con qué criterio", reemplazar el tema o sacarlo del set de desarrollo. Cambiar `topics.md` o
   la rúbrica le toca al humano.
