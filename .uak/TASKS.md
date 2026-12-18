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
- **Depends on:** EVAL-001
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

## PIPE-001 · Smallest end-to-end baseline: one route for T04 through the gates

- **Type:** feature
- **Priority:** P0
- **Estimate:** 8 h
- **Rubric / Spec:** `docs/specs/001-cheap-pipeline/spec.md`, `plan.md` §3 (S1–S4, S6, S8, S10 in their thinnest form), §6
- **Depends on:** EVAL-003
- **Paths:** pipeline/, evals/runs/p0/, .env.example, .uak/TASKS.md
- **Freeze-Allowed:** no
- **Acceptance:**
  - `python -m pipeline run T04 --out DIR --budget-usd N` reads the T04 row of `evals/topics.md` and writes `T04.json` with every G1 field, `horas` per step and `chequeo.tipo` = `autocontenida` on every step (no page fetch yet)
  - every resource URL comes from a search result by candidate ID; a URL written by the model fails validation
  - `senales` and `minutos` come from the video API fields; `horas` from the rule-50 table; totals within 90–100 % of 6 h
  - `ledger.json` has tokens, searches, seconds and USD per stage; the route stops when the per-route cap is reached
  - keys are read from the environment only and appear in no file the run writes
  - with the owner's key and budget: `evals/runs/p0/T04.json` passes `python evals/check.py evals/runs/p0`, and `evals/runs/p0/README.md` (Spanish) reports gates, cost per stage and seconds
- **Tests:** test_run_writes_route_with_all_g1_fields, test_model_written_url_is_rejected, test_resource_urls_come_from_search_results, test_signals_come_from_api_not_model, test_hours_follow_rule_50_table, test_total_hours_fit_90_to_100_percent, test_route_stops_at_budget_cap, test_key_never_in_trace_or_error, test_ledger_has_cost_per_stage
- **Verify:** `python -m pytest -q pipeline/tests`
- **Next step:** write `pipeline/tests/test_e2e_fake.py` with the Tests names against a `FakeModel` and a `FakeSearch`, see them fail on their assertions

## PIPE-002 · Safe fetcher and page cards

- **Type:** feature
- **Priority:** P0
- **Estimate:** 8 h
- **Rubric / Spec:** `plan.md` §3 S5, §6 (SSRF, denial of service, prompt injection); `tools-evaluation.md` §6
- **Depends on:** PIPE-001
- **Paths:** pipeline/fetch.py, pipeline/extract.py, pipeline/pdf.py, pipeline/tests/
- **Freeze-Allowed:** no
- **Acceptance:**
  - the fetcher refuses non-http schemes, other ports, and any address that resolves to a private, loopback, link-local or reserved range, also after a redirect
  - pages over 5 MB, over 20 s or behind a sign-in are dropped with a logged reason; at most 2 concurrent requests per host; `robots.txt` is respected
  - a page with under 200 characters of text is retried once with headless Chromium under the same address filter
  - a non-HTML, non-PDF response is recorded and never rendered; a browser read that passes 30 s is killed and logged; an empty browser read is retried once
  - a sub-request of a rendered page to a private address is refused
  - a PDF becomes text through the `PdfText` seam (cap 40 MB) or is dropped with a reason; `pypdf` is the one dependency, pinned to an exact version and recorded with its `uak decision` (license, maintenance, `pip-audit`) in this task
  - a `PageCard` (ideas, level, sections, word count) is produced per page from truncated text; text that tries to give instructions changes no URL and no field outside the card
  - an index page yields its lesson links as candidates logged as `web_fetch` (playbook v1 rule 4)
