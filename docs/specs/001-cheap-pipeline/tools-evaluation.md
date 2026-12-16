# Tools evaluation 001 · existing open tools for search and page reading

- Status: **approved by the owner**: the owner approved D1–D7 as recommended on 2026-12-16. Asked "¿Apruebas D1 a D7 como vienen recomendadas?", the owner
  answered "Sí, las apruebo". The answer was relayed by the coordinating session; it is not a `uak decision` run by
  the human, and merging this pull request is the owner's own confirmation. The edits of §6 are applied in
  `plan.md`, `tasks.md` and ADR 0001 (D7). D3 stays conditional: trafilatura is not adopted.
- Why: on 2026-12-16 the owner asked to use existing open tools for the pipeline's search and page reading instead
  of writing everything. This document checks each candidate at its source, decides per stage, and measures what
  could be measured.
- Not reviewed by the Opus advisor checkpoint or by `security-reviewer`.

## 1. Summary
1. **No scraping framework is adopted.** Crawl4AI, Firecrawl, ScrapeGraphAI, Browser Use, Stagehand, crawloop,
   3tears-scrape and anansi each fail at least one project rule: a stealth or anti-bot layer in the core or in the
   required dependencies, a copyleft server to operate, a paid cloud, a model call per page or per click, or a
   single maintainer. Their useful ideas are already in the plan or are small enough to write (§4).
2. **Search stays as approved**: Brave Search API behind `SearchProvider`. The open alternatives (SearXNG, ddgs,
   Jina) get their results by reading other engines' pages without an API, which is the bot-detection problem moved
   one layer down.
3. **The measured trial does not support replacing our reader.** On 30 pages chosen to over-represent hard cases,
   the current reader read 25 and plain HTTP with our own parser read 22, in 0.5 s per page instead of 2.7 s; both
   found the same 29 of 55 quoted fragments literally and 35 after whitespace normalisation (§5). What the trial
   shows is where our own code needs work: non-HTML downloads that hang the browser, quotes lost to whitespace, and
   `robots.txt`.
4. **Two libraries are worth a dependency decision, both for extraction, none for fetching**: `pypdf` (PDF text;
   already used by `evals/tools/pdf_text.py` when installed) now, and `trafilatura` (main text of a page for the
   page card) only if the part of the trial that could not run meets the threshold fixed in §8 D3.
5. **The trial is incomplete.** The kit's guard refuses `pip install` in marathon mode, also into a throwaway
   environment, so the third-party extractors and Playwright were not run. The owner can run one command to finish
   it (§5.4).
6. **Our own code stays** for everything the route's guarantees rest on: provenance by candidate ID, the quote
   check, URL safety (SSRF), `robots.txt`, size and time caps, the budget ledger.

## 2. Candidates, checked at the source
Read on 2026-12-16 from the GitHub REST API (`api.github.com/repos/OWNER/REPO`, `/releases`, `/contributors`, the
issue search for open and closed counts), the raw `LICENSE`, `README` and `pyproject.toml` of each default branch,
the PyPI JSON API (`pypi.org/pypi/NAME/json`) and the arXiv API. "Issues" is open / closed issues without pull
requests. Nothing below comes from a vendor blog. What was not opened is marked **unverified**.

