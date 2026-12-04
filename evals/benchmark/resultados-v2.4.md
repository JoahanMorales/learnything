# Resultados del benchmark · juez v2.4 (2026-12-04)

Este archivo tiene dos partes. La **parte 1** (qué cambia, muestra y criterios de éxito) se escribió y se subió
**antes de correr ningún juez v2.4**; no se edita después. La **parte 2** (resultados) se agrega al terminar. Los
resultados de v2.3 siguen en `resultados-v2.3.md`, los de v2.2 en `resultados-v2.2.md` y los de v2.0 y v2.1 en
`resultados.md`.

## Parte 1 · Qué cambia, qué se va a correr y qué cuenta como éxito (fijado antes de calificar)

### Qué es v2.4
`../judge-v2.md` §«v2.4» y su historial. v2.3 no cumplió sus criterios porque los jueces vieron 9 % de las
comprobaciones de las cinco rutas de referencia. v2.4 no cambia cuánto vale cada cosa: cambia **qué puede ver el
juez** y cierra tres reglas que v2.3 dejó abiertas.

1. **Evidencia de comprobación leída una vez, con navegador** (`../tools/check_evidence.py`). Antes de calificar, un
   Chromium real abre cada página de comprobación de la ruta, espera a que corra su JavaScript y guarda el texto que
   quedó en la página, sin resumir, en el paquete del juez (`<código>.checks.md` y `<código>.checks/`). Los dos jueces
   de una ruta reciben el mismo paquete. Una página que no se pudo leer queda anotada con su motivo. El juez verifica
   **todos** los pasos contra el paquete; sus aperturas en vivo bajan de 14 a 4 y no dan crédito de comprobación.
2. **Las cinco rutas de referencia se retranscriben** en `transcripciones-v2.4/`, con las mismas unidades (los mismos
   pasos, en el mismo orden) que la transcripción anterior, y con un campo nuevo por paso, `comprobacion`: la URL
   donde vive la comprobación de esa unidad (la página del problema, la lección del proyecto, la página de ejercicios,
   el ejercicio o la prueba de unidad), qué hay ahí y cómo se encontró esa URL. La `practica` se reescribe solo con lo
   que esas páginas dicen; no se agrega nada que el curso no tenga. Las transcripciones anteriores no se tocan.
3. **Umbral de `abierta`** con ejemplos, **regla del integrador** cuando hay varios candidatos y **ajuste
   proporcional** por práctica `abierto` en el primer tercio (`../judge-v2.md` §«v2.4», puntos 2 a 4).

### Qué páginas entran al paquete (regla fija, igual para todos)
- **Ruta de referencia retranscrita:** las URL de `comprobacion` de cada paso y las de `proyecto.destino`.
- **Ruta generada (r3, r2):** no tiene ese campo y no se edita. Entran, por paso, la URL de cada recurso y toda URL
  escrita en su `practica`; y toda URL escrita en el bloque `proyecto`. Sin elegir: todas.
- Una URL se lee una vez por ruta aunque la usen varios pasos. Sin iniciar sesión, sin crear cuentas, sin aceptar
  avisos de consentimiento y sin responder verificaciones de robot: una página que pide cualquiera de esas cosas
  queda como la página la mostró y, si no trae contenido, `no leída`. No se interactúa con la página (no se contesta
  ningún ejercicio): se guarda lo que muestra al cargar.
- Un PDF se guarda como el texto de sus páginas (`pdf_text.py`); si no tiene texto, `no leída`.

### Qué se vio antes de fijar esto
- Todos los resultados de v2.3 (`resultados-v2.3.md`), que son la razón de estos cambios.
- La aritmética v2.4 sobre las 30 salidas v2.3 ya publicadas (no es una calificación v2.4): cambia una sola, el
  segundo juez de CS50x, de 1.02 a 1.77 (un paso `abierto` de cuatro en el primer tercio: −0.25 en vez de −1).
- Dos páginas de prueba para saber si el navegador servía: la del problema Cash de CS50x (el texto trae `check50`) y
  la página del curso de estadística de Khan Academy (cargó la lista de unidades, que a los jueces v2.3 no les cargó).
- La regla del integrador se escribió sabiendo que en v2.3 los dos jueces de The Odin Project eligieron proyectos
  distintos (portafolio en GitHub Pages desde el paso 2, `público`, p = 1; Odin-Book en el paso 10, `persona`,
  p = 0.56). La regla elegida («una colección no reúne; entre los que cumplen, el que reúne más pasos») sale de la
  definición que ya existía («un proyecto de unidad que no se reúne con los demás» no cuenta) y **no** es la que más
  favorece a esa ruta: un proyecto final tardío no pasa de m = 0.75. Publicar cada proyecto ya cuenta en `valor`.
- Ningún juez v2.4 se ha corrido. Nada de lo anterior se ajusta después de ver puntajes v2.4.

### Presupuesto y muestra
La sesión tiene unos 30 subagentes (3 a la vez). Se corren **30 instancias nuevas de `claude-sonnet-5-5`**, la misma
muestra que v2.3, para poder comparar versión contra versión:

