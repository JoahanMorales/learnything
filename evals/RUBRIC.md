# Rúbrica de evals · rutas de learnything

Qué cuenta como una buena ruta. Todo generador de rutas (el agente libre de la fase 1 y el pipeline barato de la fase 2)
se mide con esta misma rúbrica, sobre los mismos temas (`topics.md`).

**Regla de oro:** el ciclo de mejora nunca edita este archivo ni el set de prueba final. Un cambio a la rúbrica es una
decisión del humano, con su razón escrita en `CHANGELOG` al final de este archivo, y obliga a recalificar las corridas
anteriores para poder compararlas.

## 1. Entrada: la solicitud
Cada tema de `topics.md` es una solicitud con estos campos:

| Campo | Ejemplo | Notas |
|---|---|---|
| `tema` | "Bases de datos" | nombre libre |
| `contexto` | "Materia de 5.º semestre, ESCOM IPN" | opcional |
| `temario` | texto, o ruta a fotos en `evals/inputs/` | opcional; si existe, manda sobre lo que el agente crea que el tema incluye |
| `idiomas` | `["es"]`, `["es","en"]` | orden = preferencia |
| `formatos` | `["video","articulo","libro","curso"]` | los que el usuario aceptó |
| `presupuesto_usd` | `0`, `30`, `100` | total de la ruta |
| `horas_semana` | `5` | ritmo |
| `duracion` | `"8 semanas"` o `"extensa"` | "extensa" = cubrir a fondo sin tope |
| `nivel` | `"desde cero"`, `"ya sé Python"` | punto de partida |

## 2. Salida: la ruta
Una ruta es un JSON en `evals/runs/<run-id>/<tema-id>.json`:

```jsonc
{
  "tema_id": "T02",
  "generador": "agente-v3",            // o "pipeline-v1", etc.
  "conceptos": [                        // el grafo: primero conceptos, luego recursos
    { "id": "c1", "titulo": "Modelo relacional", "prerrequisitos": [], "objetivos": ["..."] }
  ],
  "pasos": [
    {
      "n": 1,
      "conceptos": ["c1"],
      "objetivo": "Qué vas a poder hacer al terminar este paso",
      "recursos": [
        {
          "url": "https://www.youtube.com/watch?v=...",
          "tipo": "video",              // video | articulo | libro | curso | ejercicio
          "titulo": "...",
          "autor": "...",
          "idioma": "es",
          "minutos": 18,
          "costo_usd": 0,
          "por_que": "Por qué este y no otro, y qué agrega sobre el paso anterior",
          "senales": { "vistas": 120000, "likes": 4100, "rating": null, "resenas": null, "publicado": "2024-03-01" },
          "obtenido_con": "q-014"       // id de la búsqueda en el log de procedencia
        }
      ],
      "practica": "Ejercicio o mini proyecto para comprobar el paso"
    }
  ],
  "horas_totales": 38,
  "costo_total_usd": 0,
  "log_busquedas": [ { "id": "q-014", "consulta": "...", "herramienta": "web_search", "resultados": ["url", "..."] } ],
  "costo_generacion": { "tokens": 0, "busquedas": 0, "usd": 0, "segundos": 0 }
}
```

## 3. Compuertas automáticas (pasa o no pasa)
Si una sola falla, la ruta vale **0**, sin importar lo demás. Las revisa un script, no un juez.

| ID | Compuerta | Cómo se revisa |
|---|---|---|
| G1 | Esquema válido | el JSON cumple la forma de la sección 2 |
| G2 | Cero links muertos | HTTP 200 tras redirecciones; videos de YouTube confirmados con `videos.list` (públicos e incrustables) |
| G3 | Procedencia | cada `url` aparece en algún `log_busquedas[].resultados`: ningún link salió de la cabeza del modelo |
| G4 | Idioma | cada recurso está en uno de los `idiomas` pedidos |
| G5 | Presupuesto | `costo_total_usd ≤ presupuesto_usd`, y los recursos con costo son de un `formato` aceptado |
| G6 | Sin duplicados | ninguna URL ni ID de video se repite en toda la ruta |
| G7 | Duración | `horas_totales` dentro de ±25 % de lo que implica `duracion × horas_semana` (no aplica a "extensa") |

## 4. Dimensiones calificadas (0 a 4 cada una) · v2
Las califica el juez de IA (`judge-v2.md`): primero recorre la ruta como alumno y después califica. El humano no tiene
que calificar a mano: el juez se valida contra rutas públicas que ya probaron millones de personas (§5).

