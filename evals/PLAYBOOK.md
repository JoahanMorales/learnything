# Playbook · cómo generar una ruta

El manual que el agente libre escribe y mejora en cada vuelta del ciclo (`RUBRIC.md` §6). En la fase 2 se convierte en
el pipeline. Cada regla dice de qué corrida salió y qué falla corrigió, para poder quitarla si deja de ayudar.

## v0 (punto de partida, antes de la primera corrida)
1. Primero el grafo de conceptos (10–20 conceptos con prerrequisitos y objetivos), después los recursos.
2. 2–3 búsquedas por concepto, filtradas por idioma y formato; los links finales solo salen de los resultados.
3. Videos: se encuentran con búsqueda web restringida a youtube.com y se verifican con la API de YouTube.
4. Antes de aceptar un recurso, revisar que no repita lo que ya cubre un paso anterior.

## v1 (tras la ronda 1, 2026-12-02)
Las reglas de v0 siguen. Estas se agregan; cada una dice de qué rutas de r1 salió (`evals/runs/r1/scores.md`).

### Búsqueda: qué consultas dieron recursos buenos en español
1. **[r1] Videos con `allowed_domains: ["youtube.com"]`, no con `site:youtube.com` en el texto.** Con el operador en la
   consulta casi no salieron URLs de video (T01, T02, T07); con el filtro de dominio sí, en las 14 rutas. Sumar a la
   consulta el subtema exacto del temario y "español" o el nombre de una institución (Canal Once, TV UNAM, INAH TV).
2. **[r1] Libros abiertos por sección con el dominio del editor.** `allowed_domains: ["openstax.org"]` + el título de la
   sección ("4.4 El teorema del valor medio") devolvió una página en español por tema: la mejor fuente de lecturas para
   materias de ciencias (T01, T07, T13). Lo mismo con `nhmdemexico.colmex.mx` para historia (T10).
3. **[r1] Fuentes oficiales mexicanas por dominio.** `gob.mx`, `revista.condusef.gob.mx`, `inegi.org.mx`, `imss.gob.mx`,
   `profeco.gob.mx`, `who.int`/`paho.org` dieron recursos con autoridad y datos reales para la práctica (T06, T12, T13).
4. **[r1] El índice de un curso o libro da sus lecciones.** Un fetch de la página índice (`jonmircha.com/ux-ui`,
   `d2l.ai`, Google MLCC, `nhmdemexico.colmex.mx/carta.php`) devolvió un enlace por lección (T09, T10, T11). Se
   registra como `web_fetch` con `consulta` = la URL del índice y `resultados` = las lecciones usadas. Falla r1: T10
   registró cada capítulo con un fetch de sí mismo (procedencia circular); el orquestador lo corrigió.
5. **[r1] Temarios en PDF:** WebFetch devuelve el binario. Descargar y extraer con `pdftotext`/`pypdf`, y registrar el
   temario en el log y en `temario_fuente` (T01, T02, T07, T13). Con fotos reales (T02, T07) esto aún no se probó.
6. **[r1] Metadatos de video:** oEmbed da título y canal sin cuota; vistas, fecha y duración salen de la página del video,
   que YouTube corta con 429 o captcha si se piden muchas seguidas (T08, T10, T11, T12). Espaciar las peticiones y,
   si no hay señales, buscar el video con una consulta que muestre vistas en el fragmento.

### Fuentes que fallan G2: reemplazar, nunca excusar
7. **[r1]** Timeout, 403, 404, 429 o captcha en r1: `learnenglish.britishcouncil.org` (todo el sitio), `w3.org`,
   `sat.gob.mx`, `www.condusef.gob.mx` (TLS), `burodecredito.com.mx`, `blog.bmv.com.mx`, USDA/`foodsafety.gov`,
   `picoctf.org`, salas individuales de `tryhackme.com` (429; usar su guía pública), `repositorio.colmex.mx` y
   `libros.colmex.mx`, PDFs del INEHRM, `openaccess.uoc.edu`, OpenLearn, Amazon. URLs con tildes literales fallan:
   usar la forma `%C3%AD` que dé otra búsqueda.

