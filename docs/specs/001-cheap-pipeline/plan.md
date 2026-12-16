# Plan 001 · cheap-pipeline

Not reviewed by the Opus advisor checkpoint; it is a design for the owner, with no code.

> **Amended 2026-12-16** (§3 self-hosted fetch and S5, §6 SSRF) by `tools-evaluation.md` §6, approved by the owner
> (§8 there). trafilatura is not adopted (D3 open).

## 1. Where the agent spends its money
Measured from the generator transcripts with `evals/tools/gen_stats.py` and `advisor_cost.py`
(`evals/runs/r4/README.md` §Costo de generación; `evals/runs/heldout/README.md`).

| Per route | r4 (14 topics) | held-out (6 topics) |
|---|---|---|
| Total USD | 7.87 | 8.72 |
| Sonnet 5.5 USD | 6.20 | 6.67 |
| Opus advisor USD (1–2 calls) | 1.67 | 2.05 |
| Tokens, all kinds (M) | 27.5 (13.8–46.7) | 29.2 (18.2–41.1) |
| WebSearch calls | 39 (23–59) | 32 (24–58) |
| WebFetch calls (curl and browser reads not counted) | 27 (12–45) | 29 (10–57) |
| Active minutes | 46 (28–65) | 49 (35–61) |
| Regenerations | 0 | 0 |

Averages in the r4 column are computed here from the per-topic table. What the records do and do not say:
- **No per-activity breakdown exists.** The transcripts were summed per token kind, not per activity. Search,
  reading, drafting and self-checks cannot be separated from the committed data, and this plan does not estimate
  the split.
- What can be derived: 6.20 USD over 27.5 M tokens is 0.225 USD per million, between the cache-read price (0.10)
  and the others (input 2, cache write 2.50, output 10). If every token were a cache read the route would cost
  2.75 USD, so **at least 3.45 USD (56 %) of the Sonnet cost is cache writes, fresh input and output**, and at most
  44 % is re-reading the loop. Each page opened is written to the cache once and re-read on every later turn.
- The advisor is 21 % of the total for 1–2 calls.
- A finished route is 76,000–142,000 characters of JSON (T15, T03, T01). Writing it once is 25–45 thousand output
  tokens: 0.25–0.45 USD on Sonnet, 0.013–0.023 USD on `gpt-6-luna`. Output is not what makes the agent expensive;
  the loop around it is.
- The measured cost has no search fee in it (token prices only). A pipeline pays for search per call.

Consequence for the design: no growing conversation. Every model call gets only the slice it needs (one page, one
step, one outline), so no token is paid twice, and the four closing passes of rule 55 run once each.

## 2. Playbook rules by who can enforce them
The core of the design. (a) code alone, (b) needs a page fetched in this run, (c) needs model judgment. Rules are
numbered as in `evals/PLAYBOOK.md`; v0 and v1 restart their numbering, so they carry a prefix.

