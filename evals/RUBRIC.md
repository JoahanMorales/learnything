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

## 4. Dimensiones calificadas (0 a 4 cada una)
Las califica un juez de IA con un prompt fijo y versionado (`judge.md`, cuando exista) y, sobre una muestra, el humano.

| ID | Dimensión | Peso | 4 = excelente | 0 = inaceptable |
|---|---|---|---|---|
| D1 | Cobertura | 20 % | cubre todo el temario dado (o lo esencial del tema), nada importante falta | faltan bloques enteros |
| D2 | Secuencia | 15 % | cada concepto llega después de sus prerrequisitos | pide cosas que todavía no se vieron |
| D3 | No repetición | 20 % | ningún paso vuelve a explicar lo que ya se vio, aunque sea con otro recurso | dos o más pasos repiten la misma introducción |
| D4 | Calidad de recursos | 20 % | autores con autoridad, bien reseñados, vigentes, claros | recursos flojos, viejos sin razón o de relleno |
| D5 | Ajuste al usuario | 10 % | respeta nivel, ritmo, mezcla de formatos y preferencia de idioma | ignora lo que pidió |
| D6 | Continuidad | 10 % | cada `por_que` explica qué agrega sobre lo anterior; se siente un solo hilo | lista de links sin hilo |
| D7 | Práctica | 5 % | cada paso tiene algo que hacer para comprobar que se aprendió | solo consumir contenido |

**Puntaje de la ruta** = Σ (dimensión / 4 × peso), de 0 a 100, si todas las compuertas pasaron; si no, 0.
**Puntaje de una corrida** = promedio sobre los temas, reportado por separado para *desarrollo* y *prueba final*.

## 5. Calibrar al juez
Un juez sin calibrar se califica a sí mismo. Antes de confiar en él:
1. El humano califica a mano al menos 5 rutas, con las mismas dimensiones.
2. Se mide el acuerdo juez–humano por dimensión. Si el juez se desvía más de 1 punto en promedio en alguna, se ajusta
   el prompt del juez (no la rúbrica) y se repite.
3. Cada corrida guarda la versión del juez que la calificó.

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