### Calidad: dónde perdió puntos r1 (juez v0) y la regla que lo corrige
8. **[r1] D3 · un solo recurso que explica por idea.** La pérdida más repetida: casi cada paso pone un artículo y un
   video que explican el mismo subtema (T01, T02, T11, T13), o tres fuentes sobre STAR (T05) o inocuidad (T12).
   Regla: un recurso principal explica; un segundo entra solo si hace otra cosa (ejercicios resueltos, demostración,
   laboratorio) y su `por_que` dice cuál. Nunca dos explicaciones del mismo subtema, ni en el mismo paso ni en otro.
9. **[r1] D3 · cursos largos solo por tramos.** Playlists de 6 h o cursos de 2–3 h que cubren pasos siguientes
   (T03 Kubernetes/AWS/Terraform, T09 Figma/W3Cx, T10 cap. 7) se traslapan con los recursos de esos pasos. Citar solo
   las lecciones o minutos del paso, o no usarlo junto a recursos sueltos.
10. **[r1] D4 · autoridad verificable.** Videos de canales con < 1,000 vistas elegidos "por ajuste al tema" (T01, T02,
    T05, T09, T13) y rutas con señales vacías en más de la mitad de los recursos (T07 100 %, T11 93 %, T12 76 %)
    fueron lo peor calificado. Regla: preferir canal institucional o con audiencia; un canal chico solo si no hay
    alternativa y el `por_que` lo dice; llenar `senales` antes de elegir, no después. Un solo canal no debe dar
    la mitad de la ruta (T09: 20 de 42).
11. **[r1] D2 · pasada final de prerrequisitos, incluida la práctica.** El juez encontró prácticas que usan lo que se
    enseña después (T02 SQL en los pasos 7–8 antes de los pasos 10–11; T06 liquidez; T12 hervir y asar sin recurso) y
    secciones de libro saltadas de las que depende la siguiente (T01 derivadas de eˣ y ln antes de Taylor; T13 la t de
    Student). Regla: para cada paso, listar lo que piden sus recursos y su práctica; cada cosa debe estar en un paso
    anterior. Al citar un libro por secciones, no saltar una de la que dependa otra citada.
12. **[r1] D1 · mapa temario → pasos.** Con temario, listar cada unidad y subtema y el paso que lo cubre antes de
    buscar; los bloques sin paso costaron puntos (T07 aromáticos y petroquímica; T10 los años 70).
13. **[r1] D5 · nivel por recurso.** Un recurso por encima del nivel pedido baja D5 (T05: system design de 38 min con un
    Staff Engineer para B1). Revisar el nivel de cada recurso, no solo el del tema.

### Proceso y costo
14. **[r1] Guardar el JSON temprano y cada 2–3 pasos.** Un corte de sesión perdió tres rutas a medias.
15. **[r1] Medir el tiempo desde la transcripción, no con `date +%s`.** Tres rutas registraron ~65,900 s por una pausa
    de la sesión; el tiempo activo real fue 1,680–2,809 s.
16. **[r1] Costo del agente libre: 0.65–2.73 USD por ruta** (Sonnet 5.5, 12–50 búsquedas, 1.8–12.3 M tokens, casi todo
    lectura de caché del propio bucle). La meta de fase 2 es ≤ 0.05 USD: el pipeline no puede ser un bucle de agente
    largo; necesita búsquedas en lote por concepto y una sola pasada de selección.

## v2 (para la ronda 2, 2026-12-02)
Las reglas de v0 y v1 siguen. v1 ya nombraba los problemas (reglas 8–13), pero como consejos: r1 los repitió porque nada
obligaba a comprobarlos. v2 los vuelve **pasos con un entregable dentro del JSON**, que el juez v1 puede contar. Cada
regla dice qué de r1 la motivó. Campos nuevos: el esquema (`RUBRIC.md` §2) admite campos extra; G1 no los rechaza.

