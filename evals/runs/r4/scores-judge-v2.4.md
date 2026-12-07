# Ronda r4 · calificada con el juez v2.4, junto con r2 completa (2026-12-04)

**Con el juez v2.4: r2 = 69.9 (13 temas) · r3 = 75.1 (14; 76.0 en los 13 compartidos) · r4 = 78.2 (14; 78.5 en los 13).
D7: r2 1.69 · r3 3.11 · r4 3.33.**

- **«r4 es mejor que r2»: los datos lo sostienen.** +8.5 puntos en los 13 temas compartidos (12 suben, 1 baja), más
  que el piso de ruido (3.0) y que la variación entre temas (3.8). Casi todo viene de D7: +1.63 (los 13 suben),
  6.1 de los 8.5 puntos. También lo sostienen D2 (+0.42) y, en contra, D3 (−0.42, en el límite de la regla).
- **«r4 es mejor que r3»: los datos no lo sostienen.** +3.2 puntos en 14 temas (9 suben, 5 bajan). Supera el piso de
  ruido de jueces (2.9) por 0.2 y no supera la variación entre temas (4.0): no es consistente entre temas. D7 +0.23
  (10 suben, 4 bajan), tampoco consistente. Lo único que la regla sostiene entre r3 y r4 es D2 (+0.46) y el D7
  verificado (+0.75).
- **La ventaja de r4 en D7 depende en buena parte de que el juez puede ver sus comprobaciones.** r4 escribe en la
  práctica la URL de la página de comprobación y la regla del paquete la recoge: el paquete mostró 86 % de las
  comprobaciones externas de r4, 53 % de las de r3 y 42 % de las de r2. Quitando por script el crédito de esas páginas
  (segundo número, no titular): **D7 de r4 = 2.92 y total 76.7**. Contra r2 la ventaja se mantiene (+7.0 puntos,
  D7 +1.21, 12 de 13 suben). Contra r3 desaparece: D7 −0.18 y total +1.6, dentro del ruido.
- r3 también es mejor que r2 con la misma regla (+6.1 puntos, D7 +1.45, los 13 suben): el salto grande fue de r2 a
  r3; de r3 a r4 el instrumento no distingue.

Antes de usar los números:
1. **El juez v2.4 no cumple sus propios criterios** (`../../benchmark/resultados-v2.4.md`). Es el instrumento de
   trabajo por decisión del dueño.
2. **Un juez por ruta** en 11 de 14 rutas de r4 y en las 13 de r2. En r4 T03 los dos jueces difieren en 1.55 de D7
   y 8.5 puntos: una ruta sola no dice nada.
3. **r3 no se volvió a calificar:** sus números son de la corrida de esta mañana (otros jueces, otra captura).
4. Las tres rondas no recibieron la misma evidencia en la práctica aunque la regla es la misma (punto 3 del
   resumen y «Plan»).

## Cómo se corrió
- Plan fijado y subido antes del primer juez (commit `fb50b6f`; va íntegro al final de este archivo).
- `../../judge-v2.md` v2.4 (`a11f167`), `RUBRIC.md`, calificador y rutas sin tocar. `tools/check_evidence.py capture`
  (versión `204cf05`) abrió cada página una vez con Chromium sin interfaz; `tools/judge_pack.py` armó los 30 paquetes.
- 30 instancias nuevas de `claude-sonnet-5-5`, tres a la vez, en el orden del plan, a ciegas. Las 30 entregaron una
  salida que el calificador lee; no hubo relanzamientos. Salidas, evidencia, índice de comprobaciones, prompt y
  códigos: `judge-v2.4/` (r4) y `../r2/judge-v2/v2.4-completo/` (r2). El texto de las páginas no está en el repo.
- `python -X utf8 -I evals/tools/score_table.py evals/runs/r4/judge-v2.4/codes.json evals/runs/r4/judge-v2.4 r4 --v24`
- r2: `../r2/scores-judge-v2.4-completo.md`.

