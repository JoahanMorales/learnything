# pipeline · cheap fixed route generator (spec 001)

Design: `docs/specs/001-cheap-pipeline/` and `docs/adr/0001-cheap-pipeline-stack.md` (draft; the location of this
package at the repo root is provisional, spec question Q4). Standard library only.

## What exists (PIPE-001, the thinnest end-to-end baseline)
`python -m pipeline run T04 --out DIR --budget-usd N` reads the topic row of `evals/topics.md` and runs:

| Stage | Who | Output in `DIR/T04/` |
|---|---|---|
| S1 intake | code | `01-intake.json` |
| S2 outline | model | `02-outline.json` |
| S3 queries | code, from the outline's wording | `03-queries.json` |
| S4 search | search API + video API | `04-search.json` (search log, candidates `C1`, `C2`, …) |
| S6 select | model, by candidate ID | `06-select.json` |
| S8 practice and hours | model writes the practice; code sets every time (playbook rules 50, 51) | `08-practice.json` |
| S10 gates | `evals/check.py`, unchanged | `10-gates.json` |

`DIR/T04.json` is written only when the route passes the gates. `DIR/T04/ledger.json` (tokens, searches, seconds
and USD per stage) and `DIR/T04/trace.jsonl` (every search and lookup result, with time and hash) are always
written; a failed or stopped route also leaves `failure.json`.

Rules the code enforces, not the model:
- The model never sees or writes a URL. It answers with candidate IDs; a URL or an unknown ID in its output is
  rejected, retried once, and then fails the stage.
- `minutos` and `senales` are the video API's fields; `horas` come from the rule-50 table; the total lands within
  90–100 % of the requested hours or the route fails.
- A paid call that could take the route past its cap is refused. The cap is the smaller of `--budget-usd` (no
  default) and 0.60 USD per route (spec O5).
- Keys come from the environment (`OPENAI_API_KEY`, `BRAVE_API_KEY`, `YOUTUBE_API_KEY`), travel in headers only and
  are removed from every file and message the run writes.

## Not there yet
Video format only; no page is fetched, so every check is `autocontenida`; no project, credentials, repetition or
prerequisite passes, repair loop, provider retries, or rerun of a single stage (PIPE-002 … PIPE-007). The provider
classes in `providers.py` have not been run against the live APIs: tests reach them through a fake transport.

## Seams (plan.md §4)
`contracts.py`: `SearchProvider.search(query, domains, lang, n)`, `VideoSignals.lookup(video_ids)` and
`ModelClient.call(stage, schema, input, max_output_tokens) -> (object, Usage)`. Tests replace all three with
stateful fakes: no network, no key, no paid call.

## Tests
`python -m pytest -q pipeline/tests`

## A real run (owner only: it spends money)
With the three keys exported in the shell and a budget the owner approved:
`python -m pipeline run T04 --out evals/runs/p0 --budget-usd 0.60`, then `python evals/check.py evals/runs/p0`.