| ID | Dimensión | Peso | 4 = excelente | 0 = inaceptable |
|---|---|---|---|---|
| D1 | Cobertura | 15 % | cubre todo el temario dado (o lo esencial del tema), nada importante falta | faltan bloques enteros |
| D2 | Secuencia | 10 % | cada concepto llega después de sus prerrequisitos, también en las prácticas | pide cosas que todavía no se vieron |
| D3 | No repetición | 10 % | ningún paso vuelve a explicar lo que ya se vio, aunque sea con otro recurso | dos o más pasos repiten la misma introducción |
| D4 | Calidad de recursos | 15 % | autores con autoridad, bien reseñados, vigentes, claros; un recurso principal por etapa | recursos flojos, viejos sin razón o de relleno |
| D5 | Ajuste al usuario | 10 % | respeta nivel, ritmo, formatos e idioma; si existe una credencial que encaja con la meta y el presupuesto, la señala y dice qué prueba | ignora lo que pidió |
| D6 | Continuidad e integración | 10 % | un solo hilo: cada `por_que` dice qué agrega, y los pasos posteriores usan lo de varios pasos anteriores | lista de links sueltos, temas aislados |
| D7 | Práctica valiosa | 15 % | en cada paso se produce algo sin mirar el recurso, se sabe cómo comprobarlo, y sirve fuera de la escuela; hay un proyecto real con entregable y destinatario, con apoyo que se va retirando | tarea de relleno: resumir, repasar, cuestionarios para nadie |
| D8 | Recorrido del alumno | 15 % | un alumno con solo el nivel pedido y lo visto en los pasos previos puede hacer cada paso; logra algo visible pronto | el alumno se atora o se pierde |

**Puntaje de la ruta** = Σ (dimensión / 4 × peso), de 0 a 100, si todas las compuertas pasaron; si no, 0.
**Puntaje de una corrida** = promedio sobre los temas, reportado por separado para *desarrollo* y *prueba final*.

**Campos nuevos de la ruta (opcionales en G1, los usan D5–D8):**
- `meta`: `{ "objetivo_final": "...", "evidencia_final": "qué existe al terminar" }`.
- `proyecto`: `{ "titulo", "entregable", "destinatario" (audiencia o beneficiario real), "pasos": [n, ...] }`.
- `credenciales`: lista de `{ "url", "nombre", "emisor", "tipo" (constancia | insignia | examen), "costo_usd", "idioma",
  "que_prueba", "obtenido_con" }`. Sus URL pasan G2 y G3, y su costo cuenta en G5.

## 5. Validar al juez (sin calificación manual)
Un juez sin validar se califica a sí mismo. Antes de confiar en él:
1. **Rutas de referencia.** El juez califica las rutas públicas de `evals/benchmark/` (CS50x, Full Stack Open, The Odin
   Project, etc.: validadas por cientos de miles o millones de alumnos) y los controles con defectos documentados (OSSU:
   demasiado larga; roadmap.sh: mapa de temas sin enseñanza). Solo se califican D2, D3, D6, D7 y D8, que no dependen de
   nuestra solicitud ni de nuestro log de búsquedas.
2. **Qué debe pasar.** Las rutas de referencia quedan arriba de los controles, y el juez nombra en cada control el
   defecto documentado. Si falla en 3 o más de las expectativas escritas *antes* de calificar
   (`benchmark/expectativas.md`), se ajusta el prompt del juez, no la rúbrica, y se repite.
3. **Ruido.** 3 rutas se califican dos veces; un cambio menor que ese ruido no cuenta.
4. Cada corrida guarda la versión del juez. La hoja `evals/calibration/` queda como opción para quien quiera calificar.

## 6. El ciclo de mejora
1. **Fase 1 · agente libre:** el agente genera las rutas de los temas de desarrollo con búsqueda web y su criterio, y
   anota en `PLAYBOOK.md` qué búsquedas, fuentes y reglas funcionaron.
2. Se califican. El agente lee dónde perdió puntos, actualiza `PLAYBOOK.md` y repite. Cada vuelta es una carpeta nueva en
   `runs/`; nunca se sobrescribe una corrida anterior.
3. Se para cuando dos vueltas seguidas no suben el puntaje de desarrollo, o al llegar a 5 vueltas.
4. Solo entonces se corre la **prueba final** una vez. Ese es el puntaje de referencia del agente.
5. **Fase 2 · destilar:** el playbook se convierte en un pipeline fijo con modelos baratos. Se usa cuando llegue a ≥ 90 %
   del puntaje de referencia en la prueba final, con su costo por ruta registrado.

Cada corrida registra costo, tiempo y la versión del playbook, para comparar calidad contra costo.

## CHANGELOG
- v1 (2026-12-01): primera versión, propuesta por el agente; pendiente de que el humano la apruebe.
- v2 (2026-12-03): decisión del humano. Motivos: (1) no va a calibrar a mano, el juez se valida contra rutas públicas
  ya probadas; (2) las prácticas se sentían "de escuela": D7 pasa de 5 % a 15 % y exige producir, comprobar y servir
  para algo real, con proyecto y destinatario; (3) nueva D8, el juez recorre la ruta como alumno; (4) D6 mide también
  integración, para no partir el aprendizaje en piezas sueltas; (5) D5 pide señalar credenciales cuando encajan.
  Pesos v1 → v2: D1 20→15, D2 15→10, D3 20→10, D4 20→15, D5 10, D6 10, D7 5→15, D8 0→15. Base de evidencia:
  `docs/research/pedagogia/`. Obliga a recalificar r2 con el juez v2 antes de comparar con r3.