### Antes de buscar
17. **[r2] Lista de ideas primero, con temario fijo.** Con temario, usar el documento fijado en `evals/syllabi.md` (el
    mismo de r1, para que D1 sea comparable) y escribir en la raíz `mapa_temario`: cada unidad y subtema → el paso que
    lo cubre. Sin temario, la misma lista con 8–15 bloques esenciales del tema para el nivel pedido. Cada subtema es una
    *idea*; una idea tiene un solo dueño en toda la ruta. (r1: T07 aromáticos y petroquímica, T10 años 70, T06 la ruta
    mexicana para comprar fondos: bloques sin paso.)

### Elegir recursos
18. **[r2] Un recurso por idea.** Cada idea la explica **un** recurso en toda la ruta. Un paso lleva 1 recurso; un
    segundo solo si cumple otra función y lo declara en el campo `funcion` del recurso: `ejercicios` (resueltos o para
    resolver), `laboratorio` (práctica guiada, sandbox) o `demostracion` (ver el procedimiento hecho). Nunca un
    artículo y un video que explican lo mismo, ni "refuerza la misma idea". Si dudas entre dos, quédate con el de más
    autoridad (regla 20). Máximo 2 recursos por paso; 3 solo si el tercero es `ejercicios`. (r1: la pérdida más repetida
    en D3, en 12 de 14 rutas: artículo + video del mismo subtema en casi cada paso; STAR ×3 en T05; inocuidad ×3 en T12;
    nmap ×3 en T14.)
19. **[r2] Cursos, libros y videos largos solo por tramos.** Todo recurso de más de 60 min, todo libro y todo curso
    lleva el campo `tramo` con las lecciones, capítulos o minutos que usa ese paso ("lecciones 3–5", "cap. 4.1–4.3",
    "min 12:30–41:00"), y `minutos` es solo ese tramo. Si el curso tiene URL por lección, usar la URL de la lección
    (así puede volver en otro paso sin repetir URL, G6); si tiene una sola URL, va en un solo paso. Nunca un curso
    completo junto a recursos sueltos que cubren sus mismas lecciones. (r1: T03 AWS 140 + 82 min, Kubernetes 360 min y
    Terraform 123 min junto a la documentación de los pasos siguientes; T09 Figma 150 min, W3Cx 180 min; T10 cap. 7.)
20. **[r2] Autoridad antes de elegir, con umbral.** Un recurso entra solo si cumple uno:
    - video o lista con **≥ 5,000 vistas observadas** (preferir ≥ 50,000), o de un canal institucional (universidad,
      gobierno, museo, editorial, la empresa dueña de la herramienta);
    - artículo, libro o curso de un **dominio institucional** o una editorial, o de un autor con cargo u obra en el área
      (decirlo en `por_que`), o con **≥ 50 reseñas** y rating observados.
    Debajo del umbral solo si dos búsquedas más no dieron alternativa, y `por_que` empieza con "Sin alternativa con
    autoridad: …". Meta: **≤ 15 % de los recursos bajo umbral o sin señal.** Un autor o canal no pasa del 40 % de la
    ruta salvo que sea el libro o curso base y su `por_que` lo declare. (r1: el juez v1 cuenta esto exacto; T07 0 % de
    señales, T11 6 %, T12 0 %; canales de 59–441 vistas en T01, T02, T04, T05, T09, T13; jonmircha 20 de 42 en T09.)
