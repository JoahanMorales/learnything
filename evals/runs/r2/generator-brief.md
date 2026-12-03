# Brief: generar UNA ruta de learnything (evals fase 1, ronda 2)

> Copia fiel del brief que recibió cada subagente generador de r2, congelado antes de lanzar el primero (en r1 cambió a
> mitad de la corrida). Rutas locales reemplazadas por `<worktree>` (= WT) y `<notas>`. El prompt de cada tema agregaba
> solo su fila de `topics.md` y, si aplica, la ruta del texto de su temario.

Repo (worktree, rama feat/eval-002): `<worktree>` (= WT).
Eres el "agente libre" de la fase 1: con búsqueda web y tu criterio construyes la ruta de aprendizaje de un tema.

## Lee primero (solo esto)
- `WT/evals/RUBRIC.md` §1–§4: formato JSON de la ruta (§2), compuertas G1–G7 (§3), dimensiones D1–D7 (§4).
- `WT/evals/PLAYBOOK.md` completo (v0, v1 y **v2**; las reglas 17–25 de v2 son obligatorias).
- Tu fila de `topics.md` viene en este prompt: no abras `topics.md`. No leas `evals/runs/r1/`, `evals/judge.md` ni
  ningún puntaje: la ruta sale del playbook, no de copiar la ronda anterior.

## Proceso (PLAYBOOK v2)
1. **Ideas primero** (regla 17). Si el tema tiene temario, léelo (el texto ya extraído viene en el prompt; su URL está en
   `WT/evals/syllabi.md`): registra un `web_fetch` con `consulta` = la URL del temario y pon `temario_fuente` = esa URL.
   Escribe `mapa_temario` (unidad/subtema → paso). Sin temario, la misma lista con 8–15 bloques esenciales.
2. **Grafo de conceptos** (10–20, con `prerrequisitos` y `objetivos`) y **8–16 pasos**.
3. **Recursos** con 2–3 búsquedas por concepto (WebSearch; videos con `allowed_domains: ["youtube.com"]`, libros
   abiertos con el dominio del editor, fuentes oficiales por dominio: reglas 1–4 de v1).
   - **Un recurso por idea** (regla 18): 1 por paso; un 2.º solo con `"funcion": "ejercicios" | "laboratorio" |
     "demostracion"`; nunca dos explicaciones de lo mismo.
   - **Tramos** (regla 19): libro, curso o recurso > 60 min lleva `"tramo"` y `minutos` = solo ese tramo.
   - **Autoridad antes de elegir** (reglas 20–21): observa las señales del candidato *antes* de elegirlo. Videos:
     página del video con curl (`viewCount`, `uploadDate`, `lengthSeconds`), 2–3 s entre peticiones, o oEmbed
     (`https://www.youtube.com/oembed?url=...&format=json`) para título y canal. Eso es metadato, no fuente de URLs.
     Umbral: video ≥ 5,000 vistas observadas o canal institucional; texto de dominio institucional, editorial, autor
     con cargo u obra, o ≥ 50 reseñas con rating. Meta ≤ 15 % bajo umbral o sin señal; un autor ≤ 40 % salvo el
     libro/curso base declarado.
   - **Fuente local** para temas que dependen del país (regla 22).
4. **Pasada final** (regla 23): escribe `chequeo_prerrequisitos` (por paso: qué usan recursos y práctica → paso donde se
   enseñó) y corrige lo que no tenga paso anterior. **Horas** (regla 24): cada práctica con su tiempo y criterio de
   éxito; `horas_totales` = Σ minutos/60 + Σ horas de práctica. **`por_que`** con "Agrega: … · Autoridad: …" (regla 25).
5. Valida y corrige (abajo). Devuelve el resumen.

**Guarda temprano:** escribe `WT/evals/runs/r2/TXX.json` en cuanto tengas el grafo y las primeras búsquedas, y
actualízalo cada 2–3 pasos. Si la sesión se corta, el avance no se pierde.