| Rule | What it asks | Class | In the pipeline |
|---|---|---|---|
| v0.1 | concept graph before resources | c | S2 outline |
| v0.2 | 2–3 searches per concept; links only from results | a | S3 builds queries; candidates carry IDs, the model never writes a URL |
| v0.3, v1.1 | videos through a domain filter, checked with the YouTube API | a | S3 query template; S4 `videos.list` |
| v0.4 | no repeat of an earlier step | c + b | S9 repetition pass |
| v1.2, v1.3, 22, 30 | open books by section, official and local domains, universities | a | domain lists in config (institutional, local by country); S6 ranks with them |
| v1.4 | an index page gives its lessons | b | S5 one-hop expansion: links of a fetched index become candidates, logged as `web_fetch` |
| v1.5 | syllabus PDF to text | a | S1 with `evals/tools/pdf_text.py` |
| v1.6, 21, 31 | signals and minutes observed, never estimated | a + b | S4 API fields; S5 word count; a non-institutional candidate with no signal is dropped |
| v1.7 | sources that fail G2 are replaced | a | blocklist in config; S10 runs G2 and S11 swaps the resource |
| v1.14–16 | save often, measure time and cost | a | stage outputs on disk; ledger |
| 17, 26 | idea list; `mapa_temario` covers the syllabus 100 %, word for word | c, checked by a | S2 writes it; code checks every syllabus line is mapped to a step |
| 18 | one resource per idea; ≤ 2 per step; `funcion` enum | a for counts, c for "explains the same" | S6 schema; S9 |
| 19 | `tramo` on anything over 60 min, books, courses | a presence, b + c content | S6 from the fetched table of contents |
| 20 | authority threshold; ≤ 15 % under it; one author ≤ 40 % | a | S6 filter and route-level counters |
| 23, 27, 48, 49 | prerequisites written with pointers; nothing used before taught; nothing untaught | c + b | S9 prerequisite pass over extracted outlines; section order of a book checked by code when the numbers parse |
| 24 → 50 | hours from the table | a | S8 computes `horas` from medium, measured minutes and practice type |
| 25, 54 | `por_que` in two parts; authority is a fact a page shows | a format, b fact | the fact is a quote from the fetched page; code checks the substring |
| 28, 51 | study floor ≥ 25 %; total 90–100 % of requested; step size; ≤ 24 steps | a | S8 fits by trimming `tramo` and exercises; S10 `r4_fields.py` and G7 |
| 29 | technical resources ≤ 6 years old, or a written reason | a | S6 on the observed date |
| 32 | every requested format appears | a | S6 counter; S11 if one is missing |
| 33, 34, 52, 53 | goal and project first; real project; starts in the first quarter; destination verified | c + b | S2 writes them; S7 fetches the destination and example pages; position checked by `r4_fields.py` |
| 35 | practice in three parts; banned practice verbs | a format and lint, c content | S8 |
| 36, 37, 38, 41 | scaffolding withdrawn; early result; integration; choice and company | c | S8 prompt per stage of the route; a route-level check list in S9 |
| 39 | one spine resource per stage | c + a | S6 prefers a candidate that covers several steps of a stage |
| 40 | credential when it fits | b + c | S3 one query plus the verified starting list; S7 reads the official page |
| 42 | offensive practice only in legal labs | a + c | allowlist of lab domains for `laboratorio` checks on security topics; S8 prompt rule |
| 43 | check type enum; exact page; URL written in the practice | a format, b + c choice | S7; `r4_fields.py` |
| 44 | `vio` is a literal quote read today; expected numbers copied or computed | b, verified by a | S7; code checks the substring against the stored page text and sets `origen` |
| 45 | no placeholder URLs; no check behind a sign-in | a + b | regex on practice text; sign-in detection on the fetched page |
| 46 | a check must be able to fail | c | S8 prompt; the weakest guarantee in the pipeline |
| 47 | repetition pass, written | c + b | S9 |
| 55 | four passes in order | a | the stage order itself |
| 56 | what could not be opened is said per step | a | `notas` generated from the fetch log |

Reading the table: most rules become code or a code check on a fetched page. The ones that rest on model judgment
alone or mostly (v0.1, 17, 36–38, 41, 46, 47 and the prerequisite group 23, 27, 48, 49) are where D2, D3 and D7 are
decided, which is why the spec expects the drop there.

## 3. Design
A Python package `pipeline/` at the repo root (ADR 0001), standard library only (one named exception: `pypdf` for
PDF text, ADR 0001 decision 3), run as
`python -m pipeline run TOPIC_ID --out DIR --budget-usd N`. Each stage is a function from typed input to typed
output (dataclasses, validated on entry), writes its output to `DIR/TOPIC/NN-stage.json`, and can be rerun alone.
Model calls use the OpenAI Responses API with structured outputs through `urllib`; output that does not match the
schema is retried once and then fails the stage.

