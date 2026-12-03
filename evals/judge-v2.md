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
   - `produce`: `sí` si hay que crear, resolver o explicar algo sin tener el recurso abierto; `sigue` si es repetir un
     tutorial paso a paso; `consume` si es ver, leer, resumir, tomar notas o repasar.
   - `comprueba`: `sí` si la práctica dice cómo sabe el alumno, por su cuenta, que quedó bien (salida esperada, pruebas,
     solución, rúbrica, respuesta de una persona o del mundo real); si no, `no`. Cuando la práctica es el ejercicio o
     proyecto **del propio recurso** (un curso con sus tareas) y el texto de la ruta solo lo resume, no marques `no`
     por lo que el resumen calla: abre ese recurso (cuenta entre tus 8) y mira si trae especificación con requisitos,
     pruebas, soluciones, autocalificador o un resultado que se ve funcionar (una aplicación desplegada, una pieza
     que suena como la grabación). Marca `no` solo si ni la ruta ni el recurso lo dan; si no pudiste abrirlo, `no`.
   - `valor`: `real` (queda algo que alguien usa o ve: publicado, desplegado, entregado, con datos reales o un
     destinatario), `propósito` (ejercicio que alimenta el proyecto o la meta final), `relleno` (tarea suelta que no
     lleva a nada).
   - `apoyo`: `guiado` (ejemplo resuelto, plantilla, especificación clara), `parcial`, `abierto`.
   - `usa_previos`: números de los pasos anteriores cuyas habilidades esta práctica necesita.
   - `horas`: tu estimación para ese alumno, contra lo declarado.
3. Actualiza tu estado con lo aprendido y sigue. No te saltes pasos ni los agrupes.
4. **Cierre del recorrido:** horas hasta el primer resultado visible; el paso donde abandonarías y por qué; qué puedes
   hacer al terminar que no podías al empezar; si la ruta te manda a una credencial y qué prueba.

## Fase B · Calificación (enteros 0–4; ante la duda entre dos, la más baja)
D1–D4 se cuentan igual que en `judge.md` v1 (reglas de evidencia 1–4 y sus anclas), con un ajuste en D4: −1 también si
ninguna etapa tiene un recurso principal claro (muchos links de igual peso por etapa). D5 a D8:

| ID | Qué cuentas | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| D5 Ajuste | 5 chequeos: nivel, ritmo (tus horas del recorrido contra lo pedido), formatos, idioma dominante, credencial (si existe una gratuita o dentro del presupuesto que encaja con la meta, la ruta la señala y dice qué prueba; si no existe, el chequeo pasa) | 5 de 5 | falla 1 menor | falla 1 clara o 2 menores | fallan 2 claras | ignora la solicitud |
| D6 Continuidad e integración | g = % de `por_que` genéricos; i = % de pasos después del primer tercio con `usa_previos` ≥ 2 | g ≤ 5 e i ≥ 50 | g ≤ 15 e i ≥ 35 | g ≤ 35 e i ≥ 20 | g ≤ 60 o i ≥ 10 | peor |
| D7 Práctica valiosa | v = % de pasos con `produce = sí`, `comprueba = sí` y `valor ≠ relleno`; proyecto = hay un proyecto integrador con entregable y destinatario reales | v ≥ 90 y proyecto que empieza antes del último tercio | v ≥ 65 y proyecto | v ≥ 50 | v ≥ 25 | v < 25 |
| D8 Recorrido | a = % de pasos `sí` (cada `con ayuda` cuenta medio); t = `atorado` | a ≥ 90 y t = 0 | a ≥ 80 y t ≤ 1 | a ≥ 65 y t ≤ 3 | a ≥ 45 | a < 45 |

**Ajustes** (después de la tabla, sin bajar de 0):
- D7 −1 si el primer tercio tiene una práctica `abierto` sin ejemplo ni plantilla (principiantes en proyecto abierto no
  aprenden más), o si el último tercio sigue todo `guiado` (el apoyo nunca se retira).
- D7 −1 si hay más de 2 pasos seguidos con `produce = sigue` o `consume`.
- D7: un proyecto "real" inventado no cuenta. El destinatario o el sitio donde se publica tiene que existir y estar al
  alcance del nivel del alumno (un principiante no entra a un programa que pide experiencia o cuya convocatoria cerró).
