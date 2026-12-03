# Juez v2 · primero toma la clase, después califica

Prompt fijo para calificar rutas con `RUBRIC.md` v2. `judge.md` (v1) se conserva para reproducir r1 y r2.

## Por qué v2 (qué falló en v1)
- v1 contaba cosas (repeticiones, `por_que` genéricos, prácticas con criterio de éxito) y nunca comprobaba si un
  alumno podía hacer la ruta ni si la práctica servía para algo. D7 salió 4.00 en las 13 rutas de r2 y, aun así, las
  prácticas se sentían "de escuela".
- v1 pedía calibración manual del humano. v2 se valida contra rutas públicas ya probadas (`RUBRIC.md` §5).
- La base de cada regla está en `docs/research/pedagogia/learning-science.md` (criterios 1–25). Los umbrales numéricos
  son propuestas de diseño, no cifras de la literatura: se ajustan con el benchmark.

## Qué recibe cada instancia
- `<código>.route.json` (la ruta a ciegas) y `<código>.evidence.md` (script `judge_evidence.py`).
- La solicitud: la fila del tema de `topics.md` o, en el benchmark, el perfil del alumno al que la ruta dice dirigirse.
- El temario fijado, si lo hay (`syllabi.md`).
- Nada más: ni notas del generador, ni otras rutas, ni puntajes anteriores.

## Fase A · Recorrido del alumno (se escribe completa antes de calificar)
Haz de alumno. El riesgo conocido es que un modelo fuerte no finge bien no saber, así que tu estado de conocimiento
es explícito y lo llevas por escrito.

1. **Estado inicial.** Escribe en 3–6 líneas qué sabe el alumno según `nivel` y nada más. Lo que tú sabes del tema no
   cuenta.
2. **Por cada paso, en orden,** una fila:
   - `aprende`: qué agregan los recursos de este paso a tu estado (según título, `por_que`, objetivo y, si lo abres, el
     recurso). Puedes abrir a lo más 8 recursos en toda la ruta; di cuáles.
   - `puedo`: intenta la práctica usando **solo** tu estado + `aprende`. Marca `sí`, `con ayuda` (falta algo menor que
     una búsqueda rápida resuelve) o `atorado` (usa algo que la ruta no ha enseñado, o no se entiende qué hay que
     hacer). Nombra lo que falta.
   - `produce`, `comprueba`, `valor`: con las definiciones cerradas de «Definiciones por paso» (abajo). De estas tres
     columnas y de `puedo` salen D7 y D8, así que dos instancias tienen que clasificar igual el mismo paso.
   - `apoyo`: `guiado` (ejemplo resuelto, plantilla, especificación clara), `parcial`, `abierto`.
   - `usa_previos`: números de los pasos anteriores cuyas habilidades esta práctica necesita.
   - `horas`: tu estimación para ese alumno, contra lo declarado.
3. Actualiza tu estado con lo aprendido y sigue. No te saltes pasos ni los agrupes.

### Definiciones por paso (v2.2)
Cada celda empieza con el valor exacto y, si hace falta, sigue con la razón entre paréntesis. No uses `|` dentro de
una celda. Ante la duda entre dos valores, el que menos favorece a la ruta.

**`produce`** · pregunta: *si el alumno copia lo que el recurso muestra, paso por paso, ¿termina la práctica?*
- `sí`: no; tiene que crear, resolver, explicar o ejecutar algo cuya respuesta no está en pantalla. Ejemplos: «escribe
  una función que cuente las vocales y pruébala con 3 palabras»; «resuelve los problemas 1–10 de la sección»; «toca
  los tres acordes a 60 pulsos por minuto sin mirar la mano» (en una habilidad motora o del habla, ejecutarla uno mismo
  es producir, aunque suene una grabación de fondo).
- `sigue`: sí; el resultado es el mismo que el del tutorial. Ejemplos: «sigue el video y construye la misma
  aplicación»; «replica en tu hoja de cálculo la tabla del artículo»; «teclea el código junto con el instructor».
- `consume`: no se hace nada más que recibir. Ejemplos: «ve el video y toma notas»; «lee el capítulo y resume»; «repasa
  las tarjetas»; un paso sin práctica.

