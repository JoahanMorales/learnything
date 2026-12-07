# Spec 001 · cheap-pipeline (phase 2 of the route generator)
- Status: draft (for owner review, 2026-12-06) · Owner: @JoahanMorales · PROJECT principles: 1, 3, 4, 7
- Depends on PR #4 (`feat/eval-003`): playbook v4, judge v2.4, the gates and the r4 / held-out reference runs.
- Design only. Nothing here was built or run; no paid API was called. Prices were read on 2026-12-06 (`plan.md` §Cost).

## Decisions only the owner can make
| # | Decision | Recommendation | Why |
|---|---|---|---|
| O1 | Spend OpenAI credit on phase 2 | Yes, with a hard cap of **5 USD** for tasks PIPE-001 → PIPE-008 (the baseline), enforced in code | The baseline needs about 1.2 USD at list price; the rest covers development retries |
| O2 | Model tier | **`gpt-6-luna`** for every model stage (0.10 / 0.50 USD per 1M tokens); `gpt-6.1-terra` (1.00 / 5.00) only as an escalation in the repair loop, off by default | Terra on the judgment stages alone puts tokens at about 0.49 USD per route (`plan.md` §Cost) |
| O3 | Search source, which needs a new account | **Brave Search API** for the baseline (5 USD per 1,000 requests, 5 USD free credit per month; a card is required to subscribe). Search sits behind an interface, so the choice is cheap to change | It is a search index with published limits (50 requests/s). The free credit covers the baseline and the 14-topic run. Its terms on storing results must be read before production (open question Q2) |
| O4 | Creating the account and accepting its terms | The owner does it; the key goes in `.env` as `BRAVE_API_KEY`, next to `OPENAI_API_KEY` | Agents never create accounts or read `.env` (AGENTS.md §1.3, §1.5) |
| O5 | Budget cap per run | Per route **0.60 USD** (the run aborts that route and reports); per command a `--budget-usd` flag with no default | A loop bug must not spend the credit |
| O6 | A YouTube Data API key (free quota, Google Cloud project) | Yes, for view counts, dates and durations (`videos.list`, 1 unit of 10,000 per day). Without it the pipeline reads the same signals from the video page, which YouTube throttles (playbook v1 rule 6) | Rules 20, 21, 29 and 31 depend on observed signals |
| O7 | Judging the baseline with Claude Sonnet judges (about 1.56 USD per route at list price, on the Claude plan, not on the OpenAI credit) | Yes: 4 routes, one judge each, a second judge on one route drawn by seed | Same judge as the reference; a different judge would not be comparable |
| O8 | A new final test set | Write 6 new topics (T21–T26) before the pipeline's final test | T15–T20 were used once and their routes and scores are in the repo (see §Evaluation) |

## Problem
The method that scores well is too expensive to ship. Playbook v4 run by a Sonnet agent with a browser scores 78.2 on
the 14 tuning topics and 83.1 on T15–T20 under judge v2.4, at 7.87 and 8.72 USD per route for generation
(`evals/runs/r4/README.md`, `evals/runs/heldout/README.md`). PROJECT.md asks for a roadmap at "cents" and sets a
proposed target of 0.05 USD of model spend and 120 s per new roadmap. The agent spends 28–65 active minutes and
13.8–46.7 M tokens per route, almost all of it cache reads of its own growing loop (playbook v1 rule 16).

Phase 2 turns the playbook into a fixed pipeline: stages with typed inputs and outputs, a cheap model where judgment
is needed, plain code everywhere else, and the existing gates as its validators. It is then measured with the same
frozen judge against the 78.2 / 83.1 reference.

## Stories
- As the owner, I want a route for a tuning topic generated for well under 0.50 USD, so that I can see how much
  quality the cheap method keeps before building the product around it.
- As the owner, I want every stage's cost and time logged per route, so that I know where the remaining money goes.
- As a learner (later), I want the cheap route to keep what the judge rewards: checks I can open, hours that fit,
  nothing repeated and nothing used before it is taught.

## Acceptance criteria (EARS)
Pipeline behavior:
- When given a request row of `evals/topics.md` (and, for syllabus topics, the pinned text of `evals/syllabi.md`), the
  system shall write one route JSON in the r4 schema (G1 fields plus `meta`, `proyecto`, `etapas`, `mapa_temario`,
  `chequeo_prerrequisitos`, `chequeo_repeticion`, and per step `chequeo` and `horas`).
- When the route is written, the system shall have run `evals/check.py` (G1–G7), `evals/tools/r4_fields.py` and both
  provenance audits on it, and shall record each result in the run report.
- While generating, the system shall take every URL in the route from a search result or a page it fetched in this
  run; the model selects candidates by ID and never writes a URL (PROJECT principle 4).
- While generating, the system shall take `senales`, `minutos` and `horas` only from fetched data and the rule-50
  table, never from model text.
- When a step cites a check page, the system shall verify in code that `chequeo.vio` is a literal substring of the
  text fetched from that page in this run; if it is not, the check becomes `autocontenida` or the step is repaired.