## r4: puntajes por ruta

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | Jueces | D7 verificado | D7 sin páginas de `chequeo` | r3 | r4 − r3 | r2 | r4 − r2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 3.00 | 1.50 | 3.00 | 4.00 | 2.50 | 4.00 | 3.83 | 3.78 | 82.3 | 2 | 3.83 | 2.42 | 78.9 | +3.3 | 73.8 | +8.5 |
| T02 | 2.00 | 3.00 | 3.00 | 4.00 | 4.00 | 4.00 | 2.69 | 3.53 | 80.8 | 1 | 1.99 | 2.69 | 76.4 | +4.5 | 67.1 | +13.7 |
| T03 | 2.50 | 2.00 | 2.50 | 4.00 | 2.50 | 4.00 | 2.36 | 2.49 | 70.0 | 2 | 2.12 | 2.36 | 70.6 | −0.6 | 55.4 | +14.7 |
| T04 | 3.00 | 3.00 | 3.00 | 3.00 | 3.00 | 3.00 | 2.40 | 2.40 | 70.5 | 1 | 2.40 | 2.10 | 75.1 | −4.6 | 72.2 | −1.7 |
| T05 | 3.00 | 2.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.25 | 3.57 | 78.1 | 1 | 2.50 | 3.14 | 83.0 | −4.9 | 71.7 | +6.4 |
| T06 | 2.00 | 4.00 | 3.00 | 2.00 | 4.00 | 4.00 | 3.75 | 3.67 | 80.3 | 1 | 3.50 | 3.50 | 65.5 | +14.8 | 68.2 | +12.1 |
| T07 | 3.00 | 3.00 | 2.00 | 4.00 | 3.00 | 4.00 | 3.42 | 2.39 | 78.0 | 1 | 3.42 | 2.92 | 70.3 | +7.7 | 69.9 | +8.1 |
| T08 | 3.00 | 3.00 | 2.00 | 4.00 | 3.00 | 4.00 | 3.61 | 2.91 | 80.7 | 1 | 3.23 | 2.80 | 76.6 | +4.1 | 77.9 | +2.8 |
| T09 | 3.00 | 3.00 | 2.00 | 4.00 | 3.00 | 3.00 | 3.79 | 3.86 | 82.4 | 1 | 3.57 | 3.46 | 81.4 | +1.1 | 80.0 | +2.4 |
| T10 | 3.00 | 3.00 | 3.00 | 4.00 | 3.50 | 4.00 | 3.81 | 2.62 | 84.1 | 2 | 3.62 | 3.53 | 69.9 | +14.2 | 68.3 | +15.9 |
| T11 | 3.00 | 2.00 | 3.00 | 4.00 | 3.00 | 4.00 | 2.70 | 1.20 | 70.9 | 1 | 2.64 | 2.18 | 77.6 | −6.8 | 67.4 | +3.5 |
| T12 | 2.00 | 3.00 | 4.00 | 3.00 | 3.00 | 2.00 | 4.00 | 2.75 | 74.1 | 1 | 4.00 | 3.81 | 81.8 | −7.7 | 71.9 | +2.2 |
| T13 | 3.00 | 3.00 | 3.00 | 4.00 | 4.00 | 4.00 | 3.44 | 3.62 | 87.7 | 1 | 3.44 | 2.78 | 80.7 | +7.0 | 65.2 | +22.6 |
| T14 | 2.00 | 2.00 | 3.00 | 3.00 | 3.00 | 4.00 | 3.62 | 3.50 | 75.5 | 1 | 3.25 | 3.25 | 63.5 | +12.0 | — | — |
| **Promedio (14)** | 2.68 | 2.68 | 2.82 | 3.57 | 3.18 | 3.71 | **3.33** | 3.02 | **78.2** | | 3.11 | 2.92 | 75.1 | +3.2 | | |
| **Promedio (13, sin T14)** | 2.73 | 2.73 | 2.81 | 3.62 | 3.19 | 3.69 | 3.31 | 2.98 | 78.5 | | 3.10 | 2.90 | 76.0 | | 69.9 | +8.5 |

Rango de r4: 70.0–87.7 (r3: 63.5–83.0; r2: 55.4–80.0). «D7 sin páginas de `chequeo`» es la cota por script del plan:
cada `abierta` de un paso cuya `chequeo.url` no es un recurso de la ruta se cuenta como `declarada`.

## Promedios por ronda y diferencias

| | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | Puntaje | D7 verificado |
|---|---|---|---|---|---|---|---|---|---|---|
| r2 (13 temas) | 2.54 | 2.31 | 3.23 | 3.69 | 2.92 | 3.15 | 1.69 | 2.98 | 69.9 | 0.91 |
| r3 (14) | 2.75 | 2.21 | 2.71 | 3.68 | 2.89 | 3.68 | 3.11 | 2.82 | 75.1 | 2.36 |
| r3 (13 compartidos) | 2.81 | 2.23 | 2.73 | 3.69 | 2.92 | 3.77 | 3.13 | 2.86 | 76.0 | 2.41 |
| r4 (14) | 2.68 | 2.68 | 2.82 | 3.57 | 3.18 | 3.71 | 3.33 | 3.02 | 78.2 | 3.11 |
| r4 (13 compartidos) | 2.73 | 2.73 | 2.81 | 3.62 | 3.19 | 3.69 | 3.31 | 2.98 | 78.5 | 3.10 |

Regla del plan: una diferencia se sostiene si supera el piso de ruido (2.5 × g / √n) **y** la consistencia entre
temas (2 × desviación de las diferencias / √n). g es la brecha media de los 9 pares (tabla de ruido, abajo).

**r4 − r2, 13 temas** (misma corrida)

| | Diferencia | En puntos | Piso de ruido | Consistencia | Suben / bajan / igual | Resultado |
|---|---|---|---|---|---|---|
| D1 | +0.19 | +0.7 | 0.23 | 0.38 | 5 / 2 / 6 | dentro del ruido |
| D2 | +0.42 | +1.1 | 0.15 | 0.39 | 5 / 1 / 7 | **se sostiene** |
| D3 | −0.42 | −1.1 | 0.39 | 0.42 | 1 / 6 / 6 | se sostiene **en contra**, por 0.002: tómese como límite |
| D4 | −0.08 | −0.3 | 0.08 | 0.48 | 3 / 3 / 7 | dentro del ruido |
| D5 | +0.27 | +0.7 | 0.31 | 0.27 | 5 / 1 / 7 | dentro del ruido |
| D6 | +0.54 | +1.3 | 0.23 | 0.62 | 6 / 1 / 6 | no es consistente entre temas |
| D7 | +1.63 | +6.1 | 0.19 | 0.56 | 13 / 0 / 0 | **se sostiene** |
| D8 | 0.00 | 0.0 | 0.16 | 0.58 | 7 / 6 / 0 | dentro del ruido |
| **Puntaje** | **+8.5** | | 3.0 | 3.8 | 12 / 1 / 0 | **se sostiene** |
| D7 verificado | +2.19 | | 0.22 | 0.68 | 13 / 0 / 0 | se sostiene |
| Puntaje, r4 sin páginas de `chequeo` | +7.0 | | 3.0 | 4.0 | 11 / 2 / 0 | se sostiene (D7 +1.21) |

Por tema: T13 +22.6 · T10 +15.9 · T03 +14.7 · T02 +13.7 · T06 +12.1 · T01 +8.5 · T07 +8.1 · T05 +6.4 · T11 +3.5 ·
T08 +2.8 · T09 +2.4 · T12 +2.2 · T04 −1.7.

**r4 − r3, 14 temas** (corridas distintas del mismo día)

| | Diferencia | En puntos | Piso de ruido | Consistencia | Suben / bajan / igual | Resultado |
|---|---|---|---|---|---|---|
| D1 | −0.07 | −0.3 | 0.22 | 0.35 | 3 / 4 / 7 | dentro del ruido |
| D2 | +0.46 | +1.2 | 0.15 | 0.37 | 6 / 1 / 7 | **se sostiene** |
| D3 | +0.11 | +0.3 | 0.37 | 0.33 | 4 / 2 / 8 | dentro del ruido |
| D4 | −0.11 | −0.4 | 0.07 | 0.45 | 3 / 4 / 7 | no es consistente entre temas |
| D5 | +0.29 | +0.7 | 0.30 | 0.42 | 6 / 3 / 5 | dentro del ruido |
| D6 | +0.04 | +0.1 | 0.22 | 0.54 | 3 / 3 / 8 | dentro del ruido |
| D7 | +0.23 | +0.9 | 0.19 | 0.41 | 10 / 4 / 0 | no es consistente entre temas |
| D8 | +0.20 | +0.7 | 0.16 | 0.51 | 8 / 6 / 0 | no es consistente entre temas |
| **Puntaje** | **+3.2** | | 2.9 | 4.0 | 9 / 5 / 0 | **no es consistente entre temas** |
| D7 verificado | +0.75 | | 0.21 | 0.58 | 10 / 4 / 0 | se sostiene |
| Puntaje, r4 sin páginas de `chequeo` | +1.6 | | 2.9 | 4.0 | 7 / 7 / 0 | dentro del ruido (D7 −0.18) |