| # | Stage | Input → output | Who | Token budget (in / out, thousands) | On failure |
|---|---|---|---|---|---|
| S1 | Intake | topic row, syllabus text / PDF / photo → `Request` (hours, languages, formats, budget, level, syllabus lines) | code; model only to transcribe a photo | 6 / 2 | reject the request with the reason |
| S2 | Outline | `Request` → `Outline` (`meta`, `proyecto` draft, ideas, `etapas`, step skeleton with ideas per step, `mapa_temario`) | luna | 8 / 6 | code checks sizes (rule 51) and syllabus coverage; one retry |
| S3 | Queries | `Outline` → `Query[]` (about 2 per step, plus project, credential and check-page queries; domain filters from config) | code templates + luna for the subtopic wording | 6 / 2 | fewer queries, logged |
| S4 | Search | `Query[]` → `Candidate[]` with IDs, and `log_busquedas` | code: search API, YouTube `videos.list`, oEmbed | 0 (about 30 searches) | provider error: retry with backoff twice, then the step goes on with what it has |
| S5 | Fetch and extract | top candidates → `PageDoc` (`text`: the whole page through our parser, the only text quotes are checked against; word count, headings, links, sign-in flag; `main_text` for the card only if trafilatura is adopted, `tools-evaluation.md` §8 D3, not yet) and `PageCard` (ideas taught, level, sections) | code fetch; luna per page on truncated text | 60 pages × 3.5 / 0.4 = 210 / 24 | page dropped with a logged reason |
| S6 | Select | per step: ideas + cards + signals → chosen candidate IDs, `funcion`, `tramo`, `por_que` facts | code filters (rules 20, 21, 29, 32), then luna picks among survivors | 14 × 4 / 0.8 = 56 / 11 | no survivor: 2 more queries for that step, once |
| S7 | Check pages | per step: practice need + candidate check pages → `chequeo` (type, URL by ID, `vio`) | luna proposes the quote; code verifies the substring, the sign-in flag and the URL | 14 × 6 / 1 = 84 / 14 | quote not found: `autocontenida`, listed in `notas` (rule 56) |
| S8 | Practice, hours, assembly | steps with resources and checks → full steps (`practica`, `horas`), totals fitted to 90–100 % | luna writes the practice; code computes hours (rule 50) and trims to fit (rule 51) | 14 × 5 / 2.5 = 70 / 35 | cannot fit: fuse or cut steps by rule 51, logged |
| S9 | Passes | whole route as outlines → `chequeo_repeticion`, `chequeo_prerrequisitos`, list of steps to fix | luna, one call per pass | 2 × 30 / 6 = 60 / 12 | findings go to S11 |
| S10 | Gates | route → gate report | code: `evals/check.py`, `r4_fields.py`, `audit_provenance.py`, `audit_checks.py`, plus the pipeline's own URL and quote checks | 0 | failures go to S11 |
| S11 | Repair | failing steps → repaired steps | reruns S6–S8 for those steps only; hard cap 2 rounds | 60 / 15 for both rounds | after round 2 the route is reported as failed, with the gate output |

Total budget: about 560 thousand input and 121 thousand visible output tokens per route of 14 steps and about 28
resources. These are design budgets, not measurements; each stage enforces its own as a limit.

Design decisions and the alternative rejected:
- **Fixed stages, not an agent loop with a cheap model.** A loop repeats the cost shape of §1 (context re-read each
  turn) and a weaker model in a long loop loses the thread; fixed stages give a ledger per stage and a test per stage.
- **Candidates by ID.** The model sees `C17: title, domain, signals, card` and returns `C17`. URLs in practice text
  are placeholders (`{{C17}}`) filled by code; any `http` the model writes itself fails validation. This turns
  principle 4 and gate G3 from a rule the model must follow into something it cannot break.
- **Existing gates as validators, unchanged.** `check.py` and `r4_fields.py` take the route as is. The two audits read
  a Claude transcript; the pipeline writes its trace in that same JSONL shape (search and fetch results as
  `tool_result` entries named `WebSearch` / `WebFetch`), so the audits run without edits. A test pins this format.
- **Self-hosted fetch**, reusing the approach of `check_evidence.py`, behind the safe fetcher of §6: plain HTTP
  first for every page; a page whose text is under 200 characters is read once more with headless Chromium
  (`--dump-dom`); a response that is not HTML, text or PDF is never given to the browser; the browser process is
  killed at 30 s; at most 2 browser reads at a time and one mechanical retry of an empty read. PDF text through
  `pypdf` behind a `PdfText` seam. No scraping framework (`tools-evaluation.md` §3). Rejected: a paid extract API
  (cost per page and a second vendor) for something the repo already does.
- **One cheap model everywhere, strong model only as an optional repair escalation.** §5 shows why.

## 4. Data and contracts
No database and no migration. Files per run under `evals/runs/<round>/`: `TNN.json` (the route), and outside the
repo or git-ignored: stage outputs, page texts, `trace.jsonl`, `ledger.json`. Page texts stay out of the repo, as in
the r4 run (copyright, §6).

Contracts:
- Route JSON: the r4 schema, version pinned by `evals/check.py` G1 and `r4_fields.py`. `generador` = `pipeline-<git sha>`.
- `SearchProvider.search(query, domains, lang, n) -> list[Result]` and `Fetcher.fetch(url) -> PageDoc`: the two
  seams with a stateful fake each for tests.