### 2.1 Scraping frameworks and browser agents
| Tool (source) | What it does | License | Maintenance | Runtime | Account / third party | Anti-bot features | Stage |
|---|---|---|---|---|---|---|---|
| **Crawl4AI** (github.com/unclecode/crawl4ai) | async crawler on Playwright that returns Markdown; optional LLM extraction; Docker server | Apache-2.0 | v0.9.6 on 2026-11-20, pushed 2026-12-16; issues 70 / 1,046; commits: unclecode 1,073, next 464 | Python; 34 direct dependencies, among them `patchright`, `playwright-stealth`, a pinned fork `unclecode-litellm==1.81.13`, `numpy`, `nltk` | library needs none; the README now leads with a paid cloud ("Crawl4AI Cloud") | `enable_stealth` and an undetected-browser adapter; off by default (`enable_stealth: bool = False` in `async_configs.py`), but both stealth packages are required installs; `check_robots_txt` is off by default | S5 |
| **Firecrawl** (github.com/firecrawl/firecrawl) | scrape, crawl and search API that returns Markdown | server AGPL-3.0 (`LICENSE`); SDKs MIT (`apps/python-sdk/LICENSE`) | last tagged release v2.11.0 on 2026-06-19, pushed 2026-12-16; issues 191 / 917 | TypeScript server; self-hosting is Docker Compose with API, workers, a Playwright service, Redis, RabbitMQ and PostgreSQL (`SELF_HOST.md`) | cloud needs a key (the README also describes a keyless tier of 1,000 credits a month); the cloud sees every URL we read | `SELF_HOST.md`: self-hosted scraping is "bundled Playwright with basic fetch fallback"; the proprietary engine is separate | S4, S5 |
| **ScrapeGraphAI** (github.com/ScrapeGraphAI/Scrapegraph-ai) | LLM pipelines that turn a page into structured data from a prompt | MIT | v2.3.1 on 2026-10-06; issues 11 / 429; commits: one author 1,502, next human 378 | Python; seven `langchain*` packages, `free-proxy`, `undetected-playwright`, `ddgs`, and the SDK of its own paid API (`scrapegraph-py`) | library needs an LLM key; managed API is paid | `free-proxy` and `undetected-playwright` are required installs | S5 (cards) |
| **Browser Use** (github.com/browser-use/browser-use) | an agent that drives a browser by writing code, one model call per action | MIT | 1.0.12 on 2026-12-08; issues 167 / 1,614 | Python; a browser | README quickstart defaults to its cloud browser and its own model gateway with `BROWSER_USE_API_KEY`; telemetry events described in the README | its README opens with "Browser Use is stealth browser infrastructure for AI agents" and lists CAPTCHA handling in an example | S5, S7 |
| **Stagehand** (github.com/browserbase/stagehand) | browser automation with natural-language actions, by Browserbase | MIT | 4.5.0 on 2026-12-16 (TypeScript and a Python package); issues 118 / 332 | TypeScript first; a browser, local or Browserbase cloud | LLM key per action; Browserbase cloud optional | not read in the source: **unverified** | S5, S7 |
| **crawloop** (pypi.org/project/crawloop, github.com/Jimmynycu/Crawloop) | an LLM writes a per-site extractor once; it is regenerated when the site changes | Apache-2.0 (repo); no license field on PyPI | 2 releases, both on 2026-06-14, marked pre-release; 1 contributor, 11 commits | Python ≥ 3.12; `patchright`, `litellm`, `playwright` | LLM key | README: an "access-recovery" ladder "backoff → stealth browser → session → bypass token" for 429, login walls and anti-bot blocks; `respect_robots: false` by default | none |
| **3tears-scrape** (pypi.org/project/3tears-scrape, github.com/pacepace/3tears) | one package of a larger framework: a model proposes extractions, each is checked against the page, the winner is kept as a recipe | MIT repo; PyPI expression `MIT AND MPL-2.0 AND LicenseRef-noVNC-DES` | 133 releases since 2026-07-25, latest 0.96.7 on 2026-12-09; 2 contributors | Python ≥ 3.14; `camoufox`, `httpx[socks]`, `langchain-core`, `pyarrow`, six sibling packages | LLM key | its README lists a "stealth Firefox" driver (camoufox) and a driver for "bot-challenged" documents through an AGPL sidecar | none |
| **anansi** (github.com/mdowis/anansi) | scraper whose CSS selectors are repaired when they break; MCP server | Apache-2.0 | v1.2.0 on 2026-09-02; 1 human contributor, 59 commits; issues 0 / 17 | Python; `httpx`, Playwright | none | README: "A self-healing web scraper for hostile sites"; TLS-fingerprint mimicry, handling of Cloudflare, Akamai and DataDome, proxy rotation, CAPTCHA | none |
| **arXiv 2404.12753** (arxiv.org/abs/2404.12753v2) | paper "AutoScraper" (Huang et al., EMNLP 2024): an LLM generates a reusable scraper from the HTML tree in two stages | paper; its code repository was not opened: **unverified** | v2 of 2024-09-26 | — | — | — | idea only |