21. **[r2] Señales observadas en cada recurso, nunca estimadas.** Las señales se observan *antes* de elegir, no al final:
    para videos, la página del video (`viewCount`, `uploadDate`, `lengthSeconds`) con 2–3 s entre peticiones, o un
    resultado de búsqueda que muestre las vistas; para libros, la ficha de la editorial o de Google Books. Si no puedes
    observar las señales de un recurso no institucional, **elige otro**; no lo llenes a ojo. `senales` sigue siendo
    solo lo observado (o `null`), y un dominio institucional puede quedar con `null` si su `por_que` nombra la
    institución. (r1: "llenar senales" no puede empujar a inventar: los datos inventados rompen la regla dura 2.)
22. **[r2] Fuente local cuando el tema es local.** Para temas que dependen del país (finanzas, trámites, historia,
    alimentación), preferir fuentes de México o de Latinoamérica; una de España u otro país solo si su `por_que` dice
    qué sirve igual. (r1: T06, el único video de cómo invertir era de España.)

### Cerrar la ruta
23. **[r2] Pasada final de prerrequisitos, práctica incluida, escrita.** Antes de validar, escribir en la raíz
    `chequeo_prerrequisitos`: por paso, lo que usan sus recursos **y su práctica** (herramientas, comandos, fórmulas,
    conceptos) y el paso anterior donde se enseñó. Lo que no tenga paso anterior se arregla: reordenar, mover la práctica
    o agregar el recurso que falta. La práctica solo usa lo ya enseñado y los recursos citados, nunca un capítulo o
    herramienta fuera de la ruta. Al citar un libro por secciones, no saltar una de la que dependa otra citada. (r1:
    T02 SQL en las prácticas 7–8 antes de los pasos 10–11; T14 Bandit con nc/openssl/nmap antes de enseñarlos; T12
    hervir y asar sin recurso; T01 derivadas de eˣ y ln antes de Taylor; T13 la t de Student; T10 el cap. 7 escondido
    en las prácticas.)
24. **[r2] La práctica carga las horas.** Con menos recursos por paso, el contenido baja; cada `practica` dice su tiempo
    ("(~2 h)") y su criterio de éxito comprobable. `horas_totales` = Σ `minutos`/60 + Σ horas de práctica, apuntando al
    valor exacto de semanas × horas/semana (G7 da ±25 %). Con "extensa", un total realista y dicho en `notas`.
25. **[r2] `por_que` con dos partes.** "Agrega: <qué da sobre el paso anterior o sobre el otro recurso del paso> ·
    Autoridad: <señal o institución>". Sin frases de relleno ("ejemplo claro", "buen video", "mismo propósito"). (r1:
    D6 = 3.0; los `por_que` genéricos se concentraban en los segundos y terceros recursos de cada paso.)

## v3 (para la ronda 3, 2026-12-03)
Cambia la rúbrica (v2) y el juez (`judge-v2.md`): ahora un alumno simulado recorre la ruta, y la práctica vale 15 %.
Base: `docs/research/pedagogia/` (ciencia del aprendizaje, rutas públicas validadas, credenciales y proyectos reales).
Las reglas 26–32 aplican las lecciones de r2 de la sección siguiente; las 33–42 son nuevas.

26. **[r2] Cobertura antes que tope de pasos.** El número de pasos crece con las horas; un paso puede cubrir 2–3 ideas.
    Con temario, `mapa_temario` copia cada subtema palabra por palabra y llega al 100 % antes de cerrar.
27. **[r2] Prerrequisitos con puntero.** `chequeo_prerrequisitos` apunta a la sección o el minuto del recurso que enseña
    cada cosa que usa la práctica. Sin recurso que la enseñe: se agrega el recurso o se quita de la práctica.
28. **[r2] Piso de contenido:** ≥ 25 % de las horas en recursos; en "extensa", recursos con profundidad.
29. **[r2] Vigencia:** donde importa (técnico), recurso de ≤ 6 años o razón escrita. Muchas vistas no compensan un
    video viejo.
30. **[r2] Fuentes universitarias valen:** apuntes y cursos de universidades entran aunque el script no las reconozca;
    el `por_que` dice la institución.