Por tema: T06 +14.8 · T10 +14.2 · T14 +12.0 · T07 +7.7 · T13 +7.0 · T02 +4.5 · T08 +4.1 · T01 +3.3 · T09 +1.1 ·
T03 −0.6 · T04 −4.6 · T05 −4.9 · T11 −6.8 · T12 −7.7.

Las dimensiones que más se movieron: **D7** (r2 → r3 +1.45, r3 → r4 +0.23), **D2** (sin cambio de r2 a r3; +0.46 en
r4: menos prácticas que usan algo no enseñado), **D6** (+0.62 de r2 a r3, igual en r4) y **D3**, que bajó 0.5 de r2 a
r3 y no se recuperó (D3 cuenta repeticiones entre pasos).

## D7 y lo que el juez pudo ver

| Tema | D7 r2 | D7 r3 | D7 r4 | r4 − r2 | r4 − r3 | Verificado r2 | Verificado r3 | Verificado r4 |
|---|---|---|---|---|---|---|---|---|
| T01 | 1.50 | 3.24 | 3.83 | +2.33 | +0.59 | 0.56 | 2.84 | 3.83 |
| T02 | 1.74 | 3.54 | 2.69 | +0.96 | −0.85 | 1.09 | 3.12 | 1.99 |
| T03 | 2.14 | 2.98 | 2.36 | +0.22 | −0.62 | 1.85 | 2.49 | 2.12 |
| T04 | 2.17 | 3.79 | 2.40 | +0.23 | −1.39 | 1.58 | 3.57 | 2.40 |
| T05 | 2.25 | 2.77 | 3.25 | +1.00 | +0.48 | 1.10 | 1.42 | 2.50 |
| T06 | 1.60 | 3.04 | 3.75 | +2.15 | +0.71 | 0.50 | 2.00 | 3.50 |
| T07 | 0.93 | 2.73 | 3.42 | +2.49 | +0.69 | 0.55 | 1.45 | 3.42 |
| T08 | 0.91 | 2.71 | 3.61 | +2.70 | +0.90 | 0.00 | 1.65 | 3.23 |
| T09 | 2.94 | 3.58 | 3.79 | +0.84 | +0.20 | 1.88 | 3.17 | 3.57 |
| T10 | 1.68 | 2.81 | 3.81 | +2.14 | +1.00 | 0.57 | 1.62 | 3.62 |
| T11 | 2.09 | 3.30 | 2.70 | +0.61 | −0.60 | 1.81 | 3.00 | 2.64 |
| T12 | 0.88 | 3.23 | 4.00 | +3.12 | +0.77 | 0.12 | 2.62 | 4.00 |
| T13 | 1.09 | 3.03 | 3.44 | +2.35 | +0.41 | 0.15 | 2.35 | 3.44 |
| T14 | — | 2.74 | 3.62 | — | +0.88 | — | 1.71 | 3.25 |
| **Promedio** | **1.69** | **3.11** | **3.33** | +1.63 | +0.23 | 0.91 | 2.36 | 3.11 |