The three tiny packages were evaluated by reading only; none was installed or run.

### 2.2 HTML and PDF to text
| Tool (source) | What it does | License | Maintenance | Dependencies | Stage |
|---|---|---|---|---|---|
| **trafilatura** (github.com/adbar/trafilatura) | main text of a web page (drops menus, footers, comments); also metadata | Apache-2.0 (`pyproject.toml`) | v2.4.0 on 2026-11-23, pushed 2026-12-15; issues 36 / 514; commits: adbar 246, next 96; repository since 2019 | `lxml`, `courlan`, `htmldate`, `charset_normalizer`, `urllib3`, `certifi`; Python ≥ 3.10; no browser, no network needed when given HTML | S5 card text |
| **htmldate** (github.com/adbar/htmldate) | publication date of a page | Apache-2.0 | v1.11.0 on 2026-10-02; same main author | comes with trafilatura | S6 rule 29 |
| **readability-lxml** (github.com/buriy/python-readability) | main article of a page | Apache-2.0 | 0.9 on 2026-08-26; the release before it is from 2020-07 | `lxml` | S5 |
| **inscriptis** (github.com/weblyzard/inscriptis) | HTML to text that keeps table layout | Apache-2.0 | 2.9.0 on 2026-12-14; one author with 709 commits, next 21; issues 7 / 38 | `lxml`, `requests` (**unverified**, not read) | S5 |
| **markitdown** (github.com/microsoft/markitdown) | many file types to Markdown | MIT | v0.1.10 on 2026-12-03 (still 0.x); issues 365 open / 388 closed | several per format | S5 |
| **Playwright for Python** (github.com/microsoft/playwright-python) | drives a real browser; request interception, timeouts | Apache-2.0 | v1.66.0 on 2026-12-10; issues 1 / 1,583 | its own browser download; a Node driver inside the wheel | S5 render |
| **pypdf** (github.com/py-pdf/pypdf) | PDF text in pure Python | BSD-3-Clause by the text of `LICENSE` (the GitHub API reports "NOASSERTION") | 7.4.0 on 2026-12-14; issues 103 / 1,437; several maintainers | none required | S1, S5, S7 |
| **pdfminer.six** (github.com/pdfminer/pdfminer.six) | PDF text with layout analysis | MIT | release 20260107, pushed 2026-11-23; issues 203 / 668 | `charset-normalizer`, `cryptography` (**unverified**, not read) | S5 |

### 2.3 Search
| Tool (source) | What it does | License | Maintenance | Why it matters here |
|---|---|---|---|---|
| **Brave Search API** | the approved search source (ADR 0001) | commercial API | — | unchanged; an index with an API and terms |
| **SearXNG** (github.com/searxng/searxng) | self-hosted metasearch: sends the query to other engines and merges their results | AGPL-3.0 | no tagged releases (rolling), pushed 2026-12-16; issues 181 / 1,529 | no account; a service to run; results come from engines queried without their API |
| **ddgs** (github.com/deedy5/ddgs) | Python library that reads the result pages of several engines | MIT | v9.16.1 on 2026-10-23; one author with 876 commits, nobody else over 2 | its README ends with "This library is for educational purposes only." and documents proxy options |
| **Jina Reader** (github.com/jina-ai/reader) | hosted `r.jina.ai` (URL to Markdown) and `s.jina.ai` (search then read); the repository is the open branch | Apache-2.0 | no tagged releases, pushed 2026-12-12; issues 32 / 217 | third party sees every query and URL; the README says pages are fetched with headless Chrome or `curl-impersonate`, and offers a proxy header |

Not evaluated, named so the gap is visible: Tavily and Exa (already compared in ADR 0001, paid), the MediaWiki
and other per-site official APIs (a possible free source for some candidates; a product-stage idea).