31. **[r2] Minutos medidos:** duración publicada o conteo de palabras de la página (200 palabras/min), no estimados.
32. **[r2] Formatos reales:** cada formato pedido aparece al menos una vez de verdad.
33. **Meta y proyecto primero (diseño hacia atrás).** Antes de buscar recursos, escribir `meta` (`objetivo_final`,
    `evidencia_final`) y `proyecto` (`titulo`, `entregable`, `destinatario`, `pasos`). Cada paso existe porque el
    proyecto o la meta lo necesitan; un paso que no alimenta a ninguno se quita o se justifica.
34. **El proyecto es real y del tamaño del alumno.** Queda algo que alguien usa o ve. Elegir por nivel
    (`certifications-and-real-projects.md`, Parte B y C):
    - Desde cero: aporte pequeño con destinatario (Zooniverse, Common Voice, mapeo humanitario, una edición de
      Wikipedia en español, cocinar para alguien, tocar para alguien, fotos publicadas en Wikimedia Commons).
    - Con base: análisis publicado con datos abiertos de México (datos.gob.mx, API de INEGI o Banxico), un arreglo de
      documentación o un "good first issue" en un repositorio activo, una herramienta para una persona u organización
      concreta que el alumno conozca.
    - Avanzado: contribución de código, proyecto con una organización civil.
    En programación y datos, preferir un problema con impacto social o local. El sitio o destinatario se verifica en
    vivo: existe, está activo y acepta a alguien de ese nivel hoy. Programas con convocatoria (Outreachy, GSoC,
    Laboratoria, becas) solo si está abierta; nunca datos personales de terceros.
35. **Cada práctica tiene tres partes escritas:** *Haz* (producir, resolver o explicar algo sin el recurso abierto),
    *Comprueba* (cómo sabe el alumno, solo, que quedó bien: salida esperada, pruebas, solución, respuesta de una
    persona), *Sirve para* (qué parte del proyecto o de la meta avanza). Prohibido como práctica principal: resumir,
    tomar notas, repasar, "investiga sobre", cuestionarios sin clave.
36. **Apoyo que se retira.** Primer tercio: práctica guiada (ejemplo resuelto, plantilla, especificación). Tercio
    final: una tarea comparable sin plantilla. Nunca un proyecto abierto en el paso 1; nunca todo guiado al final.
37. **Primer resultado visible pronto:** dentro del primer 15 % de las horas el alumno ya hizo algo que funciona o se
    puede mostrar.
38. **Integrar, no partir.** Después del primer tercio, al menos la mitad de las prácticas usan lo de 2 o más pasos
    anteriores, y al menos una vuelve a poner a prueba algo de 3 o más pasos atrás. No más de 2 pasos seguidos de
    "seguir el tutorial" sin construir algo sin guía.
39. **Un recurso principal por etapa.** Agrupar los pasos en 3–5 etapas; si existe un curso o libro bueno que cubre la
    etapa, es su columna y se cita por tramos (regla 19), en vez de un autor distinto en cada paso. Las rutas públicas
    mejor validadas hacen esto (`validated-roadmaps.md`, patrones).
40. **Credencial cuando encaja.** Buscar si existe una credencial que pruebe lo que la ruta enseña, en este orden:
    constancia o insignia gratuita, examen gratuito, examen de pago dentro del presupuesto. Va en `credenciales` y en
    un último paso opcional, con `que_prueba` honesto ("constancia de curso, sin examen" contra "examen supervisado"),
    idioma y costo leído hoy en la página oficial ("aprox., revisado <fecha>"). Sin reconocimiento de empleadores
    inventado. Si no hay ninguna que encaje, `credenciales: []` y una línea en `notas` con lo que se buscó.
    Puntos de partida verificados: IBM SkillsBuild, Google Cloud Skills Boost, Microsoft Learn (AZ-900 en español),
    AWS (Cloud Practitioner en español), Oracle (gratis en 2026), freeCodeCamp, Capacítate para el empleo, Saberes MX.
