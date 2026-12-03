# TASKS · stateless backlog

State lives on the `claims` branch (`uak status`); this file holds only tasks. Format: `.uak/templates/TASKS.template.md`.

## EVAL-001 · Phase 1 round 1: agent baseline on development topics

- **Type:** spike
- **Priority:** P0
- **Estimate:** 6 h
- **Rubric / Spec:** `evals/RUBRIC.md` §2–§4, §6 (phase 1, round 1)
- **Depends on:** None
- **Paths:** evals/, .uak/TASKS.md
- **Freeze-Allowed:** no
- **Acceptance:**
  - `evals/check.py` checks gates G1–G7 of `evals/RUBRIC.md` §3 with the request parameters read from `evals/topics.md`, never from the route
  - `python -m pytest -q evals/tests` is green, with no network access in the tests (Fake fetcher)
  - `evals/runs/r1/T01.json` … `T14.json` exist and every one passes all gates
  - `evals/runs/r1/scores.md` has D1–D7 per topic, the weighted score, gate results and generation cost per route
  - `evals/PLAYBOOK.md` has v1 rules tagged "r1"; `RUBRIC.md` and T15–T20 are untouched
- **Tests:** test_g1_rejects_missing_fields, test_g2_dead_link_fails, test_g2_youtube_uses_oembed, test_g3_url_not_in_search_log_fails, test_g4_language_not_requested_fails, test_g5_over_budget_fails, test_g6_duplicate_video_id_fails, test_g7_hours_out_of_range_fails, test_parses_request_from_topics_table
- **Verify:** `python evals/check.py evals/runs/r1`
- **Next step:** write `evals/tests/test_check.py` with the Tests names and a stub `evals/check.py`, see them fail

## EVAL-003 · Rubric v2: validate the learner-walk judge on public roadmaps, rescore round 2

- **Type:** spike
- **Priority:** P0
- **Estimate:** 8 h
- **Rubric / Spec:** `evals/RUBRIC.md` v2 §4–§5, `evals/judge-v2.md`, `evals/benchmark/expectativas.md`
- **Depends on:** EVAL-002
- **Paths:** evals/, docs/research/pedagogia/, .uak/TASKS.md
- **Freeze-Allowed:** no
- **Acceptance:**
  - `evals/tools/score_table.py` reads the 8-dimension line with v2 weights and the benchmark formula of `judge-v2.md` §Benchmark; v1 output is unchanged
  - `evals/check.py` accepts the optional `meta`, `proyecto` and `credenciales`; credential URLs go through G2 and G3 and their cost counts in G5
  - `python -m pytest -q evals/tests` is green, with no network access in the tests
  - `evals/benchmark/` has one JSON per roadmap (10 reference, 3 controls) with a `perfil`, built from the official pages; nothing invented, unloaded fields are null
  - `evals/benchmark/resultados.md` has the judge v2 scores, each expectation of `expectativas.md` as pass/fail, the judge's mistakes and which reference routes serve as generator examples
  - `evals/runs/r2/scores-judge-v2.md` has D1–D8 per topic for the r2 routes rescored with judge v2 (or names exactly which routes are left)
  - `RUBRIC.md`, `expectativas.md` and T15–T20 are untouched; round 3 is not started
- **Tests:** test_v1_line_keeps_v1_weights, test_v2_line_uses_v2_weights, test_benchmark_formula, test_score_line_found_after_phase_a, test_v1_table_output_unchanged, test_g1_accepts_optional_meta_proyecto_credenciales, test_g1_rejects_malformed_credencial, test_g2_dead_credential_url_fails, test_g3_credential_url_not_in_search_log_fails, test_g5_credential_cost_counts_in_budget
- **Verify:** `python -m pytest -q evals/tests`
- **Next step:** write the Tests names in `evals/tests/`, see them fail, then extend `score_table.py` and `check.py`
