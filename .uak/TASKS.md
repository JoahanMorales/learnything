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
