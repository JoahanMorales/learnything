# Ronda r4 · calificada con el juez v2.4, junto con r2 completa (2026-12-04)

> **Estado: plan.** Esta sección se escribió y se subió antes de lanzar el primer juez. Los resultados van debajo
> cuando existan; el plan no se edita después (lo que cambie se anota en «Desvíos»).

## Plan (fijado antes de calificar)

### Qué pregunta responde
Con el mismo juez (`../../judge-v2.md` v2.4, commit `a11f167`), la misma regla de evidencia
(`../../tools/check_evidence.py`, versión `204cf05`, la que marca `no leída` una página que solo es un aviso de
bloqueo) y el mismo calificador (`walk_score.py`, `score_table.py --v24`): ¿r4 es mejor que r2 y que r3, y en qué
dimensiones? No se cambia el juez, la regla del paquete, el calificador, `RUBRIC.md` ni ninguna ruta.

### Muestra (30 instancias, todas `claude-sonnet-5-5`)
- **r4:** las 14 rutas (T01–T14), un juez cada una.
- **r2:** las 13 rutas (T01–T13; r2 no generó T14), un juez cada una. T05, T09 y T11 ya tenían un juez v2.4
  (`../r2/scores-judge-v2.4.md`): se califican de nuevo para que las 13 salgan de la misma corrida, y los valores
  anteriores se reportan al lado como prueba de ruido entre corridas.
- **Segundo juez en 3 rutas de r4**, elegidas por sorteo: `random.Random(2026120404).sample(["r4/T01", …,
  "r4/T14"], 3)` → **T01, T03 y T10**. La semilla se escribió una sola vez, antes de ver el resultado del sorteo.
  En esas tres rutas el puntaje es el promedio de los dos jueces en cada dimensión, como en r3.
- **r3 no se vuelve a calificar:** sus números son los de `../r3/scores-judge-v2.4.md` (17 jueces, esta mañana).
- Códigos nuevos (el mismo generador con esa semilla, sin repetir ninguno usado antes) y orden de lanzamiento
  barajado con la misma semilla, r4 y r2 mezcladas, los tres segundos jueces al final:
  J941 r2/T03 · J267 r4/T12 · J756 r4/T03 · J310 r2/T01 · J943 r2/T05 · J752 r2/T13 · J169 r4/T05 · J674 r4/T04 ·
  J688 r4/T11 · J592 r4/T13 · J656 r2/T08 · J223 r2/T02 · J909 r4/T06 · J634 r2/T04 · J160 r2/T09 · J700 r2/T06 ·
  J959 r4/T07 · J911 r2/T10 · J197 r2/T11 · J376 r4/T01 · J207 r4/T10 · J262 r4/T14 · J162 r4/T08 · J982 r4/T02 ·
  J410 r2/T12 · J440 r4/T09 · J753 r2/T07 · J124 r4/T10 · J343 r4/T03 · J832 r4/T01.
- Tres a la vez. Cada juez recibe solo su paquete (`judge_pack.py`): ruta a ciegas, evidencia, índice y texto de
  las páginas de comprobación, la fila del tema y el temario fijado (T01, T02, T07, T13). No ve puntajes
  anteriores, a otro juez ni las notas del generador. El prompt es el de `judge_pack.py`, sin cambios.
- Presupuesto: 30 subagentes, sin margen. Si un primer juez no entrega una salida que el calificador pueda leer,
  se relanza usando el lugar de un segundo juez todavía no lanzado (en el orden inverso de la lista) y se anota;
  si ya no queda ninguno, la ruta se reporta como no calificada.

### Evidencia: una captura nueva para las 27 rutas
`check_evidence.py capture` abre una vez cada página con Chromium sin interfaz (sin sesión, sin clics), en un
almacén nuevo para esta corrida; las páginas de r2 T05, T09 y T11 se leen otra vez. Una página bloqueada, con error
o sin texto queda `no leída` y no se rodea. El texto de las páginas no entra al repo.

### El campo `chequeo` de r4 y la regla del paquete (dicho antes de calificar)
La regla fijada en `../../benchmark/resultados-v2.4.md` para una ruta generada es: por paso, la URL de cada recurso
y **toda URL escrita en su `practica`**; y toda URL escrita en el bloque `proyecto`. Es la que se usa aquí para r2
y para r4, sin cambios. Lo que esa misma regla produce en cada ronda (contado por script antes de capturar):

| | r2 (13 rutas) | r3 (14) | r4 (14) |
|---|---|---|---|
| Pasos | 191 | 244 | 180 |
| Pasos con alguna URL escrita en la práctica | 1 | 22 | 95 |
| Páginas del plan | 240 | 475 | 429 |
| Páginas que entran solo por estar en la práctica o en `proyecto` (no son recurso) | 1 | 40 | 105 |