## 3. Decision per stage
| Stage | What | Decision | Reason |
|---|---|---|---|
| S4 search | Brave Search API behind `SearchProvider` | **keep (approved)** | the only candidate with an index, an API and terms; cost known |
| S4 | SearXNG | **reject** | an AGPL service to operate, and its results depend on engines that are read without an API: the provenance of every route would rest on something those engines can cut off or forbid |
| S4 | ddgs | **reject** | single maintainer, "educational purposes only", same scraping of engines |
| S4, S5 | Jina Reader, Firecrawl cloud, Crawl4AI cloud | **reject** | a second vendor that sees every query and URL; accounts and prices the owner did not approve; Jina's fetch path impersonates a browser's TLS |
| S5 fetch | our own fetcher (`urllib` first) | **keep, own code** | it is where SSRF checks, `robots.txt`, size and time caps and the honest User-Agent live; the trial shows it reads most pages in half a second (§5) |
| S5 fetch | Crawl4AI as a library | **borrow ideas, reject as a dependency** | permissive and active, but installing it installs two stealth packages, a pinned personal fork of an LLM client and about 30 more dependencies; `robots.txt` is off by default; its output is Markdown, which adds markup inside the text a quote must match; two people hold most commits. Ideas kept: plain HTTP before a browser, a relevance filter on page text, a cache per URL |
| S5 fetch | Firecrawl self-hosted | **reject** | AGPL-3.0 server with several services to run (queue, cache, database, browser) for something a small module does; the license would not bind our code while it runs unmodified as a separate service, but it is an operation we do not need |
| S5, S7 | Browser Use, Stagehand | **reject** | a model call per browser action in a loop is the cost shape `plan.md` §1 removes; Browser Use presents itself as stealth infrastructure and defaults to its cloud; Stagehand is TypeScript first |
| S5 cards | ScrapeGraphAI | **reject** | it is an LLM-per-page extractor behind LangChain; our page card is already one structured call through `ModelClient`; required installs include a free-proxy list and an undetected browser |
| S5 | crawloop, 3tears-scrape, anansi | **reject; not installed** | built for a different job (repeated structured extraction from the same site, where a learned selector pays off; we read a page once as text), each with a stealth or anti-bot core, each with one or two maintainers |
| S5, S7 | generate → execute → verify → refine (AutoScraper, the three above) | **borrow the idea; already in the plan** | S7 is this pattern: the model proposes a quote, code verifies it, S11 repairs under a hard cap. A later use is a per-domain recipe for sites we read often (OpenStax answer keys); product stage, not phase 2 |
| S5 render | headless Chromium `--dump-dom` (current approach) | **keep, own code, with fixes** | read 21 of the 26 HTML pages; the failures are ours to fix (§5.3) |
| S5 render | Playwright | **adopt behind our interface, deferred** | well maintained and permissive; it gives request interception and real timeouts. Not needed if the fetcher's address filter is a local proxy that Chromium is pointed at (§6). Adopt only if PIPE-002's browser tests cannot pass without it |
| S5 extract (quotes) | our own parser (`page_text`) | **keep, own code** | the quote check needs the whole text of the page, menus included; 10 ms per page |
| S5 extract (card) | trafilatura | **adopt behind our interface, conditional (§8 D3)** | the card is written from truncated text; a main-text extractor would spend the truncation on content instead of menus. Not measured: the install was blocked |
| S5 extract | readability-lxml, inscriptis, markitdown | **reject** | six years between two releases; one maintainer and a problem we do not have (table layout); a 0.x converter with a growing backlog whose Markdown output breaks literal quotes |
| S6 dates | htmldate | **decide with trafilatura** | it comes with it; rule 29 needs an observed date |
| S1, S5, S7 PDF | pypdf | **adopt behind our interface (§8 D2)** | 14 of the 135 check pages of r4 and held-out are PDFs; the repo has no PDF parser of its own; pure Python, no required dependencies; read 4 of 4 in the trial |
| S5 PDF | pdfminer.six | **reject for now** | a second PDF parser is a fallback nobody has shown we need |
| S7 quotes | substring check in our code | **keep, own code, with one change (§6)** | no tool does this; the trial shows whitespace alone loses 6 of 35 findable fragments |
| S10, ledger | gates, provenance audits, budget caps | **keep, own code** | they are the product's guarantees |