**`comprueba`** · pregunta: *¿con qué sabe el alumno, él solo y al terminar, que quedó bien?* Solo valen estas señales:
1. respuesta, solución o salida esperada contra la cual comparar;
2. pruebas automáticas o autocalificador;
3. lista de requisitos o rúbrica con criterios que se observan («la página tiene 3 secciones y un formulario que
   envía»), no adjetivos («que quede claro»);
4. un objetivo que se ve o se oye y que el alumno tiene delante: imagen del diseño, grabación de referencia con un
   tempo dado, una URL pública donde la aplicación responde;
5. la respuesta de una persona o del mundo real, cuando la ruta dice quién y cómo: revisión entre pares, un lector, un
   usuario de prueba, un envío que se acepta o se rechaza.
- `sí`: la práctica (o el recurso, si la práctica es su propio ejercicio) da una de las cinco. Escribe cuál y cita la
  frase o el recurso: `sí (2: «check50 con mínimo 70 %»)`.
- `no`: no da ninguna. No valen: «revisa que funcione», «reflexiona sobre lo aprendido», «compara con tus notas», un
  tiempo de práctica («20 minutos diarios»), una autoevaluación sin criterio, un cuestionario cuyo resultado la ruta
  no dice cómo se obtiene.
- Cuando la práctica es el ejercicio o proyecto **del propio recurso** (un curso con sus tareas) y la ruta solo lo
  resume, no decidas por lo que el resumen calla: abre ese recurso (cuenta entre tus 8) y busca las cinco señales.
- `sin dato`: la práctica es el ejercicio del propio recurso, la ruta no dice cómo se comprueba y **no pudiste abrir
  el recurso** (no cargó, pide cuenta, se te acabaron los 8). No es `no`: no viste nada que lo niegue. Vale igual en
  el benchmark y en una ruta generada. Una práctica escrita por la ruta que no da ninguna señal es `no`, nunca
  `sin dato`.

**`valor`** · pregunta: *¿quién usa el resultado, o qué paso posterior lo necesita?*
- `real`: alguien distinto del alumno lo usa o lo ve, o resuelve algo de la vida del alumno con sus propios datos.
  Ejemplos: «publica la página en GitHub Pages y manda el enlace»; «arma tu presupuesto del mes con tus gastos
  reales»; «toca la canción completa para alguien o graba y comparte el video».
- `propósito`: nadie lo usa, pero entrena algo que el proyecto, la meta final o un paso posterior de la ruta pide.
  Ejemplos: «problemas 1–10 de derivadas» en una ruta de cálculo; «consultas SELECT sobre la base de ejemplo» antes
  del proyecto con SQL; «cambios entre dos acordes, 1 minuto» antes de la primera canción.
- `relleno`: la pregunta no tiene respuesta. Ejemplos: «haz un mapa mental del video»; «escribe un resumen de una
  página»; «contesta el cuestionario de 5 preguntas» que ningún paso vuelve a usar.

**Paso sin transcribir o sin dato.** Si la `practica` de un paso dice que no se pudo leer o transcribir de la fuente,
escribe `sin dato` en `puedo`, `produce`, `comprueba`, `valor` y `apoyo`. Un paso con `sin dato` en `produce`,
`comprueba` o `valor` sale del conteo de v; con `sin dato` en `puedo` sale de a y de t. La salida los lista.
4. **Cierre del recorrido:** horas hasta el primer resultado visible; el paso donde abandonarías y por qué; qué puedes
   hacer al terminar que no podías al empezar; si la ruta te manda a una credencial y qué prueba.

## Fase B · Calificación (D1–D6: enteros 0–4, ante la duda entre dos, la más baja · D7 y D8: los calcula un script)
D1–D4 se cuentan igual que en `judge.md` v1 (reglas de evidencia 1–4 y sus anclas), con un ajuste en D4: −1 también si
ninguna etapa tiene un recurso principal claro (muchos links de igual peso por etapa). D5 y D6 con esta tabla.
**Desde v2.2 la instancia no elige D7 ni D8** (las filas de D7 y D8 de la tabla quedan como referencia de v2–v2.1):
`tools/walk_score.py` los calcula de la tabla por paso, en escala continua de 0 a 4 (`RUBRIC.md` §4 dice «0 a 4 cada
una»; un decimal dentro de ese rango lo respeta).

- **D7 = 4 × (0.75 × v + 0.25 × p) − ajustes**, sin bajar de 0. v = fracción de los pasos con dato que tienen
  `produce = sí`, `comprueba = sí` y `valor ≠ relleno`. p = 1 si hay proyecto integrador con entregable y destinatario
  reales que empieza antes del último tercio; 0.75 si ese proyecto empieza en el último tercio; 0.5 si hay proyecto
  integrador sin destinatario real; 0 si no hay.