- **La regla no trata distinto a r4, pero r4 se escribió para ella.** El playbook v4 manda escribir en la práctica
  la URL de la página de comprobación (y repetirla en `chequeo`); r2 casi nunca escribe una URL en la práctica y
  no tiene bloque `proyecto`. Con la misma regla, el paquete de r4 trae la página de sus comprobaciones y el de r2
  trae solo sus recursos. Una parte de lo que r4 gane en D7 puede ser eso: que el juez **puede ver** la
  comprobación, no que la comprobación sea mejor. Es un cambio real de la ruta (el alumno también recibe la
  dirección exacta), pero no es lo mismo que «mejor práctica», y se reporta separado (ver abajo).
- **Las páginas declaradas en `chequeo` ya están todas en el paquete por la regla fija:** las 95 URL de
  `chequeo.url` de r4 están escritas también en la práctica de su paso (0 quedan fuera, contado por script). Por
  eso «r4 con sus páginas de comprobación declaradas incluidas» **es el mismo paquete** y da el mismo número: no
  hay un segundo paquete que armar. El segundo número que sí se reporta, nunca como titular, es el contrario:
  **D7 de r4 sin el crédito de esas páginas**, calculado por script sobre las tablas de los jueces: cada paso de
  r4 con `comprueba = abierta` cuya `chequeo.url` no es un recurso de la ruta se cuenta como `declarada`. Es una
  cota por script, no un juicio.
- **El juez de r4 ve el campo `chequeo`** (con el texto `vio`): `judge_evidence.py` quita de la ruta a ciegas
  `generador`, `notas`, `costo_generacion` y `log_busquedas`, y no se cambia. El prompt ya dice que lo que la ruta
  afirma de su práctica dice dónde mirar y no da crédito; nombra el campo `comprobacion`, no `chequeo`. r2 y r3
  no traen ese campo. Se revisará en las salidas si algún juez dio `abierta` citando `vio` y no un archivo.

### Qué comparación sostiene cada número
| Número | Qué sostiene | Qué no |
|---|---|---|
| r4 − r2 en los 13 temas compartidos (total y cada dimensión) | La comparación principal: misma corrida, misma captura, mismos jueces mezclados en el orden | Un juez por ruta: la diferencia en un tema solo no dice nada |
| r4 − r3 en los 14 temas | Comparación entre corridas del mismo día: mismas reglas y herramientas, jueces y captura distintos; el paquete de r3 contó como leídas 7 páginas de bloqueo | Más débil que la anterior: incluye el ruido entre corridas |
| r2 T05, T09, T11: corrida anterior contra esta | Ruido entre corridas sobre la misma ruta (juez y captura nuevos) | Son 3 rutas |
| Pares de r4 (T01, T03, T10) | Ruido entre dos jueces con el mismo paquete | Son 3 pares; se juntan con los 3 de r3 (T01, T03, T14) |
| D7 y D7 verificado por ronda | Cuánto de D7 se apoya en algo que el juez vio | Depende de lo que el paquete trae (tabla de arriba) |
| % de comprobaciones externas vistas por ronda | Qué tanto alcanzó el paquete en cada ronda | No mide calidad |
| r4 contra las cinco referencias | Solo D7 y D7 verificado, con los valores de `../../benchmark/resultados-v2.4.md` | Las referencias recibieron otra evidencia (la URL de cada comprobación buscada a mano) |

### Cuándo una diferencia entre rondas es mayor que el ruido (regla fijada aquí)
Sea g la brecha media entre dos juicios de la misma ruta (los 3 pares de r4, los 3 de r3 y las 3 rutas de r2
calificadas dos veces: 9 pares), d la diferencia media por tema entre dos rondas y n los temas.
- **Piso de ruido:** 2.5 × g / √n (dos desviaciones de la media de n diferencias cuando cada juicio tiene ruido de
  juez con brecha media g).
- **Consistencia entre temas:** 2 × desviación estándar de las diferencias por tema / √n.
- «Los datos sostienen que A es mejor que B» solo si d supera **las dos**. Si no supera el piso de ruido se
  escribe «dentro del ruido»; si lo supera pero no la segunda, «no es consistente entre temas». Se aplica al
  total y a cada dimensión, y se reporta además cuántos temas suben y cuántos bajan.

### Límites conocidos antes de empezar
- El juez v2.4 **no cumple sus propios criterios** (`../../benchmark/resultados-v2.4.md`: fallan las expectativas
  2, 9 y 10; ruido de D7 0.22 en el benchmark; 82 % de las comprobaciones de las referencias vistas). Se usa como
  instrumento de trabajo por decisión del dueño.
- Un juez por ruta en 24 de las 27. Sin segundo juez en r2.
- Las horas de r4 se declararon con una tabla fija (regla 50); el juez estima las suyas.