Where a tool is adopted it sits behind a seam (`PdfText`, `MainText`) with a stateful fake, is imported in one
module, is pinned to an exact version, and goes through `uak decision` (marathon §Security 5: license,
maintenance, `pip-audit`, size). The pipeline must still run, with a clear error or a reduced mode, when the
library is missing.

## 4. What the frameworks do that we still have to write
Reading them was useful as a checklist. Already in `plan.md`: plain HTTP first and a browser only when the text is
short; one-hop expansion of index pages; a cache of pages per run; structured model output. Missing or weaker in
the plan, now proposed in §6: never hand a non-HTML download to the browser; a hard kill on the browser process;
one mechanical retry of an empty browser read at low concurrency; a relevance filter before truncating page text
for the card; a per-URL cache across routes (already listed as a later cost lever in `plan.md` §5).

## 5. Measured trial
Protocol, sample and runner were committed before the first run (`tools-trial/protocol.md`, `sample.json`,
`trial.py`; commits `be1fcdb`, `a3fc60e`). Results: `tools-trial/results.json` (lengths and booleans only; page
texts stay outside the repo). Run on 2026-12-16 from one home connection, one attempt per page.

### 5.1 What ran
| Arm | Ran? | Versions |
|---|---|---|
| R0 · current reader (`check_evidence.py`, unchanged: its own Chrome User-Agent, headless Chromium, `pdf_text.py`) | yes | Python 3.12.4, Playwright's Chromium build 1255, pypdf 6.19.0 |
| R1 · plain HTTP (`urllib`), honest User-Agent, `robots.txt` asked first, then X0 our parser, or P0 pypdf for PDFs | yes | Python 3.12.4, pypdf 6.19.0 (already on the machine) |
| R2 Playwright, R3 Crawl4AI, X1 trafilatura, X2 inscriptis, X3 readability-lxml, X4 markitdown, P1 pdfminer.six | **no** | not installed: the guard hook refused `pip install` ("marathon mode: a new dependency needs uak decision ... and approval"), and it was not worked around |

### 5.2 Results (30 pages)
| Measure | R0 current reader | R1 plain HTTP + own parser / pypdf |
|---|---|---|
| Read (≥ 200 characters, not a block) | **25** | **22** |
| Empty (< 200 characters) | 2 | 3 |
| Blocked | 2 | 1 |
| Not fetched: `robots.txt` disallows it | — (does not ask) | 2 |
| Error (timeout, network, not HTML) | 1 | 2 |
| Median characters of a read page | 10,850 | 10,323 |
| Quote fragments found, literal (of 55) | 29 | 29 |
| Quote fragments found after whitespace normalisation (of 55) | 35 | 35 |
| Pages with at least one fragment found, literal / normalised (of 17) | 12 / 15 | 12 / 15 |
| Seconds per page, median / mean / worst | 2.74 / 8.48 / 120.6 | 0.51 / 1.21 / 20.0 |
| Extraction time | inside the above | 10 ms per HTML page; 0.5–12 s per PDF (pypdf) |

By group (read of n): A not read 0/4 and 1/4 · B zero-then-read 5/5 and 5/5 · C short or script-driven 5/5 and
3/5 · D warned 6/6 and 5/6 · E PDF 4/4 and 4/4 · F control 5/6 and 4/6.

### 5.3 What the numbers say
- **Fetching is not where an outside tool would help.** Of the 5 pages R0 did not read: one is a sign-up page that
  answers 403 (a block; it stays one), one is an access-denied page that `robots.txt` also disallows, one is a CSV
  download that hung the browser for 120 s, one was unreachable from the network that day for both readers, and one
  (a government `.aspx` page) gave the browser 0 characters while plain HTTP read 5,721.
- **A browser is needed for a minority.** Plain HTTP read the same text (median ratio 0.99 on the 21 pages both
  read) on all but 5 of 30: 3 pages came back empty (an exercise app, a certificate page and a writing-practice app, all drawn by scripts) and 2 came
  back thin (a video page, 230 against 6,546 characters; a lab page, 302 against 1,090). That is 5 of 30 in a
  sample that over-represents hard pages. HTTP first with a browser fallback, as `plan.md` already says, is right,
  and five times faster per page.
