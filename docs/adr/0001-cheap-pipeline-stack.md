# ADR 0001 · Stack of the cheap route-generation pipeline
- Status: proposed (draft, not accepted) · Date: 2026-12-06 · Decider: @JoahanMorales

> **Amended 2026-12-16** (decision 3, alternatives) by `docs/specs/001-cheap-pipeline/tools-evaluation.md` §6, approved
> by the owner (§8 there). The ADR itself stays a draft.

## Context
Phase 1 found a method that scores 78.2 (tuning topics) and 83.1 (T15–T20) under judge v2.4 but costs 7.87–8.72 USD
per route with a Sonnet agent and a browser. Phase 2 (`docs/specs/001-cheap-pipeline/`) distills it into a fixed
pipeline that runs on the owner's OpenAI credit, with a target well under 0.50 USD per route and PROJECT's proposed
0.05 USD of model spend as the direction. Four choices are costly to reverse once prompts, tests and measurements
are built on them. Prices and their sources are in `plan.md` §5 (read 2026-12-06).

## Decision
1. **Provider and model tier:** OpenAI, `gpt-6-luna` for every model stage (0.10 / 0.50 USD per 1M tokens), through
   the Responses API with structured outputs. `gpt-6.1-terra` is an optional escalation in the repair loop only.
   All calls go through one `ModelClient` module.
2. **Search source:** a dedicated search API behind a `SearchProvider` interface; Brave Search API for the baseline
   (5 USD per 1,000 requests, 5 USD free credit per month). Video signals from the YouTube Data API `videos.list`.
   Pages are fetched by the pipeline itself (plain HTTP, headless Chromium as a fallback), not by a paid extract API.
3. **Language and runtime:** Python (3.11 or later), standard library only, like `evals/`. No SDK; HTTP through
   `urllib`. One named exception: `pypdf` for PDF text, pinned, behind a seam (added in PIPE-002 with its
   `uak decision`). One conditional: `trafilatura` for page-card text, not adopted unless the trial threshold of
   `tools-evaluation.md` §8 D3 is met.
4. **Location:** a top-level package `pipeline/` with its tests in `pipeline/tests/`. It imports the validators from
   `evals/` and never the other way round. Run outputs go to `evals/runs/<round>/`.

## Alternatives
- **OpenAI built-in web search instead of a search API:** no new account, but about 0.47 USD per route, and the
  model decides what is searched and returned, which weakens the "candidates by ID" control that enforces
  principle 4.
- **Serper:** the cheapest search (about 0.03 USD per route) with 2,500 free queries; its pack prices and terms
  were not verified, and it resells another engine's results. Kept as the fallback behind the same interface.
- **Tavily, Exa:** 0.24 and 0.12 USD of search per route at 30 queries; no advantage over Brave for plain web
  results. Google Custom Search is closed to new customers and ends on 2027-01-01.
- **`gpt-6.1-terra` on the judgment stages:** about 0.49 USD of tokens per route, over the target before search.
- **Another provider's cheap model:** the owner's credit is with OpenAI. `ModelClient` keeps the switch to one file.
- **A cheap model in an agent loop:** repeats the cost shape of the agent (the context is re-read every turn) and
  cannot be tested per stage.
- **The OpenAI SDK and an HTML-extraction library:** each new dependency is a `uak decision` (marathon §Security 5);
  the standard library is enough for JSON over HTTPS, and the repo already extracts text without one.
- **An existing scraping framework (Crawl4AI, Firecrawl, ScrapeGraphAI, browser agents, self-healing scrapers):**
  each fails a project rule (stealth layers in required installs, a copyleft server to operate, a paid cloud, a
  model call per page or click, or a single maintainer); reasons per tool in `tools-evaluation.md` §3.
- **TypeScript inside the future web app:** the gates and audits are Python; a second language would mean
  re-implementing them or calling across runtimes.
- **`evals/pipeline/`:** the pipeline is product code that the evals measure; putting it under `evals/` would mix
  the thing measured with the instrument.

## Consequences
- Easy: per-stage tests with fakes, a per-stage cost ledger, swapping the model or the search source in one module,
  running the existing gates as the pipeline's validators.
- Hard: no SDK conveniences (retries, streaming, typed responses are written by hand); a cheap model on the
  judgment stages is the main quality risk (order, repetition, checks); a search account with a card is needed;
  the storage terms of the search provider must be cleared before production.
- Not decided here: the production search provider (after the terms review), where secrets live in production, and
  how the pipeline is called by the product API.
- To reverse: replace `ModelClient` or the `SearchProvider` implementation and rerun the baseline; moving the
  package is a rename. Prompts tuned for one model are the part that does not transfer for free.
