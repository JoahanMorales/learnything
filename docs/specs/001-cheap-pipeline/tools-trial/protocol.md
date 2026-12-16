# Tools trial · protocol (fixed 2026-12-16, before any run)

Part of `../tools-evaluation.md`. This file and `sample.json` are committed before the first trial run; the results
are added in a later commit, so the history shows the order.

## Question
Do existing open tools read more of our check pages, or keep more of the text a route quotes, than the reader we
already have (`evals/tools/check_evidence.py`)? Fetching (getting the page) and extraction (HTML or PDF to text) are
measured separately, because the pipeline can adopt one without the other.

## Sample (`sample.json`, 30 URLs)
All URLs come from the evidence plan of the committed routes in `evals/runs/r4/` and `evals/runs/heldout/`
(`check_evidence.py urls`): check pages first, and resource pages only for the hard cases that no check page covers.
The stored capture made for the judges on 2026-12-04/05 was looked at to build the groups; no candidate tool had
been run on any of these pages when the sample was fixed.

| Group | n | Rule |
|---|---|---|
| A · not read | 4 | every page the stored captures left as `no leída` after the retry (sign-up page with HTTP 403, a CSV download that timed out, an access-denied page, a page with 0 characters) |
| B · 0 characters, then read | 5 | pages with 0 characters on the first stored capture and read on the retry; first of each host in the retry log, hosts not used elsewhere |
| C · short or script-driven | 5 | check pages with under 1,500 stored characters, one per host |
| D · warned or HTTP not 200 | 6 | check pages stored as read with a warning word (`captcha`, `just a moment`, `404`) or whose plain request was not 200 |
| E · PDF | 4 | PDF check pages with quoted fragments; first 4 distinct hosts by sha1 of the URL |
| F · control | 6 | ordinary check pages (read, no warning, HTTP 200, at least 2 quoted fragments); first 6 distinct hosts by sha1 of the URL |

**Quote fragments.** For each check page, the text between « » in `chequeo.vio` of the steps that cite it, 12
characters or more. The agent wrote `vio` by hand, so some fragments are paraphrases that no reader can find; the
measure is comparative (same fragments for every tool), not an absolute accuracy. 17 of the 30 pages have fragments
(55 fragments).

## What runs
Readers (network), one attempt per URL each, sequential, at least 2 s between requests to one host:
- **R0 · current reader**: `check_evidence.py` as it is (its own User-Agent, headless Chromium `--dump-dom`, PDFs
  through `pdf_text.py`), imported and not modified.
- **R1 · plain HTTP**: standard-library `urllib`, 20 s timeout, 5 MB cap for HTML and 40 MB for PDF.
- **R2 · Playwright** (Python, bundled Chromium, headless, default settings, fresh context per page, no cookies):
  `load`, then up to 10 s for the network to go idle; the rendered HTML and the browser's `innerText` are kept.
- **R3 · Crawl4AI** with `enable_stealth=False` (its default) and `check_robots_txt=True`, only if it installs
  cleanly in the throwaway environment; otherwise it is reported as not run.

Extractors (offline, each applied to the same HTML from R1 and from R2):
- **X0** `check_evidence.page_text` (our standard-library parser), **X1** `trafilatura.extract` (default) and
  **X1r** (`favor_recall=True`), **X2** `inscriptis.get_text`, **X3** `readability-lxml` (then X0 on its output),
  **X4** `markitdown` (HTML to Markdown), **X5** the browser's `innerText` (R2 only).
- PDFs (bytes from R1): **P0** `pypdf` (what `pdf_text.py` already uses when installed), **P1** `pdfminer.six`.

Rules of the trial:
- R1, R2 and R3 send an honest User-Agent, `learnything-trial/0.1 (one-off evaluation of page readers; respects
  robots.txt)`, and ask `robots.txt` first; a disallowed page is recorded as `robots` and not fetched. R0 is the
  existing tool unchanged (it does not read `robots.txt`).
- No stealth mode, no proxy, no CAPTCHA handling, no cookies, no sign-in, no clicks. A block stays a block: it is
  recorded and never retried another way.
- No paid API, no account, no key. Tiny single-maintainer packages are not installed.
- Installs go to a virtual environment in the session's scratch folder, outside the repo; exact versions are
  recorded in the results. Page texts stay outside the repo; the results hold lengths and booleans only.

## Metrics (per reader × extractor)
- **read**: at least 200 characters of text and not a block (the threshold of `check_evidence.py`);
  **empty**: under 200 characters; **blocked**: HTTP 401, 403, 429 or 451 with under 1,000 characters of text, or a
  text under 1,000 characters containing one of `check_evidence.BLOCKED`; **robots**; **error** (timeout, network).
- **characters** of text (median over read pages).
- **fragments found, literal**: the fragment is a substring of the text exactly as extracted. This is the check
  PIPE-003 will run. **Fragments found, normalised**: the same after Unicode NFKC and collapsing whitespace on both
  sides (says how much is lost to spacing and markup alone).
- **seconds per page** for readers (wall clock, including the robots request on first contact with a host) and
  milliseconds per page for extractors.

## Limits known before running
One run on one day from one residential connection; 30 pages chosen to over-represent hard cases, so the rates do
not estimate the rate on all pages; fragments written by an agent; R0 uses a different User-Agent from R1–R3, so a
difference between them mixes tool and identity.
