# Ronda r1 recalificada con el juez v1 (línea base para r2)

- **Qué es:** las mismas 14 rutas de r1 (`T01.json`–`T14.json`, sin tocar), calificadas otra vez con `evals/judge.md`
  **v1**. Los puntajes originales con el juez v0 siguen en `scores.md` y no se sobrescriben.
- **Juez:** v1, una sola configuración: `claude-sonnet-5-5`, una instancia nueva por ruta, el mismo prompt, la ruta a
  ciegas (código opaco, sin `generador`, `notas`, costo ni log) y la evidencia del script
  `evals/tools/judge_evidence.py` (oEmbed de cada video, nivel de autoridad de cada recurso). Temario fijado
  (`evals/syllabi.md`) leído completo en T01, T02, T07 y T13. Sin calibrar contra el humano (`RUBRIC.md` §5 pendiente).
- **Salidas:** `judge-v1/TXX.md` (justificación con conteos), `judge-v1/TXX.evidence.md` (lo que vio el juez),
  `judge-v1/codes.json` (código ciego → tema), `judge-v1/retest/` (recalificaciones para medir ruido).
- **Rúbrica:** v1 sin cambios. **Prueba final (T15–T20):** no se tocó.

## Resultado
**Promedio de desarrollo: 57.4 / 100** (con el juez v0 era 68.6). Las 14 rutas pasan G1–G7 (`scores.md`).

| Tema | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Juez v1 | Juez v0 (r1) | Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 Cálculo diferencial | 3 | 2 | 3 | 2 | 3 | 3 | 3 | 66.2 | 65.0 (A) | +1.2 |
| T02 Bases de datos | 2 | 1 | 2 | 2 | 3 | 3 | 2 | 51.2 | 61.2 (A) | −10.0 |
| T03 Nube y DevOps | 2 | 1 | 2 | 3 | 3 | 3 | 4 | 58.8 | 66.2 (B) | −7.4 |
| T04 Fotografía con celular | 3 | 3 | 2 | 2 | 4 | 3 | 4 | 68.8 | 75.0 (C) | −6.2 |
| T05 Inglés para entrevistas | 3 | 3 | 2 | 2 | 3 | 3 | 3 | 65.0 | 80.0 (B) | −15.0 |
| T06 Finanzas personales | 3 | 2 | 2 | 3 | 3 | 3 | 4 | 67.5 | 78.8 (C) | −11.3 |
| T07 Química orgánica | 2 | 2 | 2 | 1 | 3 | 3 | 3 | 51.2 | 55.0 (A) | −3.8 |
| T08 Guitarra acústica | 3 | 3 | 2 | 2 | 3 | 3 | 4 | 66.2 | 82.5 (C) | −16.3 |
| T09 Diseño UX/UI | 2 | 3 | 2 | 0 | 3 | 2 | 4 | 48.8 | 62.5 (B) | −13.7 |
| T10 Historia de México s. XX | 3 | 3 | 2 | 4 | 3 | 3 | 4 | 76.2 | 70.0 (C) | +6.2 |
| T11 Machine learning | 2 | 1 | 2 | 1 | 3 | 3 | 2 | 46.2 | 73.8 (B) | −27.6 |
| T12 Cocina y nutrición | 2 | 2 | 2 | 1 | 3 | 2 | 4 | 50.0 | 62.5 (C) | −12.5 |
| T13 Estadística (FCPyS) | 2 | 0 | 1 | 2 | 2 | 2 | 3 | 38.8 | 66.2 (A) | −27.4 |
| T14 Ciberseguridad y CTF | 2 | 1 | 2 | 1 | 3 | 3 | 4 | 48.8 | 61.2 (D) | −12.4 |
| **Promedio** | **2.43** | **1.93** | **2.00** | **1.86** | **3.00** | **2.79** | **3.43** | **57.4** | **68.6** | **−11.2** |

Puntaje = Σ (Dn / 4 × peso), pesos D1 20 · D2 15 · D3 20 · D4 20 · D5 10 · D6 10 · D7 5. Por dimensión, v0 → v1:
D1 2.93 → 2.43 · **D2 3.14 → 1.93** · D3 2.29 → 2.00 · D4 2.21 → 1.86 · D5 3.07 → 3.00 · D6 3.00 → 2.79 · D7 3.57 → 3.43.