- **Tests:** test_fetch_refuses_private_address, test_fetch_refuses_redirect_to_private, test_fetch_refuses_non_http_scheme, test_oversized_page_is_dropped, test_sign_in_page_is_flagged, test_per_host_concurrency_is_capped, test_robots_disallow_is_respected, test_injected_page_cannot_add_url, test_index_page_links_become_candidates, test_non_html_download_is_not_rendered, test_browser_read_is_killed_at_timeout, test_browser_subrequest_to_private_address_is_refused, test_pdf_text_through_seam, test_empty_browser_read_retried_once
- **Verify:** `python -m pytest -q pipeline/tests/test_fetch.py pipeline/tests/test_extract.py`
- **Next step:** write `pipeline/tests/test_fetch.py` with a fake resolver and a fake transport, see the tests fail

## PIPE-003 · Check pages with quotes verified in code (rules 43–46)

- **Type:** feature
- **Priority:** P0
- **Estimate:** 6 h
- **Rubric / Spec:** `plan.md` §3 S7; `evals/PLAYBOOK.md` rules 43–46, 54, 56
- **Depends on:** PIPE-002
- **Paths:** pipeline/checks.py, pipeline/tests/
- **Freeze-Allowed:** no
- **Acceptance:**
  - a step gets a `chequeo` of one of the seven types; for the types with a page, the URL is a fetched candidate and is written in the practice text
  - the model's quote is matched against the stored page text after Unicode NFKC and whitespace collapsing on both sides; when it matches, `chequeo.vio` is written by code as the exact span of the stored text (at most 300 characters), so `vio` is always a literal substring; when it does not match, the check becomes `autocontenida` and the step is listed in `notas`
  - a page that `robots.txt` disallows or that answered 401, 403, 429 or 451 is never a check page
  - a page flagged as sign-in is never a check page; placeholder addresses carry no `http`
  - the authority fact in `por_que` is a substring of a fetched page
  - `python -X utf8 -I evals/tools/r4_fields.py` passes on the fake-run route
- **Tests:** test_vio_must_be_substring_of_fetched_page, test_vio_longer_than_300_fails, test_missing_quote_falls_back_to_autocontenida_and_notes, test_sign_in_page_never_a_check, test_placeholder_address_has_no_http, test_authority_fact_is_quoted_from_page, test_route_passes_r4_fields, test_vio_is_copied_from_page_span_not_from_model, test_quote_split_by_line_break_still_matches, test_robots_disallowed_page_never_a_check
- **Verify:** `python -m pytest -q pipeline/tests/test_checks.py`
- **Next step:** write `pipeline/tests/test_checks.py` with stored page texts as fixtures, see the tests fail

## PIPE-004 · Selection rules in code (authority, dates, formats, one resource per idea)

- **Type:** feature
- **Priority:** P1
- **Estimate:** 5 h
- **Rubric / Spec:** `plan.md` §2 (rules 18–22, 29–32, 39), §3 S6
- **Depends on:** PIPE-002
- **Paths:** pipeline/select.py, pipeline/config/, pipeline/tests/
- **Freeze-Allowed:** no
- **Acceptance:**
  - a candidate under the rule-20 threshold with no institutional domain is filtered before the model sees it, unless no alternative exists after 2 more queries; then `por_que` starts with "Sin alternativa con autoridad:"
  - at most 15 % of resources under the threshold; no author over 40 % unless declared as the base course
  - technical resources older than 6 years are dropped or carry a written reason; every requested format appears; at most 2 resources per step (3 if the third is `ejercicios`)
  - anything over 60 minutes, books and courses carry `tramo`, and `minutos` is the measured length of that part
- **Tests:** test_low_authority_candidate_is_filtered, test_no_alternative_prefix_after_two_more_queries, test_under_threshold_share_capped_at_15_percent, test_author_share_capped_at_40_percent, test_old_technical_resource_needs_reason, test_every_requested_format_appears, test_long_resource_requires_tramo
- **Verify:** `python -m pytest -q pipeline/tests/test_select.py`
- **Next step:** write `pipeline/tests/test_select.py` with candidate fixtures, see the tests fail

## PIPE-005 · Closing passes and the repair loop with a hard cap

