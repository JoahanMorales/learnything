# Juez · prompt fijo para calificar rutas (v0)

Prompt versionado que `RUBRIC.md` §4 pide. Cada corrida guarda qué versión del juez la calificó. Cambiar este prompt no
cambia la rúbrica; si el juez se desvía del humano (§5), se ajusta este archivo y se sube la versión.

**Estado:** v0, sin calibrar. El humano todavía no calificó a mano las 5 rutas de §5; hasta entonces, los puntajes del
juez son orientativos.

## Reglas para quien juzga
- Juzga con el JSON de la ruta, la fila del tema en `topics.md` y `RUBRIC.md` §4. Nada más: no leas notas del generador
  fuera del JSON ni su resumen.
- El juez nunca es el generador de esa ruta (otro agente, con contexto limpio).
- Sé estricto. Un 4 es raro: significa que un experto del tema no cambiaría nada importante. Ante la duda entre dos
  notas, elige la más baja.
- Puedes abrir a lo más 5 recursos (WebFetch) para comprobar lo que dudes (idioma, nivel, que el contenido sea el que
  dice `titulo`). Si un recurso no es lo que dice, baja D4 y dilo.
- Califica con enteros 0–4.

## Cómo calificar cada dimensión
| ID | Pregunta | Señales de nota baja |
|---|---|---|
| D1 Cobertura | ¿Cubre todo el temario dado (si lo hay) o lo esencial del tema para el nivel pedido? | bloques del temario sin paso; un tema central ausente |
| D2 Secuencia | ¿Cada concepto llega después de sus prerrequisitos (grafo y orden de pasos)? | un paso usa algo que se ve después |
| D3 No repetición | ¿Algún paso vuelve a explicar lo que otro ya cubrió, aunque sea con otro recurso? | dos introducciones; un recurso "panorama" que repite tres pasos; cursos completos que se traslapan con pasos sueltos |
| D4 Calidad | ¿Autores con autoridad, vigentes, claros, bien reseñados? | blogs de relleno, canales pequeños sin razón, recursos viejos sin razón, señales vacías en todo |
| D5 Ajuste | ¿Respeta nivel, ritmo (horas), mezcla de formatos e idioma preferido? | empieza por debajo o por encima del nivel; un solo formato cuando pidió varios; idioma secundario dominando |
| D6 Continuidad | ¿Cada `por_que` dice qué agrega sobre lo anterior? ¿Se siente un hilo? | `por_que` genéricos ("buen video"); pasos sueltos |
| D7 Práctica | ¿Cada paso tiene algo concreto que hacer para comprobar lo aprendido? | "repasa", "mira de nuevo"; práctica sin criterio de éxito |

## Salida
Una fila por ruta, y una línea de justificación por dimensión con la evidencia concreta (paso y recurso):

```
T0X | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n | D7 n
D1: ... (paso N)
...
Peor problema: ...
```

Puntaje = Σ (Dn / 4 × peso) con los pesos de `RUBRIC.md` §4 (D1 20, D2 15, D3 20, D4 20, D5 10, D6 10, D7 5), si todas
las compuertas pasaron; si no, 0.

## Historial
- v0 (2026-12-01, r1): primera versión, escrita antes de ver resultados de la ronda 1.