41. **Elección y compañía.** Al menos una elección real del alumno (variante del proyecto o rama opcional) y un
    momento social (mostrarlo a alguien, comunidad, revisión). Los proyectos con destinatario cierran con una
    reflexión corta: qué aprendí, qué cambiaría.
42. **Temas de seguridad (T14):** la práctica ofensiva ocurre solo en laboratorios legales hechos para eso (TryHackMe,
    Hack The Box, PicoCTF, OverTheWire). La ruta dice qué sala o reto hacer y qué se aprende; no escribe pasos de
    explotación ni apunta a sistemas reales.

## Lecciones de r2 (aplicadas en v3, reglas 26–32)
Salen de `evals/runs/r2/scores.md`. Se escriben como reglas cuando se arme el brief de r3. Antes de eso, el humano
calibra al juez (`RUBRIC.md` §5) y decide qué pasa con T14.
- **Cobertura (D1 2.85):** el tope de 8–16 pasos con un recurso por paso recortó bloques (T01 U6, T03 balanceo y CD,
  T11 SVM y RNN, T02 cuatro subtemas). El tope crece con las horas, o un paso cubre 2–3 ideas con un recurso cada una;
  el `mapa_temario` copia todos los subtemas del temario palabra por palabra, y la cobertura llega al 100 % antes de
  cerrar.
- **Secuencia (D2 2.54, la más débil):** `chequeo_prerrequisitos` apunta a la sección o el minuto del recurso que enseña
  cada cosa que usa la práctica, no a un número de paso. Sin recurso que la enseñe, se agrega el recurso o se quita de
  la práctica. No saltar secciones de libro de las que dependen las citadas (T01 4.3, 5.1, 5.3; T13 13.2; T07
  halogenuros).
- **Piso de contenido (D5):** el contenido bajó a 6–34 % de las horas (mediana 21 %). Pedir ≥ 25–30 % de las horas en
  recursos, y en "extensa" recursos con profundidad.
- **Vigencia con la autoridad (D4):** 5 de 13 rutas perdieron −1 por recursos técnicos de más de 6 años sin razón
  escrita (videos viejos con muchas vistas). El umbral de vistas no basta: fecha ≤ 6 años donde la vigencia importa, o
  razón escrita.
- **Fuentes universitarias:** decir en el brief que el juez reclasifica con un hecho escrito, para no descartar apuntes
  universitarios que el auto-chequeo no reconoce (T02 descartó uv.mx y unrc.edu.ar). Ampliar la lista de
  `judge_evidence.py` cambia la evidencia del juez y obliga a recalificar.
- **Minutos estimados** en casi todos los artículos: medirlos con el conteo de palabras de la página, o preferir
  duración publicada.
- **Formatos reales:** cada formato pedido con al menos una instancia real (T02 sin `ejercicio` y con "libros" que son
  tesis y apuntes; T10 12 videos y 3 libros).

## Historial
- **r1 (2026-12-02)** · playbook v0 · juez v0 sin calibrar · 14 rutas de desarrollo, todas pasan G1–G7 ·
  **68.6 / 100** · débiles: D4 2.21, D3 2.29, D1 2.93 · ~1.84 USD de modelo por ruta · generó v1 (reglas 1–16).
  Con el juez v1: **57.4 / 100** (`runs/r1/scores-judge-v1.md`).
- **r2 (2026-12-02)** · playbook v2 · juez v1 sin calibrar · 13 rutas, todas pasan G1–G7. T14 no se generó: un
  clasificador de seguridad cortó al generador. **77.6 / 100** contra 58.1 de r1 en los mismos 13 temas (**+19.5**,
  sobre el ruido) · débiles: D2 2.54, D1 2.85, D3 2.85 · 2.78 USD por ruta con el asesor (r1 comparable 2.30) ·
  dejó "Pendiente para v3", aún sin reglas.