| Qué vio el juez en `comprueba` | r2 (13 salidas) | r3 (17) | r4 (17) |
|---|---|---|---|
| Pasos con dato | 191 | 319 | 225 |
| `sí` (no depende de nada externo) | 52 (27 %) | 136 (43 %) | 92 (41 %) |
| `débil` | 100 (52 %) | 36 (11 %) | 15 (7 %) |
| `abierta` | 16 | 78 | 101 |
| `declarada` | 17 | 56 | 17 |
| `sin abrir` | 2 | 13 | 0 |
| `no (abierta: …)` y `no` | 4 | 0 | 0 |
| **Comprobaciones externas vistas en el paquete** | **16 de 38 (42 %)** | **78 de 147 (53 %)** | **101 de 118 (86 %)** |
| Proyecto (primer juez): público / persona / sin destinatario / no hay | 0 / 3 / 7 / 3 | 5 / 9 / 0 / 0 | 12 / 2 / 0 / 0 |
| Pasos `relleno` | 36 | 18 | 9 |
| Pasos `atorado` | 5 | 9 | 5 |
| Rutas con D7 ≥ 3.90 | 0 | 0 | 1 (T12) |
| D7: mínimo – máximo (desviación) | 0.88 – 2.94 (0.60) | 2.71 – 3.79 (0.34) | 2.36 – 4.00 (0.54) |

- De r2 a r3 cambia la práctica: las comprobaciones `débil` bajan de 52 % a 11 % y todas las rutas tienen proyecto.
- De r3 a r4 cambia sobre todo lo que el juez alcanza a ver: `declarada` y `sin abrir` bajan de 69 a 17, `abierta`
  sube de 78 a 101 con 94 pasos menos, y 12 de 14 proyectos quedan `público` porque el destino está en el paquete.
- **El segundo número** (quitar el crédito de las páginas que entraron solo por `chequeo`) baja D7 de r4 de 3.33 a
  2.92. Las rutas que más dependen de eso: T01 (3.83 → 2.42; sus 18 comprobaciones son claves de OpenStax citadas),
  T08 (3.61 → 2.80), T13 (3.44 → 2.78), T11 (2.70 → 2.18) y T07 (3.42 → 2.92). Es una cota baja: trata como no vista
  una página que el alumno sí recibe con su dirección exacta.
- Ninguna celda `abierta` de r4 aparece sin un archivo del paquete citado (búsqueda automática de la palabra «archivo» o de un número de archivo en la celda, en las 17 salidas; no es una lectura celda por celda); varios
  escribieron que una afirmación de `vio` no estaba en la página (T02: el README no pide «MySQL 8.0+» y la Clase 12 no
  enseña INNER JOIN; T09: el ejemplo de Notion no trae «Before + After»; T10: la cita «Julio 26» está bajo Julio 25).

## r4 contra las cinco referencias (solo D7; valores de `../../benchmark/resultados-v2.4.md`)

| Referencia | D7 | D7 verificado | Rutas de r4 arriba en D7 | Arriba en D7 y en verificado | Arriba con el segundo número | r3 arriba en D7 | r2 arriba en D7 |
|---|---|---|---|---|---|---|---|
| Full Stack Open | 3.85 | 3.80 | 1 (T12) | 1 | 0 | 0 | 0 |
| The Odin Project | 3.12 | 2.65 | 10 | 9 | 6 | 6 | 0 |
| CS50x | 2.83 | 2.60 | 10 | 9 | 7 | 9 | 1 |
| Khan Estadística | 2.81 | 2.81 | 10 | 9 | 7 | 10 | 1 |
| Khan Educación financiera | 2.06 | 1.96 | 14 | 14 | 14 | 14 | 5 |

Orden de r4: T12 4.00 · T01 3.83 · T10 3.81 · T09 3.79 · T06 3.75 · T14 3.62 · T08 3.61 · T13 3.44 · T07 3.42 ·
T05 3.25 · T11 2.70 · T02 2.69 · T04 2.40 · T03 2.36. El promedio de r4 (3.33) queda arriba de Odin (3.12) y debajo de
Full Stack Open (3.85); cuatro rutas (T11, T02, T04, T03) quedan debajo de CS50x. La falla C4 de r3 (rutas arriba de
una referencia solo por crédito que el juez no vio; 4 rutas en r3) queda en una: T05 está arriba de Odin y de CS50x
en D7 (3.25) con un verificado de 2.50, por debajo de los dos. Las referencias recibieron
otra evidencia (la URL de cada comprobación buscada a mano): la comparación es de orden, no de décimas.

## Ruido