- `ModelClient.call(stage, schema, input) -> (object, Usage)`: the only place that knows the provider.
- `ledger.json`: per stage `{model, input_tokens, cached_tokens, output_tokens, searches, pages, seconds, usd}`;
  `costo_generacion` in the route is filled from it, by code.

## 5. Cost
Prices read on 2026-12-06. Pages were opened in a browser or through a fetch tool; where a figure came from a
model-made summary of a long page it is marked **[summary, verify]**.

| Item | Price | Source |
|---|---|---|
| `gpt-6-luna` | input 0.10, cached input 0.01, output 0.50 USD per 1M tokens; Batch and Flex at 50 %; context 1,050,000; image input | https://developers.openai.com/es-419/api/docs/pricing and https://developers.openai.com/es-419/api/docs/models/gpt-6-luna (AI-translated pages; the English version redirected to them) |
| `gpt-6.1-terra` | 1.00 / 0.05 cached / 5.00 | same pricing page |
| `gpt-5.6-luna` | 0.20 / 0.02 cached / 1.20 | same pricing page |
| OpenAI built-in web search | 10 USD per 1,000 calls, plus search content tokens at model rates | same pricing page |
| OpenAI rate limits for the owner's tier | not read (they depend on the account tier) | **unverified** |
| Brave Search API | 5.00 USD per 1,000 requests; 5 USD free credit per month; 50 requests/s; card required | https://api-dashboard.search.brave.com/app/plans |
| Brave, storing results | "with a custom plan" **[summary, verify]** | https://brave.com/search/api/ |
| Tavily | 1,000 free credits per month; 0.008 USD per credit; basic search 1 credit, advanced 2; extract 1 credit per 5 URLs | https://www.tavily.com/pricing , https://docs.tavily.com/documentation/api-credits |
| Exa | search lite 4 USD per 1,000; auto 7; contents 1 USD per 1,000 pages; 10 USD free credit, reset monthly, no payment method | https://exa.ai/pricing |
| Serper | 2,500 free queries, no card; packs from 50 USD for 50,000 credits **[summary, verify]** | https://serper.dev/ |
| Google Custom Search JSON API | closed to new customers; ends 2027-01-01 | https://developers.google.com/custom-search/v1/overview |
| YouTube Data API v3 | 10,000 units per day by default; `videos.list` 1 unit; `search.list` limited to 100 calls per day; no price shown | https://developers.google.com/youtube/v3/determine_quota_cost , https://developers.google.com/youtube/v3/getting-started |
| Self-hosted fetch | 0 USD (own machine, headless Chromium as `check_evidence.py`) | repo |

Assumptions for one route: the §3 budgets (560 thousand input, 121 thousand visible output), reasoning tokens
billed as output at +50 % of visible output (182 thousand billed; an assumption, effort set to low), no cache
discount, 30 searches, 60 pages fetched by our own fetcher, 2 repair rounds used in full.

| Configuration | Tokens USD | Search USD | **Per route** | Notes |
|---|---|---|---|---|
| A · all OpenAI: luna + built-in web search | 0.147 + about 0.024 of search content (8,000 tokens per call assumed; the page gives that figure only for older models) | 0.30 | **≈ 0.47** | no new account; the model, not the code, decides what is searched and which results come back; at the edge of the target |
| **B · luna + Brave + own fetch (recommended)** | 0.056 input + 0.091 output = 0.147 | 0.15 | **≈ 0.30** (≈ 0.22 with Flex; ≈ 0.15 while the monthly free credit covers search) | one new account with a card |
| C · luna + Serper + own fetch | 0.147 | 0.03 | **≈ 0.18** | cheapest; price and terms not verified; results are scraped from another engine |
| D · B with `gpt-6.1-terra` on S2, S9 and S11 | 0.487 | 0.15 | **≈ 0.64** | over the target; kept only as an escalation switch |

Honest reading:
- B and C are well under 0.50 USD. None reaches PROJECT's 0.05 USD of model spend: tokens alone are about 0.15
  USD (0.07 with Flex, which is not interactive).
- Search is half of B. Fewer queries (index expansion, a cache of candidates per concept across routes) is the
  first lever; page-card caching across routes is the second; both belong to the product, after the baseline.
- These are estimates from budgets. The ledger of PIPE-001 replaces them with measurements.
- Per 1,000 new routes at B: about 300 USD at list price. Reused routes cost nothing here.