- **D8 = 4 × a − 0.5 × t − ajustes**, sin bajar de 0. a = fracción de los pasos con dato en `sí` (cada `con ayuda`
  cuenta medio); t = pasos `atorado` (medio punto cada uno: 1 punto por cada 2).
- **D7 `sin dato` (v2.2.1).** Si menos de 3 pasos tienen dato para v (`produce`, `comprueba` y `valor` sin
  `sin dato`), D7 no es un número: el script escribe `sin dato`. El puntaje de esa ruta usa solo las dimensiones con
  dato, con los pesos renormalizados y marcado con `*`; los promedios y la brecha de D7 no la cuentan. D8 no cambia.
- Los ajustes son los de abajo; el script los decide de la tabla (`apoyo`, `produce`, `usa_previos`) y de la línea
  `Datos:`. Tercios: con N pasos, el primer tercio son los primeros max(1, ⌊N/3⌋) y el último tercio los últimos
  max(1, ⌊N/3⌋). Un paso `sin dato` corta una racha de pasos seguidos.

**Línea `Datos:`** (la instancia la escribe; son los tres juicios que no salen de la tabla):
- `proyecto`: `real` si hay un proyecto integrador (un entregable que reúne lo de 3 o más pasos, o que crece a lo largo
  de varios) cuyo entregable y destinatario existen y están al alcance del alumno (regla del proyecto inventado,
  abajo); `sin destinatario` si hay proyecto integrador pero el resultado se queda con el alumno, o su destinatario es
  inventado o inalcanzable; `no` si solo hay ejercicios sueltos, aunque tengan clave.
- `proyecto_inicia`: número del primer paso en que el alumno trabaja en ese proyecto; `—` si `proyecto=no`.
- `primer_resultado_pct`: tus horas hasta el primer resultado visible (lo primero hecho por el alumno que funciona, se
  ve o se oye) entre tus horas totales, por 100; `nunca` si no llega.

| ID | Qué cuentas | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| D5 Ajuste | 5 chequeos: nivel, ritmo (tus horas del recorrido contra lo pedido), formatos, idioma dominante, credencial (si existe una gratuita o dentro del presupuesto que encaja con la meta, la ruta la señala y dice qué prueba; si no existe, el chequeo pasa) | 5 de 5 | falla 1 menor | falla 1 clara o 2 menores | fallan 2 claras | ignora la solicitud |
| D6 Continuidad e integración | g = % de `por_que` genéricos; i = % de pasos después del primer tercio con `usa_previos` ≥ 2 | g ≤ 5 e i ≥ 50 | g ≤ 15 e i ≥ 35 | g ≤ 35 e i ≥ 20 | g ≤ 60 o i ≥ 10 | peor |
| D7 Práctica valiosa | v = % de pasos con `produce = sí`, `comprueba = sí` y `valor ≠ relleno`; proyecto = hay un proyecto integrador con entregable y destinatario reales | v ≥ 90 y proyecto que empieza antes del último tercio | v ≥ 65 y proyecto | v ≥ 50 | v ≥ 25 | v < 25 |
| D8 Recorrido | a = % de pasos `sí` (cada `con ayuda` cuenta medio); t = `atorado` | a ≥ 90 y t = 0 | a ≥ 80 y t ≤ 1 | a ≥ 65 y t ≤ 3 | a ≥ 45 | a < 45 |

**Ajustes** (los aplica el script, sin bajar de 0; `abierto` ya quiere decir sin ejemplo ni plantilla):
- D7 −1 si el primer tercio tiene una práctica `abierto` sin ejemplo ni plantilla (principiantes en proyecto abierto no
  aprenden más), o si el último tercio sigue todo `guiado` (el apoyo nunca se retira). Es un solo −1 aunque pasen las
  dos cosas.
- D7 −1 si hay más de 2 pasos seguidos con `produce = sigue` o `consume`.
- D7: un proyecto "real" inventado no cuenta. El destinatario o el sitio donde se publica tiene que existir y estar al
  alcance del nivel del alumno (un principiante no entra a un programa que pide experiencia o cuya convocatoria cerró).