- **Type:** feature
- **Priority:** P1
- **Estimate:** 6 h
- **Rubric / Spec:** `plan.md` §3 S9–S11; rules 47–49, 55
- **Depends on:** PIPE-003, PIPE-004
- **Paths:** pipeline/passes.py, pipeline/repair.py, pipeline/gates.py, pipeline/tests/
- **Freeze-Allowed:** no
- **Acceptance:**
  - the route carries `chequeo_repeticion` and `chequeo_prerrequisitos` with one entry per resource and per step, pointing to sections of fetched pages
  - a failing gate, field check or pass finding reruns selection, check and practice for the failing steps only
  - after 2 repair rounds the route is reported as failed with the exact gate output; no third round runs
  - `gates.py` runs `check.py`, `r4_fields.py` and both audits and returns one report
- **Tests:** test_repetition_pass_has_entry_per_resource, test_prerequisite_pass_points_to_fetched_section, test_repair_touches_only_failing_steps, test_repair_stops_after_two_rounds, test_gate_report_includes_all_validators
- **Verify:** `python -m pytest -q pipeline/tests/test_passes.py pipeline/tests/test_repair.py`
- **Next step:** write `pipeline/tests/test_repair.py` with a fake gate that fails twice, see it fail

## PIPE-006 · Syllabus intake and 100 % coverage map

- **Type:** feature
- **Priority:** P1
- **Estimate:** 5 h
- **Rubric / Spec:** `plan.md` §3 S1–S2, §6 (personal data); rules 17, 26, v1.5
- **Depends on:** PIPE-001
- **Paths:** pipeline/intake.py, pipeline/outline.py, pipeline/tests/
- **Freeze-Allowed:** no
- **Acceptance:**
  - a syllabus given as text or PDF becomes syllabus lines; `mapa_temario` maps every line, word for word, to a step, and the run fails the outline if one is missing
  - for eval topics the pinned document of `evals/syllabi.md` is used and no image is sent
  - a photo upload has its EXIF removed, is deleted after intake, and its text never appears in search queries or traces
- **Tests:** test_every_syllabus_line_is_mapped, test_unmapped_line_fails_outline, test_eval_topic_uses_pinned_syllabus, test_photo_exif_is_stripped, test_photo_deleted_after_intake, test_queries_do_not_contain_upload_text
- **Verify:** `python -m pytest -q pipeline/tests/test_intake.py`
- **Next step:** write `pipeline/tests/test_intake.py` with the T01 pinned syllabus as fixture, see the tests fail

## PIPE-007 · Project, destination, credential, and the audit-compatible trace

- **Type:** feature
- **Priority:** P1
- **Estimate:** 6 h
- **Rubric / Spec:** `plan.md` §3 (trace decision), §2 (rules 33–34, 40, 52–53)
- **Depends on:** PIPE-003
- **Paths:** pipeline/project.py, pipeline/trace.py, pipeline/tests/
- **Freeze-Allowed:** no
- **Acceptance:**
  - `proyecto` starts within the first quarter of the steps; `destino` has `publico` true with a fetched publish page and example and a quoted `vio`, or `publico` false with `por_que_no`
  - `credenciales` holds only credentials whose official page was fetched in this run, with the cost read there; otherwise `[]` and a line in `notas`
  - `trace.jsonl` lets `evals/tools/audit_provenance.py` and `audit_checks.py` pass unchanged on a fake-run route, and fail when a resource URL is absent from the trace
- **Tests:** test_project_starts_in_first_quarter, test_destination_needs_fetched_pages_or_reason, test_credential_requires_fetched_official_page, test_trace_lets_audit_provenance_pass, test_audit_fails_when_url_not_in_trace, test_trace_has_no_headers_or_keys
- **Verify:** `python -m pytest -q pipeline/tests/test_project.py pipeline/tests/test_trace.py`
- **Next step:** write `pipeline/tests/test_trace.py` that runs `audit_provenance.py` on a fake trace, see it fail

## PIPE-008 · Baseline run: 4 routes generated and judged