- **The "0 characters" problem was load, not the pages.** All 5 pages of group B, empty on the first stored
  capture, were read by both readers here one at a time. In the stored logs 22 of 24 first-capture failures were
  read on the one retry; the capture ran 4 browsers at once.
- **Quotes are lost to whitespace, not to the reader.** Both readers found the same fragments. 6 of the 35
  findable fragments fail a literal comparison only because of line breaks and spacing (4 of them in PDFs, 2 on a
  GitHub page). The other 20 of 55 were not on the page in any form: the agent paraphrased. The pipeline's check
  removes the second problem by design and needs a rule for the first (§6).
- **`robots.txt` costs check pages.** 2 of 30 pages are disallowed for a generic bot: a government data portal and
  a Wikipedia `index.php?...diff=` URL (the kind the agent used as proof of a published edit). The current eval
  reader does not ask; the pipeline will.
- **pypdf is enough for these PDFs**: 4 of 4 read, 11 of 12 fragments found after normalisation, 7 literal.

### 5.4 Limits
- Only two arms ran, so the trial says nothing about trafilatura, Playwright or Crawl4AI. It compares our browser
  reader with our plain-HTTP reader.
- 30 pages, one run, one day, one connection; the sample over-represents hard cases, so no rate here estimates the
  rate over all pages. Group sizes of 4–6 cannot separate tools.
- R0 and R1 use different User-Agents (R0 says Chrome; R1 says what it is) and R1 obeys `robots.txt`, so the
  difference between them mixes tool, identity and policy. For the pipeline that mix is the honest comparison.
- Fragments were written by an agent, 20 of 55 are paraphrases; the measure is comparative only.
- A CSV was scored as "not HTML" for R1 by the runner's rule; a text reader would have read it.

To finish the trial the owner runs, in a terminal (a throwaway environment outside the repo; no key, no account):
```
python -m venv $env:TEMP\lt-tools-trial
& $env:TEMP\lt-tools-trial\Scripts\python -m pip install trafilatura inscriptis readability-lxml markitdown playwright pypdf pdfminer.six
& $env:TEMP\lt-tools-trial\Scripts\python -m playwright install chromium
```
and then, from the repo root, `trial.py r1 OUT`, `trial.py r2 OUT` and `trial.py score OUT results.json` with that
interpreter (`protocol.md`). Crawl4AI is left out of that command on purpose: §3 rejects it on its dependencies
whatever it reads.

## 6. Edits (proposed 2026-12-16; approved and applied the same day, D7)
**`plan.md` §3, decision "Self-hosted fetch"** — replace the parenthesis with: plain HTTP first for every page; a
page whose text is under 200 characters is read once more with headless Chromium; a response that is not HTML,
text or PDF is never given to the browser; the browser process is killed at 30 s; at most 2 browser reads at a
time and one mechanical retry of an empty read. Add: PDF text through `pypdf` behind a `PdfText` seam; no
scraping framework (this document).

**`plan.md` §3, S5 row** — `PageDoc` carries `text` (whole page, our parser; the only text quotes are checked
against) and, if D3 is approved, `main_text` (for the card).

**`plan.md` §6, SSRF row** — the address filter is a local forward proxy inside the fetcher, used by `urllib` and
by Chromium (`--proxy-server`, with the loopback bypass removed): it resolves the name once, refuses private,
loopback, link-local and reserved addresses, and connects to the address it checked, so a second DNS answer
cannot change the target. This replaces "a request filter" in the browser, which `--dump-dom` cannot have.
Whether Chromium honours the flags for every request is a test of PIPE-002, not an assumption.

**`tasks.md` PIPE-002** — estimate 6 h → 8 h. Acceptance adds: a non-HTML, non-PDF response is recorded and never
rendered; a browser read that passes 30 s is killed and logged; a sub-request of a rendered page to a private
address is refused; a PDF becomes text through the `PdfText` seam (cap 40 MB) or is dropped with a reason; an
empty browser read is retried once. Tests add: `test_non_html_download_is_not_rendered`,
`test_browser_read_is_killed_at_timeout`, `test_browser_subrequest_to_private_address_is_refused`,
`test_pdf_text_through_seam`, `test_empty_browser_read_retried_once`. Paths add `pipeline/pdf.py`.

