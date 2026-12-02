# Juez · prompt fijo para calificar rutas (v1)

Prompt versionado que `RUBRIC.md` §4 pide. Cada corrida guarda qué versión del juez la calificó. Cambiar este prompt no
cambia la rúbrica; si el juez se desvía del humano (§5), se ajusta este archivo y se sube la versión.

**Estado:** v1, sin calibrar contra el humano (§5 pendiente: el humano aún no calificó 5 rutas a mano). Sí se mide su
ruido: cada corrida vuelve a calificar 3 rutas con instancias nuevas y reporta la diferencia (test–retest).

## Por qué v1 (qué falló en v0)
En r1, cuatro instancias de v0 calificaron con evidencia distinta: una abrió temarios y comprobó videos, otra no abrió
nada. La media por juez iba de 61.2 a 73.8, así que el orden de los temas dependía del juez que tocó. v1 fija tres cosas:
1. **Una sola configuración:** el mismo modelo (`claude-sonnet-5-5`), este mismo prompt y una instancia nueva por ruta.
2. **La misma evidencia para todos:** un script (`evals/tools/judge_evidence.py`) comprueba con oEmbed *cada* video,
   clasifica la autoridad de *cada* recurso y entrega la ruta **a ciegas** (sin `generador`, `notas`, costo ni log), con
   un código opaco en vez del id de la corrida. El juez no sabe qué ronda está calificando.
3. **Anclas numéricas:** cada nota sale de un conteo que el juez escribe, no de una impresión.

## Qué recibe cada instancia
- `<código>.route.json`: la ruta a ciegas. `<código>.evidence.md`: la evidencia del script.
- La fila del tema en `evals/topics.md` (solo esa) y `RUBRIC.md` §4.
- Si el tema tiene temario: el texto del temario fijado para ese tema (`evals/syllabi.md` dice cuál y de dónde).

## Reglas de evidencia (obligatorias)
1. **Temario:** si el tema tiene temario, ábrelo y léelo completo *antes* de mirar los pasos. Escribe la lista de sus
   unidades y subtemas. Sin temario, escribe tú la lista de 8–15 bloques esenciales del tema para el nivel pedido,
   también antes de mirar los pasos.
2. **Videos:** usa el bloque oEmbed de la evidencia. Un video que no responde 200, o cuyo título no coincide y al
   revisarlo no es lo que dice la ruta, es un recurso falso: baja D4 (abajo).
3. **Autoridad:** usa el nivel de cada recurso de la evidencia (`alta`, `media`, `institucional`, `baja`, `sin señal`).
   Puedes reclasificar un recurso `sin señal` o `baja` como con autoridad **solo** con un hecho que escribas: editorial
   o universidad que lo publica, autor reconocido en el área (con cargo u obra), u organismo oficial. "Parece bueno" no
   cuenta. Un video sin vistas observadas sigue `sin señal` aunque el canal te suene.
4. Puedes abrir **a lo más 5** recursos (WebFetch o la página del video) para confirmar nivel, contenido o una sospecha
   de repetición. Di cuáles abriste.
5. No leas nada más: ni notas del generador, ni otras rutas, ni puntajes anteriores.

## Cómo calificar (enteros 0–4; ante la duda entre dos, la más baja)
| ID | Qué cuentas | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| D1 Cobertura | subtemas de tu lista (regla 1) sin paso que los cubra; un subtema visto solo "de pasada" cuenta medio | 0 faltan | ≤ 2 menores | ≥ 3, o un bloque completo | varios bloques | casi todo |
| D2 Secuencia | violaciones: un recurso o una **práctica** que usa algo que se enseña después o nunca; una sección de libro saltada de la que depende otra citada | 0 | 1 | 2–3 | 4–5 | ≥ 6 |
| D3 No repetición | repeticiones: un recurso que vuelve a explicar un subtema que otro recurso (del mismo paso o de uno anterior) ya explicó, sin que su `por_que` diga otra función (ejercicios resueltos, laboratorio, demostración); cada curso o video largo citado completo que se traslapa con pasos siguientes. r = repeticiones / pasos | 0 | r ≤ 0.15 | r ≤ 0.40 | r ≤ 0.70 | r > 0.70 |
| D4 Calidad | p = % de recursos `baja` o `sin señal` tras tus reclasificaciones con hecho escrito | p ≤ 10 | p ≤ 25 | p ≤ 50 | p ≤ 75 | p > 75 |
| D5 Ajuste | 4 chequeos: nivel (inicio y cada recurso), ritmo (horas), mezcla de formatos pedidos, idioma preferido dominante | 4 de 4 | falla 1 menor | falla 1 clara o 2 menores | fallan 2 claras | ignora la solicitud |
| D6 Continuidad | g = % de `por_que` genéricos (no dicen qué agregan sobre lo anterior ni por qué este recurso) | g ≤ 5 | g ≤ 15 | g ≤ 35 | g ≤ 60 | g > 60 |
| D7 Práctica | % de pasos con práctica concreta **y** criterio de éxito comprobable | 100 | ≥ 85 | ≥ 60 | ≥ 30 | < 30 |