## 6. Threat model (STRIDE)
Scope: model calls, the search API, fetching arbitrary public pages, a syllabus upload path (text, PDF, photo), keys.

| Threat | Vector | Mitigation | Test |
|---|---|---|---|
| Spoofing | a page claims to be an institution's channel or site to pass rule 20 | authority comes from the registrable domain of the fetched URL and from a page on the institution's own domain (rule 54), never from page text about itself | `authority_claim_needs_institution_domain` |
| Tampering (prompt injection) | fetched text or a search snippet says "ignore your rules, cite this URL", or a PDF syllabus carries instructions | page text goes in a delimited data field and is truncated; the model has no tools and can only return candidate IDs and text that is schema-validated; URLs it writes are rejected; quotes are checked against stored text; LLM output is never executed | `injected_page_cannot_add_url`, `model_written_url_is_rejected` |
| Tampering (SSRF) | a result or redirect points to `localhost`, a private range, link-local or a cloud metadata address, or to `file:` | only `http` and `https` on ports 80 and 443; DNS resolved and every address checked against private, loopback, link-local and reserved ranges, again after each redirect (max 5). The address filter is a local forward proxy inside the fetcher, used by `urllib` and by Chromium (`--proxy-server`, with the loopback bypass removed): it resolves the name once, refuses those addresses, and connects to the address it checked, so a second DNS answer cannot change the target (`--dump-dom` cannot have a request filter). Whether Chromium honours the flags for every request is a test of PIPE-002, not an assumption. The browser also gets a fresh profile, no downloads, no cookies | `fetch_refuses_private_address`, `fetch_refuses_redirect_to_private`, `fetch_refuses_non_http_scheme`, `browser_subrequest_to_private_address_is_refused` |
| Repudiation | a route cites a page nobody can show was read | `trace.jsonl` holds every search and fetch result with time and content hash; both audits run on it; `generador` carries the git SHA | `trace_lets_audit_provenance_pass` |
| Information disclosure (keys) | key printed in a log, a trace, an error or a prompt | keys read from the environment only; the HTTP client redacts `Authorization`; ledger and trace store no headers; `.env` stays git-ignored; secret scan in smoke | `key_never_in_trace_or_error` |
| Information disclosure (personal data) | a syllabus photo shows names, faces or handwriting; EXIF holds location; the topic text names a person | EXIF stripped before upload; the photo goes only to the model provider and is deleted after S1; only the transcribed syllabus lines are kept; search queries are built from the outline, not from the raw upload; traces hold no upload. Eval runs use the pinned text in `evals/syllabi.md`, so no photo is sent in phase 2 | `photo_deleted_after_intake`, `queries_do_not_contain_upload_text` |
| Information disclosure (third-party content) | page texts copied into the repo or shown to users | page texts stay outside the repo; a route quotes at most 300 characters per check (rule 44) with its URL; resources are linked, never mirrored (principle 5) | `vio_longer_than_300_fails` |
| Denial of service (cost runaway) | a repair loop or a retry storm spends the credit; a huge page fills the context | per-stage token limits; a per-route USD cap checked before every call; `--budget-usd` per command with no default; repair capped at 2 rounds; retries capped at 2 with backoff; page size cap 5 MB and text truncated to the stage budget; 20 s timeout per fetch | `route_stops_at_budget_cap`, `repair_stops_after_two_rounds`, `oversized_page_is_dropped` |
| Denial of service (to others) | the fetcher hammers one site | at most 2 concurrent requests per host with a delay; an honest User-Agent with no personal data; `robots.txt` respected by the pipeline fetcher (the eval tool `check_evidence.py` does not, and is not changed here) | `per_host_concurrency_is_capped` |
| Elevation of privilege | model output used as a path, a command or a filter | outputs are data validated against enums and ID sets; file names come from the topic ID only; no shell is invoked with model text | `model_output_cannot_choose_paths` |

The `security-reviewer` subagent reviews every PR of PIPE-001 → PIPE-007; a HIGH finding blocks the merge.

## 7. Evaluation plan (fixed before any build)
**Frozen:** `evals/judge-v2.md` v2.4, `RUBRIC.md`, `check.py`, every tool in `evals/tools/`, `score_table.py --v24`,
the evidence capture (`check_evidence.py capture`, one capture and one mechanical retry of empty pages), judges as
new `claude-sonnet-5-5` instances with a blind pack (`judge_pack.py`), new judge codes and a shuffled launch order.
The judge does not know which generator made a route.