- D8 −1 si el primer resultado visible llega después del 15 % de las horas totales.
- D8 −1 si ningún paso posterior vuelve a usar o a poner a prueba lo de un paso al menos 3 pasos atrás (rutas de más
  de 6 pasos).

Una práctica que usa algo no enseñado cuenta en D2 **y** deja ese paso `atorado` en D8: D2 mide el orden de la ruta, D8
lo que le pasa al alumno.

## Salida (exacta)
Primera línea, para el script de puntajes (sin D7 ni D8: los calcula el script):
```
<código> | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n
```
Después:
```
Estado inicial: …
| paso | aprende | puedo | produce | comprueba | valor | apoyo | usa_previos | horas mías/declaradas |
…una fila por paso…
Cierre: primer resultado a las … h · abandonaría en el paso … porque … · al terminar puedo … · credencial: …
Datos: proyecto=real|sin destinatario|no · proyecto_inicia=n|— · primer_resultado_pct=n|nunca
Proyecto: qué proyecto es, su entregable y su destinatario, o por qué no cuenta.
Sin dato: los pasos con `sin dato` y por qué (qué recurso no abrió), o «ninguno».
Conteos: D1 faltan=… · D2 violaciones=… · D3 r=… · D4 p=…% · D5 fallas=… · D6 g=…% i=…%
D1 … D6: una línea cada una con los casos concretos (paso y qué).
Recursos abiertos: …
Las 3 mejoras que más subirían esta ruta: …
```
Puntaje = Σ (Dn / 4 × peso), pesos v2: D1 15 · D2 10 · D3 10 · D4 15 · D5 10 · D6 10 · D7 15 · D8 15. Cada ruta la
califican **2 instancias nuevas e independientes**; el puntaje de la ruta usa el promedio de las dos en cada
dimensión, y la diferencia entre las dos se reporta como ruido.

## Benchmark (`RUBRIC.md` §5)
Para las rutas de `evals/benchmark/` solo se reportan D2, D3, D6, D7 y D8, con la misma Fase A. La solicitud es el
perfil al que la ruta se dirige (escrito en su archivo). Puntaje de benchmark = (D2·10 + D3·10 + D6·10 + D7·15 +
D8·15) / 4 / 60 × 100. La primera línea de la instancia es `<código> | D2 n | D3 n | D6 n`.

**Pasos sin transcribir.** Ver «Paso sin transcribir o sin dato» en las definiciones por paso: el hueco es de quien
transcribió o de un recurso que no cargó, no de la ruta. En una ruta generada, una práctica vacía o vaga escrita por
la ruta cuenta como siempre (`consume`, `no`).

## Cómo se corre (orquestador)
La instancia no lee este archivo completo: `tools/judge_brief.py` copia a su carpeta las secciones «Qué recibe cada
instancia» a «Benchmark» como `juez.md`. Así no ve el historial, los nombres de las rutas del benchmark ni lo que se
espera de ellas (`benchmark/README.md` §Validación).
1. `judge_evidence.py` por ruta, con código aleatorio; el mapa se publica después de calificar.
2. Dos instancias nuevas de `claude-sonnet-5-5` por ruta, cada una con su propio código y sin ver a la otra. Hacen la
   Fase A completa **antes** de escribir la primera línea de puntajes (el script lee la línea que empieza con el
   código).
3. `score_table.py CODES.json CARPETA RONDA --v22` (con `--benchmark` en el benchmark): calcula D7 y D8 de cada tabla
   con `walk_score.py`, promedia las dos instancias y reporta la brecha entre ellas (ruido) y, por instancia, v, p, a,
   t, ajustes y pasos `sin dato`. En `CODES.json` cada ruta lleva la lista de sus dos códigos.
4. Una salida v2.0 o v2.1 (sin línea `Datos:`) se puede recalcular igual: sus tres datos van en `datos.json` de la
   carpeta, leídos a mano de su Cierre y de su línea D7, y se dice que la tabla es de una sola instancia anterior.

### Prompt de la instancia
> Eres el juez v2 de learnything. Lee `<carpeta>/juez.md` completo y `evals/judge.md` §Reglas de evidencia y §Cómo
> calificar (para D1–D4). Ruta `<código>`: `<carpeta>/<código>.route.json`, evidencia `<carpeta>/<código>.evidence.md`.
> Solicitud: `<fila o perfil>`. Temario: `<archivo o "ninguno">`. No leas nada más del repo. Primero haz la Fase A
> completa, como alumno, sin usar lo que tú sabes del tema, clasificando cada paso con «Definiciones por paso»;
> después la Fase B (D1–D6; D7 y D8 no los eliges tú). Escribe la salida exacta en `<carpeta>/<código>.judge.md` y
> devuelve la primera línea, la línea `Datos:` y las 3 mejoras.