| Conjunto | Qué se corre | Instancias | Cómo se eligió |
|---|---|---|---|
| Benchmark | CS50x, The Odin Project, Full Stack Open, Khan Estadística y Khan Educación financiera (retranscritas), con **2 jueces** cada una | 10 | Las 5 rutas que nombran las expectativas 2, 5, 6 y 9. Las otras 8 no se recalifican |
| r2 | T09, T05 y T11 con **1 juez** | 3 | Las mismas de v2.3: las 3 rutas de r2 con D7 más alto en v2.2, las que deciden la expectativa 9; T11 es la de la 10 |
| r3 | Las 14 rutas con **1 juez**; **segundo juez** en T01, T03 y T14 | 17 | Las 14 para la distribución (C3 y C4). Los 3 pares son los de v2.3 (salieron de `random.Random(20261203).sample`) |

- **Orden de prioridad** si el tope de subagentes corta antes de 30: benchmark (10), r2 (3), r3 primer juez (14) y al
  final los segundos jueces de r3 en el orden T01, T03, T14. Lo que no se corra se dice, y el criterio que dependa de
  ello se reporta con lo que haya, marcado como incompleto.
- Sin reserva. Si una instancia falla sin dejar salida, se repite una vez si el tope lo permite, y se dice.
- Cada instancia recibe solo su ruta a ciegas (código nuevo), su evidencia, su paquete de comprobaciones, la
  solicitud y `juez.md` (las reglas v2.4 que extrae `tools/judge_brief.py`). No ve puntajes anteriores, ni a otro
  juez, ni este archivo.
- **Lo que esta muestra no decide:** el ruido sobre las 13 rutas del benchmark; un promedio de r2 con v2.4 sobre sus
  13 rutas; las expectativas 1, 3, 4 y 7 (no se remiden); y la expectativa 9 **en firme** para las 10 rutas de r2 sin
  juez v2.4: para ellas solo hay una cota (abajo). Si una cota queda arriba de una referencia, la 9 cuenta como
  falla, igual que en v2.3, aunque un juez v2.4 quizá la bajaría.

### Cómo se leen las expectativas con v2.4 (`expectativas.md` no cambia; igual que en v2.3)
- El valor de una ruta es el promedio de sus instancias v2.4 (una o dos). «D7 ≥ 3» es ≥ 3.00.
- **Remedidas:** 2 (CS50x, Full Stack Open y The Odin Project con D7 ≥ 3.00) · 5 (The Odin Project y Full Stack Open
  con D6 ≥ 3) · 6 (las dos de Khan con D7 menor que The Odin Project) · 8 (ninguna de las 5 de referencia
  recalificadas promedia más de 2 `atorado`).
- **9, sentido estricto con lo que hay:** T09, T05 y T11 de r2 (v2.4, un juez) quedan por debajo de CS50x **y** de
  The Odin Project (v2.4, dos jueces). Para las otras 10 rutas de r2 se usa la fórmula v2.4 sobre su tabla v2.1, que
  es una cota superior (celdas viejas con crédito completo); si alguna cota queda arriba de las dos referencias o de
  una, la 9 falla.
- **10:** T11 queda entre las 3 primeras de r2 en D7, contando las 3 rutas v2.4 y las cotas de las otras 10.
- **No remedidas (1, 3, 4, 7):** conservan su resultado v2.2 y se marcan así.

### Los criterios de éxito
C1 a C4 son los de v2.3, sin cambios. Se agrega C5, y la razón es esta: en v2.3, C4 pasaba en 13 de 14 rutas «según
la letra» solo porque el D7 verificado de las referencias era bajo por no haber podido ver sus comprobaciones. C5
mide eso directamente, para que un C4 aprobado signifique algo.

v2.4 **cumple** solo si pasan los cinco. Si falla alguno se dice cuál y qué se probaría después; no se ajusta el juez
para que pase.

| # | Criterio | Pasa si |
|---|---|---|
| C1 | Expectativas | La 9 pasa **y** fallan menos de 3 de las 10 (las no remedidas cuentan con su resultado v2.2) |
| C2 | Ruido de D7 | El promedio de la diferencia absoluta de D7 entre los dos jueces, en los 8 pares (5 del benchmark y 3 de r3), es ≤ 0.50. Se reporta aparte el del benchmark, el de r3 y el máximo |
| C3 | r3 sin techo | En las 14 rutas de r3: a lo más 2 con D7 ≥ 3.90, y la desviación estándar de D7 (poblacional) es ≥ 0.30 |
| C4 | Las referencias no quedan abajo sin razón | Para cada ruta de r3 con D7 mayor que el de CS50x o el de The Odin Project, su **D7 verificado** también es mayor que el D7 verificado de esa referencia. Si alguna ruta queda arriba solo por crédito no verificado, C4 falla y se dice cuántas |
| C5 | Las comprobaciones de las referencias se ven | En las 10 salidas del benchmark, al menos **60 %** de los pasos con dato en `comprueba` quedan `sí` o `abierta` (v2.3: 12 de 138, 9 %), **y** ninguna de las 5 rutas queda en 0 % |

Además de los criterios se reporta, sin umbral: por referencia, la parte de comprobaciones vistas antes (v2.3) y
después; la distribución de D7; qué se movió y por qué; el costo; las páginas que siguieron sin leerse; y los desvíos.