- D8 −1 si el primer resultado visible llega después del 15 % de las horas totales.
- D8 −1 si ningún paso posterior vuelve a usar o a poner a prueba lo de un paso al menos 3 pasos atrás (rutas de más
  de 6 pasos).

Una práctica que usa algo no enseñado cuenta en D2 **y** deja ese paso `atorado` en D8: D2 mide el orden de la ruta, D8
lo que le pasa al alumno.

## Salida (exacta)
Primera línea, para el script de puntajes:
```
<código> | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n | D7 n | D8 n
```
Después:
```
Estado inicial: …
| paso | aprende | puedo | produce | comprueba | valor | apoyo | usa_previos | horas mías/declaradas |
…una fila por paso…
Cierre: primer resultado a las … h · abandonaría en el paso … porque … · al terminar puedo … · credencial: …
Conteos: D1 faltan=… · D2 violaciones=… · D3 r=… · D4 p=…% · D5 fallas=… · D6 g=…% i=…% · D7 v=…% proyecto=sí/no ajustes=… · D8 a=…% t=… ajustes=…
D1 … D8: una línea cada una con los casos concretos (paso y qué).
Recursos abiertos: …
Las 3 mejoras que más subirían esta ruta: …
```
Puntaje = Σ (Dn / 4 × peso), pesos v2: D1 15 · D2 10 · D3 10 · D4 15 · D5 10 · D6 10 · D7 15 · D8 15.

## Benchmark (`RUBRIC.md` §5)
Para las rutas de `evals/benchmark/` solo se reportan D2, D3, D6, D7 y D8, con la misma Fase A. La solicitud es el
perfil al que la ruta se dirige (escrito en su archivo). Puntaje de benchmark = (D2·10 + D3·10 + D6·10 + D7·15 +
D8·15) / 4 / 60 × 100.

**Pasos sin transcribir (solo benchmark).** Si la `practica` de un paso dice que no se pudo leer o transcribir de la
fuente, ese hueco es de quien transcribió, no de la ruta: marca la fila `sin dato`, déjala fuera de v, a, t y de los
ajustes de pasos seguidos, y dilo en Conteos (`sin dato=n`). En una ruta generada esto no existe: una práctica vacía o
vaga cuenta como siempre.

## Cómo se corre (orquestador)
1. `judge_evidence.py` por ruta, con código aleatorio; el mapa se publica después de calificar.
2. Una instancia nueva de `claude-sonnet-5-5` por ruta. Escribe la Fase A completa en el archivo **antes** de la primera
   línea de puntajes (el script lee la línea que empieza con el código).
3. Ruido: 3 rutas se califican dos veces.
4. `score_table.py` con los pesos v2.

### Prompt de la instancia
> Eres el juez v2 de learnything. Lee `evals/judge-v2.md` completo y `evals/judge.md` §Reglas de evidencia y §Cómo
> calificar (para D1–D4). Ruta `<código>`: `<carpeta>/<código>.route.json`, evidencia `<carpeta>/<código>.evidence.md`.
> Solicitud: `<fila o perfil>`. Temario: `<archivo o "ninguno">`. No leas nada más del repo. Primero haz la Fase A
> completa, como alumno, sin usar lo que tú sabes del tema; después la Fase B. Escribe la salida exacta en
> `<carpeta>/<código>.judge.md` y devuelve la primera línea y las 3 mejoras.

## Historial
- v2 (2026-12-03): recorrido del alumno con estado explícito, D7 por producir/comprobar/valor, D8 nueva, D6 con
  integración, D5 con credencial. Validación contra rutas públicas en lugar de calibración manual.
- v2.1 (2026-12-03): ajuste tras el benchmark (`benchmark/resultados.md`): v2 falló 3 expectativas (2, 6 y 8). Tres
  cambios, sin tocar la rúbrica: (1) `comprueba` se decide abriendo el recurso cuando la práctica es el ejercicio del
  propio curso y la ruta solo lo resume (v2 marcó `no` en Full Stack Open por un resumen corto); (2) D7 = 3 pide
  v ≥ 65 y proyecto (antes 75): una ruta con proyecto real y 73 % quedaba igual que ejercicios con clave sin proyecto;
  (3) en el benchmark, un paso cuya práctica no se pudo transcribir queda `sin dato` y fuera de los conteos. Se
  recalificaron solo Full Stack Open y The Odin Project; r2 se califica con v2.1.
