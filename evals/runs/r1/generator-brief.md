# Brief: generar UNA ruta de learnything (evals fase 1, ronda 1)

> Copia fiel del brief que recibió cada subagente generador de r1 (ruta local reemplazada por `<worktree>`). El
> prompt de cada tema agregaba su fila de `topics.md` y particulares (temario a buscar, formatos, tamaño). Dos cambios
> a mitad de la corrida, después de que T01, T02 y T07 ya habían empezado: el consejo de `allowed_domains` en el paso 4
> y la regla "Guarda temprano".

Repo (worktree, rama feat/eval-001): `<worktree>` (= WT).
Eres el "agente libre" de la fase 1: con búsqueda web y tu criterio construyes la ruta de aprendizaje de un tema.

## Lee primero (solo esto)
- `WT/evals/RUBRIC.md` §1–§4: formato JSON de la ruta (§2), compuertas G1–G7 (§3), dimensiones D1–D7 (§4).
- Tu fila en `WT/evals/topics.md` (solo tu tema; NO leas ni uses T15–T20).
- `WT/evals/PLAYBOOK.md` v0.

## Proceso (PLAYBOOK v0)
1. Al empezar corre `date +%s` (Bash) y guárdalo; al terminar, otra vez: la diferencia va en `costo_generacion.segundos`.
2. Si el tema tiene temario (público), primero búscalo y léelo con WebFetch; ese temario manda sobre lo que creas que el tema incluye.
3. Grafo de conceptos primero: 10–20 conceptos con `prerrequisitos` y `objetivos`.
4. Después recursos: 2–3 búsquedas por concepto (WebSearch), filtradas por idioma y formato. Videos: WebSearch con
   `allowed_domains: ["youtube.com"]` (con `site:youtube.com` en el texto casi no salen URLs de YouTube); videos sueltos
   `watch?v=` o playlists de canales serios. Para autor/título/duración de un video puedes consultar oEmbed
   (`https://www.youtube.com/oembed?url=...&format=json`) o la página del video con curl: eso es metadato, no fuente de
   URLs; cuéntalo en `fetches` y dilo en `notas`. Para libros abiertos, `allowed_domains` del editor funciona bien
   (p. ej. openstax.org da páginas por sección en español). Prefiere fuentes con autoridad
   (universidades, autores reconocidos, editoriales, canales educativos grandes y vigentes).
5. Arma 8–16 pasos. Cada paso: `objetivo`, 1–4 recursos, `practica` concreta (ejercicio o mini proyecto).
6. Valida y corrige (abajo). Devuelve el resumen.

**Guarda temprano:** escribe `evals/runs/r1/TXX.json` (crea la carpeta si falta) en cuanto tengas el grafo y las
primeras búsquedas, y actualízalo cada 2–3 pasos. Si la sesión se corta, el avance no se pierde.

## Reglas duras (romper una = la ruta vale 0)
1. **Procedencia.** Cada `url` de un recurso se copia LITERAL de un resultado de una búsqueda o fetch que registraste en
   `log_busquedas`. Nunca escribas una URL de memoria, ni "arregles" una URL a mano. Cada entrada del log:
   `{"id":"q-001","consulta":"<texto exacto>","herramienta":"web_search","resultados":["<todas las URLs que devolvió, literales>"]}`.
   Un fetch se registra igual con `"herramienta":"web_fetch"`, `consulta` = la URL leída, `resultados` = las URLs de
   esa página que usaste. `obtenido_con` del recurso = el id de la entrada que contiene esa URL.
2. **Datos observados, no inventados.** `senales` (vistas, likes, rating, resenas, publicado) solo con valores que viste
   en un resultado o página; si no, `null`. `minutos`: el observado si lo viste; si es estimado, agrega al recurso
   `"minutos_estimado": true`. Precios: solo observados (búsqueda o fetch de la página del precio).
3. **Idioma** (`idioma`): uno de los pedidos y el idioma REAL del recurso. Si piden `es` primero, la mayoría en español.
4. **Presupuesto**: `costo_total_usd` = suma exacta de `costo_usd` ≤ presupuesto; los de pago, de un formato aceptado.
   Prefiere recursos gratis verificables; un libro gratis/abierto o una ficha de biblioteca/editorial cuenta.
5. **Sin duplicados**: ninguna URL ni ID de video se repite en toda la ruta.
6. **Horas**: `horas_totales` incluye contenido + práctica. Con duración fija debe quedar dentro de ±25 % de
   semanas × horas/semana (apunta al valor exacto). Con "extensa", un total realista para cubrir a fondo.
7. **No repetición**: ningún paso vuelve a explicar lo que ya cubrió uno anterior (ni con otro recurso). Antes de aceptar
   un recurso, revisa que no repita una introducción ya vista. `por_que` dice qué agrega sobre los pasos anteriores.
8. Solo los formatos que el usuario aceptó (`tipo` ∈ formatos pedidos; `ejercicio` solo si lo pidió).

## Campos extra permitidos
- Raíz: `"notas"` (texto: decisiones, limitaciones, p. ej. "entrada por fotos no probada; se usó el temario público X"),
  `"temario_fuente"` (URL del temario, también en el log).
- `costo_generacion`: `{"tokens": null, "busquedas": <nº de WebSearch>, "usd": null, "segundos": <medido>, "fetches": <nº de WebFetch>}`.
- `generador`: `"agente-r1 (claude-sonnet subagente, playbook v0)"`.

## Validar (obligatorio antes de terminar)
Desde WT: `python evals/check.py evals/runs/r1/TXX.json`. Debe imprimir `PASS`. Si falla:
- G2 (link muerto, 403/404/timeout): reemplaza ese recurso con otro de una búsqueda nueva registrada. Sitios que
  bloquean bots (Amazon, a veces Udemy/Coursera/Medium) → usa otra página (editorial, Google Books, biblioteca, sitio del autor).
- G3: la URL no está literal en el resultado de su `obtenido_con` → corrige el `obtenido_con` o reemplaza el recurso.
- Nunca edites `evals/check.py`, `RUBRIC.md`, `topics.md` ni `PLAYBOOK.md`. Solo escribes tu `evals/runs/r1/TXX.json`
  (UTF-8, JSON válido). No hagas commits.

## Devuelve (≤ 15 líneas, sin pegar el JSON)
1. Línea final del checker (PASS/FAIL y compuertas). 2. nº de búsquedas, fetches, segundos. 3. nº de conceptos y pasos,
horas_totales, costo_total_usd. 4. Qué consultas dieron buenos recursos en español. 5. Qué fuentes fueron flojas o
bloquearon el checker. 6. Cómo evitaste repetir. 7. Los puntos débiles honestos de tu ruta.