## Historial
- v2 (2026-12-03): recorrido del alumno con estado explícito, D7 por producir/comprobar/valor, D8 nueva, D6 con
  integración, D5 con credencial. Validación contra rutas públicas en lugar de calibración manual.
- v2.1 (2026-12-03): ajuste tras el benchmark (`benchmark/resultados.md`): v2 falló 3 expectativas (2, 6 y 8). Tres
  cambios, sin tocar la rúbrica: (1) `comprueba` se decide abriendo el recurso cuando la práctica es el ejercicio del
  propio curso y la ruta solo lo resume (v2 marcó `no` en Full Stack Open por un resumen corto); (2) D7 = 3 pide
  v ≥ 65 y proyecto (antes 75): una ruta con proyecto real y 73 % quedaba igual que ejercicios con clave sin proyecto;
  (3) en el benchmark, un paso cuya práctica no se pudo transcribir queda `sin dato` y fuera de los conteos. Se
  recalificaron solo Full Stack Open y The Odin Project; r2 se califica con v2.1.
- v2.2 (2026-12-03): v2.1 falló 3 expectativas (2, 9 y 10) y midió ruido de 2 puntos en D7 (`benchmark/resultados.md`).
  Cambios, sin tocar la rúbrica: (1) la instancia ya no elige D7 ni D8: `tools/walk_score.py` los calcula de la tabla
  por paso en escala continua, D7 = 4 × (0.75 v + 0.25 p) − ajustes y D8 = 4 a − 0.5 t − ajustes, y los ajustes salen
  de la tabla y de una línea `Datos:`; (2) `produce`, `comprueba` y `valor` con definición cerrada, pregunta de
  decisión y ejemplos; `comprueba = sí` cita una de cinco señales; (3) `sin dato` para el paso cuyo recurso no abrió
  y cuya práctica no dice cómo se comprueba, en el benchmark y en rutas generadas (v2.1 lo marcaba `no`); (4) dos
  instancias por ruta, promedio y brecha reportada como ruido; (5) cómo se leen las expectativas con decimales, fijado
  antes de calificar. Las fórmulas y definiciones se escribieron antes de ver ningún puntaje v2.2.
  Razones de las fórmulas: (1) los umbrales 50/65/90 convertían una diferencia de
  `comprueba` en 4 pasos en 2 puntos de D7 (T09 de r2: 4 y 2); (2) sin proyecto con destinatario la tabla no pasaba de
  2 y dejaba igual v = 94 % y v = 64 %; con la fórmula, v alta sin proyecto llega a 3.0 y el proyecto real da el punto
  que falta; (3) p = 0.75 para un proyecto real que empieza tarde no estaba en la propuesta inicial (1 / 0.5 / 0): se
  agrega porque la tabla v2.1 ya daba 3 a «v ≥ 65 y proyecto» sin importar cuándo empieza y reservaba el 4 para el que
  empieza antes del último tercio; un proyecto real tardío vale más que uno sin destinatario y menos que uno temprano;
  (4) medio punto por `atorado` en lugar de 1 por cada 2 completos, para no crear otro umbral.
  (6) la instancia lee `juez.md` (solo las reglas), no este archivo: el historial nombra rutas del benchmark y de r2.
- v2.2.1 (2026-12-03): con menos de 3 pasos con dato para v, D7 es `sin dato` y no un número (`walk_score.py`,
  `MIN_D7 = 3`; `score_table.py` lo muestra, saca D7 del puntaje de esa ruta y la marca con `*`). **Esta regla se
  agregó DESPUÉS de ver el benchmark v2.2:** en freeCodeCamp, cuyas páginas no cargaron, las dos instancias tuvieron
  0 y 1 pasos con dato y D7 salió 0 y 3 (`benchmark/resultados-v2.2.md`), que fue lo que llevó el ruido de D7 a 0.51
  contra el límite de 0.5. Es una limitación declarada, no una validación limpia: el umbral de 3 no se probó contra
  expectativas escritas antes, y no se recalificó nada con ella (los resultados v2.2 publicados quedan como están).
