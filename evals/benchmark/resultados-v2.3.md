# Resultados del benchmark · juez v2.3 (2026-12-03)

Este archivo tiene dos partes. La **parte 1** (criterios de éxito y muestra) se escribió y se subió **antes de correr
ningún juez v2.3**; no se edita después. La **parte 2** (resultados) se agrega al terminar. Los resultados de v2.2
siguen en `resultados-v2.2.md` y los de v2.0 y v2.1 en `resultados.md`.

## Parte 1 · Qué cuenta como éxito y qué se va a correr (fijado antes de calificar)

### Qué es v2.3
`../judge-v2.md` §«v2.3» y su historial. En corto: `comprueba` distingue la comprobación que el juez vio (`sí`,
`abierta`) de la que la ruta solo declara (`declarada`, `sin abrir`) y de la que no detecta errores (`débil`); `valor`
no da crédito por etiquetas; el proyecto es graduado (p = d × f × m: destino, factible, inicio); el ajuste por último
tercio `guiado` es proporcional; los PDF se leen con `tools/pdf_text.py`. D1–D6 y D8 no cambian.

### Qué se vio antes de fijar la fórmula (y qué se cambió por eso)
La fórmula v2.3 se probó sobre las tablas **v2.2 ya publicadas** (celdas viejas: `sí` y `real` valen crédito
completo), sin correr ningún juez. Eso no es una calificación v2.3: es la misma tabla con otra aritmética.
- Con la primera versión de f (factible = promedio de `puedo`, con `con ayuda` = 0.5), CS50x bajaba de 3.17 a 2.80:
  su proyecto final es un solo paso y los dos jueces v2.2 lo dejaron `con ayuda`, así que p se partía a la mitad.
  `con ayuda` quiere decir «falta algo menor que una búsqueda rápida resuelve»: eso es factible. **f se cambió a
  «fracción de los pasos del proyecto que no están `atorado`»** antes de correr nada. Con ese cambio la fórmula v2.3
  sobre las tablas v2.2 deja CS50x en 3.17, The Odin Project en 3.16 y Full Stack Open en 3.55 (igual que v2.2).
- En Khan Estadística los dos jueces v2.2 difieren en `apoyo` (uno marca `guiado` todo el último tercio, el otro
  menos de la mitad): el ajuste proporcional no cierra esa brecha (1.00). Por eso v2.3 define los tres valores de
  `apoyo`. No se sabe si basta; se mide abajo.
- r3 con la fórmula v2.3 sobre sus tablas v2.2: D7 promedio 3.73 (antes 3.81), con T04, T05 y T09 todavía en 4.00.
  Es decir: la aritmética sola no quita el techo; lo que se pone a prueba es si los jueces, con las definiciones
  nuevas, dejan de dar `sí` a lo que no vieron.
Nada más se ajustó, y nada se ajustará después de ver puntajes v2.3.

### Presupuesto y muestra
La sesión tiene unos 30 subagentes (3 a la vez). Calificar todo con dos jueces serían 80 (13 del benchmark, 14 de r3
y 13 de r2, por dos). Se corren **30 instancias nuevas de `claude-sonnet-5-5`**, elegidas así antes de ver ningún
puntaje v2.3:

| Conjunto | Qué se corre | Instancias | Cómo se eligió |
|---|---|---|---|
| Benchmark | CS50x, The Odin Project, Full Stack Open, Khan Estadística, Khan Educación financiera, con **2 jueces** cada una | 10 | Son las 5 rutas que nombran las expectativas sobre D7 (2, 6 y 9) y la 5. Las otras 8 no se recalifican |
| r3 | Las 14 rutas con **1 juez**; un **segundo juez** en T01, T03 y T14 | 17 | Las 14 para ver la distribución completa. Las 3 con segundo juez salieron de `random.Random(20261203).sample(T01…T14, 3)` |
| r2 | T09, T05 y T11 con **1 juez** | 3 | Son las 3 rutas de r2 que con v2.2 quedaron arriba de CS50x y The Odin Project (las 3 de D7 más alto); con ellas se decide la expectativa 9 |

- Ruido (dos jueces de la misma ruta): **8 pares** (5 del benchmark y 3 de r3).
- No queda ninguna instancia de reserva. Si una falla sin dejar salida, se repite una vez y se dice.
- Cada instancia recibe solo su ruta a ciegas (código nuevo), su evidencia, la solicitud y `juez.md` (las reglas
  v2.3 que extrae `tools/judge_brief.py`). No ve puntajes anteriores, ni a otro juez, ni este archivo.
- Lo que la muestra no permite: medir el ruido sobre las 13 rutas del benchmark (el criterio de v2.2), dar un
  promedio de r2 con v2.3 sobre sus 13 rutas, ni remedir las expectativas 1, 3, 4 y 7.

### Cómo se leen las expectativas con v2.3 (`expectativas.md` no cambia)
- El valor de una ruta es el promedio de sus instancias v2.3 (una o dos). «D7 ≥ 3» es ≥ 3.00.
- **Remedidas:** 2 (CS50x, Full Stack Open y The Odin Project con D7 ≥ 3.00) · 5 (The Odin Project y Full Stack Open
  con D6 ≥ 3) · 6 (las dos de Khan con D7 menor que The Odin Project) · 8 (ninguna de las 5 de referencia
  recalificadas promedia más de 2 `atorado`).
- **9, sentido estricto con lo que hay:** T09, T05 y T11 de r2 (v2.3, un juez) quedan por debajo de CS50x **y** de
  The Odin Project (v2.3, dos jueces). Para las otras 10 rutas de r2 se reporta la fórmula v2.3 sobre su tabla v2.1,
  que con las mismas celdas es una cota superior (v2.3 no da más crédito que v2.2 a ninguna celda); si alguna cota
  queda arriba de las dos referencias, la 9 falla.
- **10:** T11 queda entre las 3 primeras de r2 en D7, contando las 3 rutas v2.3 y las cotas de las otras 10.
- **No remedidas (1, 3, 4, 7):** conservan su resultado v2.2 y se marcan así. La 1 se reporta además con las 5 rutas
  v2.3 y la fórmula v2.3 sobre las tablas v2.2 de las otras 8.

### Los cuatro criterios de éxito
v2.3 **cumple** solo si pasan los cuatro. Si falla alguno se dice cuál y qué se probaría después; no se ajusta el
juez para que pase.

| # | Criterio | Pasa si |
|---|---|---|
| C1 | Expectativas | La 9 pasa **y** fallan menos de 3 de las 10 (las no remedidas cuentan con su resultado v2.2) |
| C2 | Ruido de D7 | El promedio de la diferencia absoluta de D7 entre los dos jueces, en los 8 pares, es ≤ 0.50. Se reporta aparte el del benchmark (5) y el de r3 (3), y el máximo |
| C3 | r3 sin techo | En las 14 rutas de r3: a lo más 2 con D7 ≥ 3.90, y la desviación estándar de D7 (poblacional) es ≥ 0.30. Con v2.2.1 eran 9 rutas con D7 ≥ 3.90 y desviación 0.23 |
| C4 | Las referencias no quedan abajo sin razón | Para cada ruta de r3 con D7 mayor que el de CS50x o el de The Odin Project, su **D7 verificado** (solo `sí` y `abierta`; `persona` como `sin destinatario`) también es mayor que el D7 verificado de esa referencia. La razón escrita es, entonces, práctica que el juez vio. Si alguna ruta queda arriba solo por crédito no verificado, C4 falla y se dice cuántas |

## Parte 2 · Resultados

(pendiente: se escribe al terminar las 30 instancias)