| Par | ΔD1 | ΔD2 | ΔD3 | ΔD4 | ΔD5 | ΔD6 | ΔD7 | ΔD8 | ΔPuntaje |
|---|---|---|---|---|---|---|---|---|---|
| r4 T01 (dos jueces) | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.0 |
| r4 T03 (dos jueces) | 1.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 1.55 | 0.29 | 8.5 |
| r4 T10 (dos jueces) | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.38 | 0.25 | 3.0 |
| r3 T01 (dos jueces, corrida anterior) | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.13 | 0.56 | 5.3 |
| r3 T03 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 | 3.0 |
| r3 T14 | 0.00 | 0.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.21 | 0.15 | 4.9 |
| r2 T05 (corrida anterior contra esta) | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.27 | 8.5 |
| r2 T09 (corrida anterior contra esta) | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.31 | 1.2 |
| r2 T11 (corrida anterior contra esta) | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.24 | 0.12 | 5.1 |
| **g, media de los 9** | 0.33 | 0.22 | 0.56 | 0.11 | 0.44 | 0.33 | **0.28** | 0.23 | **4.4** |

- Brecha media de los tres pares de r4: 3.8 puntos y 0.64 en D7 (r3: 4.4 y 0.11). El D7 de los pares de r4 está
  dominado por T03: un juez marcó `sigue` seis prácticas (pasos 9, 10, 11, 14, 15 y 16, dos tramos de
  tres seguidos) y el script restó 1 por tres pasos seguidos sin producir (D7 1.58); el otro las marcó `sí` (3.13).
  Es la frontera `sí`/`sigue` cuando la práctica reproduce un laboratorio de documentación.