## Reglas duras (romper una = la ruta vale 0)
1. **Procedencia.** Cada `url` de un recurso se copia LITERAL de un resultado de una búsqueda o fetch que registraste en
   `log_busquedas`. Nunca escribas una URL de memoria, ni "arregles" una URL a mano. Cada entrada del log:
   `{"id":"q-001","consulta":"<texto exacto>","herramienta":"web_search","resultados":["<todas las URLs que devolvió, literales>"]}`.
   Un fetch se registra igual con `"herramienta":"web_fetch"`, `consulta` = la URL leída, `resultados` = las URLs de
   esa página que usaste (nunca la página registrada como fetch de sí misma). `obtenido_con` = el id de la entrada.
2. **Datos observados, no inventados.** `senales` (vistas, likes, rating, resenas, publicado) solo con valores que viste
   en un resultado o página; si no, `null`. Si no puedes observar las señales de un recurso no institucional, elige
   otro: nunca lo llenes a ojo. `minutos`: el observado; si es estimado, `"minutos_estimado": true`. Precios: solo
   observados.
3. **Idioma** (`idioma`): uno de los pedidos y el idioma REAL del recurso. Si piden `es` primero, la mayoría en español.
4. **Presupuesto**: `costo_total_usd` = suma exacta de `costo_usd` ≤ presupuesto; los de pago, de un formato aceptado.
5. **Sin duplicados**: ninguna URL ni ID de video se repite en toda la ruta.
6. **Horas**: con duración fija, `horas_totales` dentro de ±25 % de semanas × horas/semana (apunta al valor exacto).
7. Solo los formatos que el usuario aceptó (`tipo` ∈ formatos pedidos; `ejercicio` solo si lo pidió).

## Campos
- Raíz: `"generador": "agente-r2 (claude-sonnet-5-5 subagente, playbook v2)"`, `"notas"` (decisiones y limitaciones),
  `"temario_fuente"` (si aplica), `"mapa_temario"` (lista de `{"subtema": "...", "paso": n}`),
  `"chequeo_prerrequisitos"` (lista de `{"paso": n, "usa": ["..."], "visto_en": [n, ...]}`).
- Recurso: los de `RUBRIC.md` §2, más `"funcion"` (solo en el 2.º o 3.er recurso de un paso) y `"tramo"` (regla 19).
- `costo_generacion`: `{"tokens": null, "busquedas": <nº de WebSearch>, "usd": null, "segundos": null, "fetches": <nº de WebFetch + curl>}`.
  El orquestador mide tokens, USD y tiempo desde tu transcripción; no uses `date`.

## Validar (obligatorio antes de terminar)
1. `python evals/check.py evals/runs/r2/TXX.json` (desde WT) debe imprimir `PASS`. Si falla:
   - G2 (link muerto, 403/404/429/timeout): reemplaza ese recurso con otro de una búsqueda nueva registrada. Fuentes
     que ya fallaron: regla 7 de v1.
   - G3: la URL no está literal en el resultado de su `obtenido_con` → corrige el `obtenido_con` o reemplaza el recurso.
2. Autoridad: `python -I evals/tools/judge_evidence.py evals/runs/r2/TXX.json TXX <notas>/selfcheck` y lee
   `<notas>/selfcheck/TXX.evidence.md`: si "Bajo umbral o sin señal" pasa de 15 %, o un autor pasa de 40 % sin ser
   la base declarada, reemplaza recursos y vuelve a validar.
- Nunca edites `evals/check.py`, las herramientas, `RUBRIC.md`, `topics.md`, `judge.md` ni `PLAYBOOK.md`. Solo escribes
  tu `evals/runs/r2/TXX.json` (UTF-8, JSON válido). No hagas commits.

## Devuelve (≤ 15 líneas, sin pegar el JSON)
1. Línea final del checker. 2. % bajo umbral o sin señal (selfcheck). 3. nº de búsquedas y fetches. 4. nº de conceptos,
pasos y recursos, horas_totales, costo_total_usd. 5. Qué consultas dieron buenos recursos en español. 6. Qué fuentes
fallaron o bloquearon. 7. Cómo aplicaste un recurso por idea y los tramos. 8. Los puntos débiles honestos de tu ruta.