- If a gate or a field check fails, the system shall run at most 2 repair rounds on the failing steps only, then stop
  and report the route as failed with the exact gate output.
- If the spend of a route reaches its cap (O5), the system shall stop that route, keep the partial stage outputs and
  report the amount spent.
- If a fetched page is larger than the size limit, is not on the public internet, redirects to a private address or
  asks for a sign-in, the system shall discard it and log the reason.
- While running, the system shall write a per-stage ledger (model, input, cached and output tokens, searches, pages,
  seconds, USD) and a trace of every search and fetch result.
- The system shall read keys only from the environment and shall never write them to logs, traces, prompts or routes.

Evaluation (fixed before any build; details in `plan.md` §Evaluation plan):
- When a run is scored, the judge prompt, the tools and the rubric shall be the frozen v2.4 files of `feat/eval-003`.
- When the 14-topic run is scored, phase 2 passes only if all of these hold: 14 of 14 routes pass the gates within
  the repair cap; the average is ≥ 70.4 (90 % of 78.2, RUBRIC.md phase-2 bar); D7 verified is ≥ 2.80 (90 % of 3.11);
  the measured average cost is ≤ 0.50 USD per route.
- When the average is compared with r4, "as good as the agent" shall be claimed only if the drop is inside the
  existing noise rule (`runs/r4/scores-judge-v2.4.md`): below 2.5·g/√n = 2.9 points for n = 14, g = 4.4, or below
  2·SD of the per-topic differences /√n.

## Non-functional
| Attribute | Target for phase 2 | Note |
|---|---|---|
| Cost per route | ≤ 0.50 USD measured (hard); estimate 0.30 USD at list price | PROJECT's 0.05 USD of model spend is **not** reached by this design: the estimate is about 0.15 USD of tokens (0.07 with Flex). §Cost in `plan.md` says what would close the gap |
| Latency | measured and reported (p50, max); cap 15 min per route | PROJECT's 120 s is not expected on the first version; no number is promised before a run |
| Gates | 100 % of routes pass G1–G7, `r4_fields`, both audits, with ≤ 2 repair rounds | first-pass rate reported too |
| Tests | every stage has a test with fakes; no network and no key in tests | PROJECT coverage rule |
| Privacy | syllabus photos: EXIF removed, sent only to the model provider, deleted after the run, never in traces | PROJECT principle 1 |

## What the cheap pipeline is expected to lose
Stated before measuring, so the result can contradict it:
1. **Order and repetition (D2 2.68, D3 2.82, already the agent's weakest).** These need reading what each resource
   teaches and comparing across the route. The agent does it with a strong model over many turns; the pipeline does
   it in one pass per route with a cheap model over extracted outlines. Expected: the largest drop.
2. **Check pages (D7 verified 3.11).** The agent browses until it finds the exact answers page or level page (95 of
   180 steps in r4). The pipeline gets one search and one hop. Expected: more `autocontenida` checks, and with them
   more expected values that a cheap model computed; the code can verify a quote, not a calculation.
3. **Project destination and credential (rules 34, 40, 52, 53).** "An example published by someone of that level" is
   an open-ended search. Expected: more `publico: false` or weaker examples.
4. **Pages that need JavaScript or block bots.** Same limit as `check_evidence.py`; the agent could switch tools.
5. **Not expected to drop:** gates, hours fit (rule 50–51), signals and authority thresholds (rules 20–21, 29),
   provenance. These move from model discipline to code.
Neither method sees video content; that limit is unchanged.

## Out of scope
- The product API, the database, the web UI, user accounts, reuse of roadmaps, progress tracking.
- Changing `evals/PLAYBOOK.md`, `evals/judge-v2.md`, `RUBRIC.md`, the scoring tools or any existing round.
- Validating the judge, or testing routes with real learners (known limits of the measurement; they stay open).
- Tuning for the 0.05 USD and 120 s targets; this spec measures the distance first.

## Open questions
- [x] Q1 · O1–O8 above · answered by the owner (2026-12-07, see the "Owner decisions" line below)
- [ ] Q2 · Do the search provider's terms allow storing result URLs in a roadmap shown to users? The Brave page
  states that storage needs a custom plan (read through a page summary, **unverified**); the answer decides the
  production provider, not the baseline · answered by the owner, after reading the terms
- [ ] Q3 · May the pipeline's final test reuse T15–T20 once, with the claim limited as in `plan.md`, or does it wait
  for T21–T26? · answered by the owner
- [ ] Q4 · Does `pipeline/` at the repo root fit the product layout the owner has in mind (ADR 0001)? · owner

**Owner decisions:** O1–O8 approved as recommended. Asked "¿Apruebas las recomendaciones O1–O8 tal como están?",
the owner answered, verbatim: "Sí, las apruebo" (2026-12-07). The answer was relayed through the coordinating
agent session; it is not a `uak decision` or `uak allow` run by the human. Q2, Q3 and Q4 stay open.