**`tasks.md` PIPE-003** — the second acceptance line becomes: the model's quote is matched against the stored page
text after Unicode NFKC and whitespace collapsing on both sides; when it matches, `chequeo.vio` is written by
code as the exact span of the stored text (at most 300 characters), so `vio` is always a literal substring; when
it does not match, the check becomes `autocontenida` and the step is listed in `notas`. A page that `robots.txt`
disallows or that answered 401, 403, 429 or 451 is never a check page. Tests add:
`test_vio_is_copied_from_page_span_not_from_model`, `test_quote_split_by_line_break_still_matches`,
`test_robots_disallowed_page_never_a_check`.

**ADR 0001** — decision 3 keeps "standard library only" with one named exception proposed (`pypdf`, pinned,
behind a seam) and one conditional (`trafilatura`); the alternatives list gains "an existing scraping framework"
with the reasons of §3.

## 7. Effect on the cost estimate
- **USD per route: unchanged** (≈ 0.30 at configuration B). Nothing adopted is paid; own fetch stays at 0.
- Time: 60 pages at the measured medians is about 30 s of fetching with HTTP first, against about 165 s if every
  page went through the browser (sequential; an extrapolation from 30 pages, not a measurement of a route).
- Tokens: a main-text extractor could lower S5 input, but S5 input is 210 thousand tokens, 0.021 USD per route;
  halving it saves about 0.01 USD. The reason to consider trafilatura is the quality of the card, not cost.
- The rejected hosted readers were not priced: their price pages were not read.

## 8. Owner decisions
**Outcome:** the owner approved D1–D7 as recommended on 2026-12-16. Asked "¿Apruebas D1 a D7 como vienen recomendadas?", the owner answered "Sí, las apruebo". The answer was relayed by the coordinating session; it is not a `uak decision` run by the human, and merging this pull request is the owner's own confirmation.

- D1, D4, D5, D6: in force; written into `plan.md` and `tasks.md`.
- D2: `pypdf` is approved as a dependency in the text of PIPE-002 only. This pull request adds no dependency to the
  repo; PIPE-002 pins the exact version and records its `uak decision` (license, maintenance, `pip-audit`).
- D3: **still open.** trafilatura is not adopted. It is adopted only after the owner finishes the trial with the
  command of §5.4 and the threshold below is met; until then the card is written from our parser's text.
- D7: done in this pull request. `.uak/TASKS.md` is not edited here; the backlog copy of PIPE-002 and PIPE-003
  needs its own reviewed pull request after this one merges.

| # | Decision | Recommendation |
|---|---|---|
| D1 | Keep "own fetcher, Brave for search" and adopt no scraping framework | **Yes.** §3 |
| D2 | `pypdf` as the pipeline's first dependency (a `uak decision`: BSD-3-Clause, active, pure Python; `pip-audit` not run here) | **Yes**, pinned, behind `PdfText`, in PIPE-002 |
| D3 | Finish the trial (§5.4 command, about 15 minutes) and decide trafilatura with a threshold fixed now | **Yes.** Adopt trafilatura for card text only if, on the HTML pages of the sample, it keeps at least 90 % of the fragments our parser finds (normalised) and its median text is at least 30 % shorter; otherwise stay with our parser plus a simple relevance filter |
| D4 | Browser fallback stays `--dump-dom` behind the fetcher's filtering proxy; Playwright only if PIPE-002's browser tests cannot pass without it | **Yes** |
| D5 | Quote check on normalised text with `vio` copied from the page by code (a reading of rule 44, no playbook edit) | **Yes.** Without it about one findable quote in six is lost to spacing |
| D6 | Pages disallowed by `robots.txt` cannot be check pages (2 of 30 here, among them Wikipedia diff URLs) | **Confirm.** It is already in `plan.md` §6; the cost is now visible |
| D7 | Apply the edits of §6 to `plan.md`, `tasks.md` and ADR 0001 | after D1–D6; the backlog copy in `.uak/TASKS.md` follows by its own reviewed PR |