**Ajustes de D4** (después de la tabla, sin bajar de 0): −1 si hay al menos un recurso falso (regla 2); −1 si un solo
autor da más del 40 % de los recursos y no es el libro o curso base declarado como tal en `por_que`; −1 si hay
recursos técnicos de más de 6 años donde la vigencia importa, sin razón escrita.

Una práctica que usa algo no enseñado cuenta en D2, no en D7. Una repetición cuenta en D3 una sola vez.

## Salida (exacta)
Primera línea, para el script de puntajes:
```
<código> | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n | D7 n
```
Después:
```
Conteos: D1 faltan=… · D2 violaciones=… · D3 repeticiones=…/pasos=… · D4 p=…% (reclasificados: …) · D5 fallas=… · D6 g=…% · D7 …%
Temario o lista esencial: …
D1: … (pasos)
D2: … (cada violación: paso y qué usa antes de tiempo)
D3: … (cada repetición: paso, recurso y qué repite)
D4: … (reclasificaciones con su hecho; recursos falsos; ajustes)
D5: …
D6: … (ejemplos de por_que genéricos)
D7: …
Recursos abiertos: …
Peor problema: …
```

Puntaje = Σ (Dn / 4 × peso) con los pesos de `RUBRIC.md` §4 (D1 20, D2 15, D3 20, D4 20, D5 10, D6 10, D7 5), si todas
las compuertas pasaron; si no, 0.

## Cómo se corre (orquestador)
1. `python -I evals/tools/judge_evidence.py RUTA.json CÓDIGO CARPETA` para cada ruta (códigos aleatorios; el mapa
   código → ruta se guarda aparte y se publica solo después de calificar).
2. Una instancia nueva de `claude-sonnet-5-5` por ruta, con el prompt de abajo. Ninguna generó rutas.
3. Ruido: 3 rutas se califican otra vez con instancias nuevas; se reporta la diferencia por dimensión. Un cambio entre
   rondas menor que ese ruido no cuenta como mejora.
4. `python evals/tools/score_table.py` arma la tabla y el promedio desde las salidas.

### Prompt de la instancia
> Eres el juez v1 de learnything. Lee `evals/judge.md` (todo) y sigue sus reglas al pie de la letra. Califica la ruta
> `<código>`: `<carpeta>/<código>.route.json` con su evidencia `<carpeta>/<código>.evidence.md`. Solicitud (fila de
> `evals/topics.md`, ya copiada aquí; no abras ese archivo): `<fila>`. Lee también `evals/RUBRIC.md` §4. Temario:
> `<archivo o "ninguno">`. No leas nada más del repo. Escribe tu salida exacta (formato de judge.md §Salida) en
> `<carpeta>/<código>.judge.md` y devuélvela también como respuesta.

## Historial
- v0 (2026-12-01, r1): primera versión, escrita antes de ver resultados de la ronda 1. Cuatro instancias con evidencia
  distinta; medias por juez de 61.2 a 73.8.
- v1 (2026-12-02, r2): una configuración (Sonnet 5.5, instancia nueva por ruta), evidencia de script con oEmbed de cada
  video y nivel de autoridad de cada recurso, ruta a ciegas, temario fijado y obligatorio, anclas numéricas, ruido
  medido con 3 recalificaciones. Recalificó r1 (`runs/r1/scores-judge-v1.md`) y calificó r2.