- **Type:** spike
- **Priority:** P0
- **Estimate:** 6 h
- **Rubric / Spec:** `plan.md` §7 step 1; `evals/judge-v2.md` v2.4 (frozen)
- **Depends on:** PIPE-005, PIPE-006, PIPE-007
- **Paths:** evals/runs/p1/
- **Freeze-Allowed:** no
- **Test-First:** no (a measurement run; it adds no code)
- **Acceptance:**
  - the pipeline commit, the judge codes, the launch order and the seed of the second judge are committed before any route is generated
  - `evals/runs/p1/T01.json`, `T04.json`, `T05.json`, `T12.json` exist with their gate reports; failures are reported, not regenerated beyond the repair cap
  - `evals/runs/p1/scores-judge-v2.4.md` has D1–D8, D7 verified and the total per route from `score_table.py --v24`, next to the r4 score of the same topic
  - `evals/runs/p1/README.md` (Spanish) has cost and seconds per stage from the ledgers, the continue / stop decision by the thresholds of `plan.md` §7, and deviations
  - total OpenAI spend of the run is under the approved budget and is stated
- **Verify:** `python evals/check.py evals/runs/p1`
- **Next step:** commit the scoring plan (codes, order, seed), then run the four topics with `--budget-usd`

## PIPE-009 · Full run on T01–T14 with the pipeline frozen

- **Type:** spike
- **Priority:** P1
- **Estimate:** 8 h
- **Rubric / Spec:** `plan.md` §7 step 2
- **Depends on:** PIPE-008
- **Paths:** evals/runs/p2/
- **Freeze-Allowed:** no
- **Test-First:** no (a measurement run; it adds no code)
- **Acceptance:**
  - runs only if PIPE-008 met the continue thresholds, or the owner recorded a decision to run anyway
  - 14 routes from one pipeline commit; scoring plan committed first; three second judges drawn by seed
  - `evals/runs/p2/scores-judge-v2.4.md` reports each threshold of `plan.md` §7 as pass or fail, and the noise-rule comparison with r4
  - `evals/runs/p2/README.md` (Spanish) has cost, latency (p50, max), first-pass gate rate, share of `autocontenida` checks, what could not be verified, and deviations
- **Verify:** `python evals/check.py evals/runs/p2`
- **Next step:** freeze the pipeline commit and commit the scoring plan

## PIPE-010 · Read hosts whose robots.txt asks for a long Crawl-delay, within a time budget

- **Type:** feature
- **Priority:** P1
- **Estimate:** 2 h
- **Rubric / Spec:** `plan.md` §3 S5, §6 (denial of service). Found by the first real-site run of the PIPE-002 fetcher on 2026-12-18: arXiv declares `Crawl-delay: 15`, the fetcher's `MAX_CRAWL_DELAY` is 10, so every arXiv page was dropped as `robots_crawl_delay`
- **Depends on:** PIPE-002
- **Paths:** pipeline/fetch.py, pipeline/tests/test_fetch.py
- **Freeze-Allowed:** no
- **Acceptance:**
  - a host whose `Crawl-delay` is above `MAX_CRAWL_DELAY` and at most a new long-delay cap (60 s) is read, waiting the declared delay between requests to that host, the `robots.txt` request included
  - one run reads at most 2 pages from such a host and waits at most 120 s in total for long delays; past either limit the page is dropped with reason `robots_crawl_delay`
  - a `Crawl-delay` above the long-delay cap still drops the host, as today
  - the seconds waited are written to the trace, with no cost
  - the declared delay is never shortened and no second identity or address is used to avoid it
  - tests use a fake clock; no test sleeps
- **Tests:** test_long_crawl_delay_host_is_read_after_waiting, test_long_crawl_delay_page_limit_per_run, test_long_crawl_delay_wait_budget_per_run, test_crawl_delay_above_long_cap_drops_host, test_waited_seconds_are_traced
- **Verify:** `python -m pytest -q pipeline/tests/test_fetch.py`
- **Next step:** add the five tests to `pipeline/tests/test_fetch.py` with the fake clock and see them fail