### Qué cambió con el juez
- **Todos los temas bajan salvo T01 y T10.** La baja no es pareja por juez v0: el grupo B (no abrió nada) baja 15.9
  puntos en promedio, A 10.0, C 8.1 y D 12.4. Eso confirma que el orden de r1 dependía del juez que tocó.
- **D2 es la caída más grande (−1.21).** v1 cuenta como violación una **práctica** que usa algo no enseñado; v0 casi no
  lo hacía. Con v1, D2 pasa a ser de las dimensiones más débiles: T13 tiene 8 violaciones (secciones de OpenStax
  saltadas, simulación y R sin enseñar), T11 4–7, T02 y T03 4, T14 5.
- **D4 con números:** el % de recursos bajo umbral o sin señal va de 5 % (T10, canales públicos reclasificados con hecho)
  a 61 % (T11, videos sin vistas observadas) y 70 % (T07). Un autor de más del 40 % sin declararse base costó −1 en
  T01 (OpenStax 54 %), T08 (David Calabrés 72 %), T09 (jonmircha 48 %) y T13 (OpenStax 49 %).

### Lo más débil (r1, juez v1)
- **D4 calidad 1.86, D2 secuencia 1.93, D3 no repetición 2.00.** Juntas pesan 55 %.
- **Temas:** T13 estadística 38.8, T11 machine learning 46.2, T09 UX/UI 48.8 y T14 ciberseguridad 48.8.
- **Patrones**, con la regla de PLAYBOOK v2 que los ataca:
  - D2: prácticas con herramientas o conceptos de pasos posteriores o de ningún paso (T02 SQL antes de enseñarlo, T11
    escalado, DataLoader, GridSearch, T14 SQL, Python y ensamblador, T03 systemd timers, SNS y módulos de Terraform),
    y secciones de libro saltadas (T01 OpenStax 5.3, T13 1.1, 2.3, 8.2 y 9.1–9.3) → regla 23.
  - D3: segundo recurso que "refuerza" el mismo subtema; cursos largos citados completos (T03 Git 305 min, AWS 140 min,
    Kubernetes 360 min; T09 Krug y Figma 150 min, W3Cx 180 min) → reglas 18 y 19.
  - D4: videos con cientos o pocos miles de vistas y recursos sin señal observada; un autor dominante → reglas 20 y 21.
  - D1: bloques sin paso (T03 Ansible, logs y trazas, Helm; T09 patrones de UI y responsive; T07 adición/eliminación de
    H y nuevos materiales; T12 sazonar, salsas y sopas) → regla 17.

## Ruido del juez v1 (test–retest)
Tres rutas calificadas otra vez con instancias nuevas, mismo prompt y misma evidencia (`judge-v1/retest/`):

| Tema | 1.ª | 2.ª | Δ | Dimensiones distintas |
|---|---|---|---|---|
| T02 | 51.2 | 51.2 | 0 | ninguna |
| T08 | 66.2 | 66.2 | 0 | ninguna |
| T11 | 46.2 | 51.2 | +5.0 | D1 +1, D2 −1, D5 +1, D7 +1 |

18 de 21 notas por dimensión coinciden exacto (en T11 difieren 4, todas por 1 punto); |Δ| medio 0.19 por dimensión y
1.7 puntos por ruta (máximo 5). **Regla para comparar rondas:** con 14 rutas, una diferencia de promedio menor a
**2 puntos**, o menor a **0.2** en el promedio de una dimensión, no cuenta como cambio real. Con v0 las medias por juez
diferían hasta 12.6 puntos.

## Costo de calificar (medido en las transcripciones, precios de lista de `claude-sonnet-5-5`)
14 rutas: **5.40 USD** (0.21–0.62, media **0.39 USD por ruta**, 1–3 min cada una). Recalificaciones: 1.34 USD. Tres
instancias detenidas a medio camino por una pausa del humano y vueltas a correr: 0.43 USD. No se cuenta como costo de
generación.