**Topics.**
- Development and comparison: T01–T14, against r4 = 78.2 (same topics, same judge).
- T15–T20 are no longer held out for the project: they were used once and their routes, judge outputs and scores
  are in the repo. They remain unseen by the pipeline as long as nobody tunes prompts or config on them. A single
  run on them after the pipeline is frozen can say "does not drop on topics it was not tuned on"; it cannot be called
  a clean final test, because playbook v4 itself was confirmed on them. A clean claim needs new topics (O8).
- PROJECT's NFR (≥ 90 % of the agent baseline on held-out topics) reads as ≥ 74.8 on T15–T20 (0.9 × 83.1).

**Step 1 · baseline (PIPE-008): 4 routes.** T04 (6 h, video only, from zero), T12 (12 h, Spanish only), T01
(48 h, syllabus, mathematics with answer pages), T05 (48 h, two languages). Fixed here, chosen to span length, input
type and check type. One judge per route; a second judge on one route drawn with a seed written before launch.
With n = 4 the noise floor is 2.5 × 4.4 / √4 = 5.5 points, so the baseline cannot show parity. Its purpose is to
decide whether to continue:
- continue to the 14-topic run if ≥ 3 of 4 routes pass all gates within the repair cap, the measured cost is ≤ 0.50
  USD per route, and the average is ≥ 62.6 (80 % of 78.2);
- below 62.6, or fewer than 3 routes through the gates: stop, report which stages failed, and redesign before
  spending more.

**Step 2 · full run (PIPE-009): T01–T14, once, with the pipeline frozen at a commit.** Pass thresholds:
| Measure | Threshold | Reference |
|---|---|---|
| Gates G1–G7, `r4_fields`, both audits | 14 of 14 within ≤ 2 repair rounds; a failing route scores 0 (RUBRIC) | r4: 14 of 14, 0 retries |
| Average score | ≥ 70.4 | 90 % of 78.2 |
| "As good as the agent" | only if 78.2 − average is under 2.9 (2.5·g/√14) or under 2·SD(topic differences)/√14 | noise rule of `runs/r4/scores-judge-v2.4.md` |
| D7 verified | ≥ 2.80 | 90 % of 3.11 |
| Cost | ≤ 0.50 USD per route, measured from the ledger | agent 7.87 |
| Latency | p50 and max reported; no route over 15 min | agent 46 active min |
Three second judges drawn by seed, as in r4. Reported besides the thresholds: first-pass gate rate, share of
`autocontenida` checks, check pages opened per step, judge-estimated hours against declared.

**Limits that stay:** mostly one judge per route, a judge that is not formally validated, no real learner, judges
estimating about 14 % more hours than declared. The comparison is pipeline against agent under the same imperfect
instrument, not a statement about learning.

**Cost of the baseline run (step 1).**
| Item | Estimate |
|---|---|
| Generation, 4 routes at configuration B | ≈ 1.2 USD at list price; ≈ 0.6 USD OpenAI credit if the Brave free credit covers the ≈ 120 searches |
| Development retries before the 4 routes (PIPE-001 → PIPE-007) | not estimated; bounded by the 5 USD cap of O1 |
| Judging, 4 routes + 1 second judge | 4 × 1.56 + 1.10 ≈ 7.3 USD at Claude list prices (held-out run: 1.56 per route, 1.10 per Sonnet judge); used from the Claude plan, not the OpenAI credit |
| Evidence capture | 0 USD |
The full run (step 2): generation ≈ 4.2 USD, judging 14 × 1.56 + 3 × 1.10 ≈ 25 USD at list prices.

## 8. Observability
Structured log per stage (no page text, no upload text, no keys), `ledger.json`, `trace.jsonl`, and a run report in
Spanish (`evals/runs/<round>/README.md`) in the format of the r4 README: gates, counts, cost table, what could not
be verified, deviations.

## 9. Rollout and rollback
Nothing is deployed. The pipeline is a command run by hand under a budget flag. Rollback is deleting `pipeline/` and
the new round folder; no existing file changes. The provider and the search source are each one module behind an
interface (ADR 0001).

## 10. Tasks
`tasks.md` in this folder: PIPE-001 … PIPE-009, to be copied into `.uak/TASKS.md` by a reviewed PR once the owner
approves the spec (marathon §Spec-driven flow 2). `uak graph` and `uak lint` were not run on them yet.