- En r4 T01 los dos jueces dan la misma tabla para D7 y D8 (18 `abierta`, proyecto público) y difieren en D2 (1 y 2:
  cuentan distinto las secciones que usan L'Hôpital sin enseñarlo) y D5.
- r2 entre corridas: 4.9 puntos de brecha media; D7 igual en T05 y T09 (2.25 y 2.94, tercera vez que salen esos
  valores) y 0.24 en T11. El D7 de r2 es estable; lo que se mueve son D2, D3 y D6.
- Una diferencia en una ruta sola de menos de unos 9 puntos está dentro de lo que dos jueces discrepan.

## Lo que los jueces dicen de los puntos débiles conocidos

**Poco estudio (T03 21 %, T06 14 %, T08 21 %, T09 23 %, T12 12 %).** Ningún juez lo señala como falla: la rúbrica no
mide la proporción de estudio. Donde se vería es en D2 (la práctica usa algo no enseñado) y en D8 (`con ayuda`,
`atorado`), y esas cinco rutas no salen peor que las otras nueve: D2 3.00 contra 2.50, D8 3.13 contra 2.96, puntaje
77.5 contra 78.7. Por ruta:
- T06 (14 %): D2 4, cero violaciones, D8 3.67: el juez anota que cada fórmula se enseña antes de usarse. Su punto bajo es D1 2 (faltan
  acciones, ETF, fondos, seguros e impuestos) y D4 2 (los tres recursos del libro quedan sin señal de autoridad).
- T12 (12 %): D2 3 (una violación: el paso 4 pide el porcentaje de energía de azúcares y grasas sin un ejemplo). Baja
  por D1 2 (sin horno ni asado) y D6 2 (solo 33 % de los pasos usan dos o más anteriores).
- T03 (21 %): aquí sí aparece: los dos jueces cuentan 2 y 3 violaciones de D2 por cosas que ningún recurso enseña
  (Python y pytest en el paso 7, `workflow_run` y llaves SSH en el 13, credenciales del push en el 3); un juez deja el
  paso 7 `atorado`.
- T08 (21 %): una violación (70 pulsos con un clic de 60); nivel alto para cinco semanas en el paso 10.
- T09 (23 %): una violación; el juez estima 71.5 h contra 60 pedidas por las 15 personas que hay que conseguir.
Conclusión que los datos permiten: con este juez, bajar del piso de 25 % no costó puntos salvo en T03. No dice que el
alumno aprenda lo mismo con menos estudio: nadie recorrió las rutas.

**Comprobaciones `autocontenida`.** Los jueces las clasifican `sí` (crédito completo, igual que una `abierta`): 92 de
los 225 pasos de r4. En T02 (13 `autocontenida`) el juez marcó 7 `sí` y pasó a `declarada` las 5 que citan cifras
del CSV de la CDMX, porque el archivo no se pudo leer (el navegador no terminó en 120 s), y 3 de RelaX, cuya página
solo muestra la portada: D7 verificado 1.99, el más bajo de r4. En T06 (4 de 6) quedaron 5 `sí` y D7 3.75. Algunos
jueces recalcularon o cotejaron con el paquete valores escritos en la práctica y coincidieron (T12 paso 7, T02 paso
1, T13 pasos 1–5, 7, 8 y 16). Dos prácticas traen una clave que se contradice (T13 paso 7: la barra más alta; T12: el platillo fuerte de los
pasos 6 y 7) y no cambiaron el puntaje. El límite: `sí` no exige que el juez compruebe la cifra; una respuesta
esperada escrita por el generador y mal calculada recibiría el mismo crédito.

**Cobertura de T02.** D1 = 2 (r3: 3). El juez cuenta 4.5 faltantes contra el temario: sin paso, 2.3.3 Unión, 3.4.1
Inferencia de dependencias funcionales y 5.4.2 Estados de una transacción; de pasada, otros tres (entre ellos 2.3.2 y
5.4.1). Coincide con lo que el generador declaró. Aun así T02 sube 4.5 puntos contra r3 por D2, D4, D5 y D8.

**Horas.** Los jueces siguen estimando más que lo declarado, pero menos y con menos dispersión:

| | r2 | r3 | r4 |
|---|---|---|---|
| Horas del juez / horas declaradas, media | 1.13 | 1.24 | 1.13 |
| Mínimo – máximo | 0.93 – 1.30 | 0.97 – 1.45 | 1.05 – 1.24 |
| Rutas dentro de ±10 % | 5 de 13 | 2 de 14 | 5 de 14 |

La tabla de la regla 50 acercó las horas de r4 a las del juez respecto de r3 (de +24 % a +13 %), pero las 14 rutas
quedan por debajo de la estimación del juez y solo 5 dentro de 10 %. Las más cortas: T01 (59.4 h del juez contra
47.71; «las lecturas de 22 a 58 min por sección, que para un principiante quedan cortas»), T03 (93.8 contra 76.12) y T09
(71.5 contra 58.99). Como r4 declara entre 92 y 99 % de lo pedido, el juez estima que 10 de las 12 rutas de
duración fija se pasan de las horas pedidas, 5 de ellas por más de 10 % (T01, T04, T07, T09, T12). D5 sube de 2.89 a 3.18, dentro del ruido.

## Rutas que bajaron y la razón escrita por el juez
Contra r3 (un juez por ruta en ambas, salvo T03: diferencias de este tamaño caben en el ruido de una ruta):
- **T12 (−7.7):** D1 3 → 2 (sin horno ni asado), D6 4 → 2 (i = 33 %), D4 4 → 3 (15 % de recursos sin autoridad). D7
  sube a 4.00.
- **T11 (−6.8):** D8 3.40 → 1.20. Tres pasos `atorado` porque la práctica usa algo que se enseña después o nunca:
  «paso 7 usa LogisticRegression (se enseña en el 11), paso 12 usa HistGradientBoosting (se enseña en el 15), paso 20
  usa `F.cross_entropy` y `load_digits` (nunca se enseñan)». D7 pierde 0.71 porque 6 de los 7 pasos finales son
  `guiado`.
- **T05 (−4.9):** D4 4 → 3 (el juez dudó cómo contar 7 recursos de un mismo autor y documentación del fabricante) y D5
  4 → 3; 4 de las 6 comprobaciones externas dependen de Write & Improve y el paquete solo trae su índice.
- **T04 (−4.6):** D7 3.79 → 2.40: el paso 5 queda `guiado` («la práctica numera seis partes que dicen qué hacer en cada
  una») y resta 1.00 por el último tercio; el paso 2 queda `sigue`.
- **T03 (−0.6):** sin cambio real; los dos jueces discrepan en 8.5 puntos.
- En D7 bajan además T02 (−0.85: 8 `declarada` por el CSV no leído y RelaX; −0.60 por último tercio guiado) y T11.
Contra r2: solo **T04 (−1.7)**, por el mismo ajuste de D7 y D8 3.40 → 2.40 (cuatro de los cinco pasos `con ayuda`).

## Páginas del paquete

| | r4 (14 rutas) | r2 (13) |
|---|---|---|
| Filas del índice (paso × página) | 506 | 241 |
| Páginas distintas | 429 | 240 |
| No leídas | 3 | 1 |
| Marcadas `leída` que eran un aviso de bloqueo | 4 | 0 |

- **No leídas (r4):** `github.com/signup` (10 caracteres; T01, T05, T13: los jueces vieron el destino en las guías de
  GitHub); el CSV de mercados de `datos.cdmx.gob.mx` (el navegador no terminó en 120 s, dos intentos; deja 5 pasos de
  T02 en `declarada`); `datos.gob.mx` («access denied», T03). **r2:** la ficha del SAT de T06 (0 caracteres, dos
  intentos).
- **Bloqueos marcados `leída`:** cuatro páginas de `espanol.libretexts.org` (T06 × 3, T12 × 1) devolvieron un 403 de
  CloudFront de 553 caracteres que la herramienta no reconoce (su lista busca «access denied» y «blocked»). Los jueces
  lo notaron y no dieron crédito; ninguna comprobación dependía de ellas. La herramienta no se cambió.
- **Leídas que no muestran lo que la práctica cita** (lo que escribieron los jueces): todas las de YouTube (título,
  descripción y capítulos); Write & Improve y Kaggle Learn (solo índice o menú); RelaX (portada); Domestika y los
  cursos de Figma (ficha y una lección); módulos de Microsoft Learn (lista de unidades); `coveryourtracks.eff.org`
  (portada). En r2: índices de cursos de Inria y Google sin la página del ejercicio; OpenStax sin Soluciones.
- Avisos falsos de la herramienta: «captcha» en OpenStax (texto del aviso de cookies) y «404» por cifras del texto.
- Aperturas en vivo: 9 en r4 (seis jueces; una usó las 4, las cuatro a libretexts) y 1 en r2 (falló). Ninguna cambió
  `comprueba`.

## Costo
36.12 USD por las 30 instancias (`tools/gen_stats.py` sobre las transcripciones): 21.07 las 17 de r4 y 15.05 las 13
de r2; 1.20 por juez (r3: 1.17). Entre 225 y 991 segundos activos por juez. No incluye al orquestador.

## Desvíos del plan
1. **Captura en tres procesos a la vez** (el plan no lo decía). 22 páginas se leyeron dos veces; todos los jueces de
   una ruta recibieron la misma copia final.
2. **Un reintento.** 16 páginas volvieron con 0 caracteres o sin terminar durante la captura en paralelo (entre ellas
   Wikipedia, OpenStax y MDN). Se releyeron una vez, una por una, con la misma herramienta y por regla mecánica (toda
   página `sin texto (0 caracteres)` o sin terminar, de las dos rondas): 14 se leyeron. La corrida de r3 no reintentó.
3. **Los jueces usaron la terminal** pese a «no ejecutes scripts»: 25 de 30, 369 órdenes; 353 son lectura o búsqueda
   en su paquete; tres jueces ejecutaron Python (dos para leer tramos de archivos, uno —J959, r4 T07— para corregir su
   propia salida) y uno usó `sed` sobre su salida. Ninguno tocó otro archivo.
4. El segundo número del plan cuenta por paso: en T01 cambia las 18 celdas de cada juez.
5. Sin relanzamientos; presupuesto usado: 30 de 30.

## Qué no se pudo calificar y qué no dice esto
- Se calificaron las 27 rutas; ninguna quedó `sin dato`.
- No dice que el alumno aprenda más con r4: nadie recorrió una ruta.
- No dice cuánto de r4 − r3 es mejora de la ruta y cuánto es evidencia mejor colocada: con el segundo número la
  diferencia de D7 cambia de signo.
- No valida las cifras de las prácticas `autocontenida` ni lo que dicen los videos (ninguna página de YouTube trae
  transcripción).
- r3 y las referencias vienen de otra corrida; r2 y r4 de esta.
- El juez v2.4 no está validado formalmente y casi todas las rutas tienen un solo juez.

## Plan (fijado antes de calificar; texto del commit `fb50b6f`, sin cambios)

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
