# AI resource-discovery engine for learnything.ai: architecture and costs (as of 2026-12-01)

All prices were fetched on 2026-12-01 from the pages linked inline. Unless marked "modeled", "unverified" or "inference", every number comes from a fetched page. Most fetches went through a summarizing fetcher, so before committing money, re-read the original page for any number that drives a decision.

## 1. LLM pricing and limits: OpenAI (GPT-5/6 families, web_search, deep research, batch/flex, caching, embeddings), with Anthropic and Gemini for comparison

### Takeaway
OpenAI's lineup has moved on. The current tiers are GPT-6.x (Astra/Sol/Terra/Luna) and GPT-5.x, and the cheapest models cost $0.05–0.20 per 1M input tokens. The dedicated deep-research API models are gone: o4-mini-deep-research was shut down on 2026-07-23, and "long research" is now a flagship reasoning model plus `web_search` with `return_token_budget: "unlimited"` and `background: true`. Hosted web search costs $10 per 1k calls at OpenAI and at Anthropic, and $14 per 1k at Gemini after 5k free per month.

### Cited Findings
**OpenAI text models, Standard tier, USD per 1M tokens (input / cached input / output), short context ≤272K** — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- gpt-6.2-astra $8.00 / $0.40 / $40.00; gpt-6.2-sol $2.00 / $0.10 / $10.00; gpt-6-astra $10 / $1 / $50; gpt-6.1-sol $2 / $0.10 / $10; gpt-6.1-terra $1.00 / $0.05 / $5.00; **gpt-6-luna $0.10 / $0.01 / $0.50**; gpt-6-sol $2 / $0.20 / $10. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- gpt-5.6-sol $5 / $0.50 / $30; gpt-5.6-terra $2 / $0.20 / $12; **gpt-5.6-luna $0.20 / $0.02 / $1.20**; gpt-5.5 $5 / $0.50 / $30; gpt-5.4 $2.50 / $0.25 / $15; **gpt-5.4-mini $0.75 / $0.075 / $4.50; gpt-5.4-nano $0.20 / $0.02 / $1.25**; gpt-5.2 $1.75 / $0.175 / $14; gpt-5.1 and gpt-5 $1.25 / $0.125 / $10; **gpt-5-mini $0.25 / $0.025 / $2.00; gpt-5-nano $0.05 / $0.005 / $0.40**. Pro models cost $15–30 input and $120–180 output. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- Long context (>272K) roughly doubles the input price on the models that list a long-context rate. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- Cached input is billed at about 1/10 of the input rate (1/20 on the 6.1/6.2 tiers). The page also lists 30-minute and 12-hour cache-write rates for some flagship models. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)

**Discount tiers** — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- **Batch is exactly 50% off Standard** (e.g., gpt-5-nano $0.025 / $0.20; gpt-6-luna $0.05 / $0.25; gpt-5-mini $0.125 / $1.00).
- **Flex** is also 50% off, but it is "in beta wind-down" and no new models will get it (gpt-6.2-* is missing from the Flex table).
- **Background requests**: eligible requests on gpt-6.2-astra, gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna are 30% below Standard with a 2-hour window and 40% below with an 8-hour window.
- "Priority processing was renamed Fast mode on July 30, 2026." Fast costs about 2× Standard. Ultrafast costs 3–6× Standard.
- Regional/data-residency endpoints add 10% for models released on or after 2026-03-05.

**OpenAI built-in tools** — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- `web_search`, including images: **$10.00 per 1k calls, plus search content tokens billed at the model's input rate**.
- `web_search_preview` on non-reasoning models costs $25 per 1k calls with content tokens free. The preview search models shut down on 2026-07-23. — [OpenAI web search guide](https://developers.openai.com/api/docs/guides/tools-web-search)
- On gpt-4o-mini and gpt-4.1-mini, the non-preview tool bills search content as a fixed 8,000-input-token block per call. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- File search costs $2.50 per 1k calls, plus storage at $0.10/GB-day with 1 GB free. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)

**OpenAI web_search capabilities relevant to resource discovery** — [OpenAI web search guide](https://developers.openai.com/api/docs/guides/tools-web-search)
- `filters.allowed_domains` / `blocked_domains` take up to 100 entries each and include subdomains. This works only with the Responses API `web_search` tool. The guide notes the published TypeScript SDK omits `blocked_domains`.
- `search_context_size`: `low` | `medium` (default) | `high`.
- `include: ["web_search_call.action.sources"]` returns every URL consulted, which is often more than the cited URLs. Citations arrive as `url_citation` annotations and must be shown as clickable links.
- `external_web_access: false` gives cache-only search.
- The web search context window is capped at 128k regardless of the model's window. With `tool_choice: "auto"` the model may skip searching, so use `"required"` to force a search.
- Rate limits are the underlying model's tier limits.

**Deep research via API**
- **o4-mini-deep-research is shut down** (retired 2026-07-23, along with its only snapshot). Its last prices were $2 input, $0.50 cached, $8 output per 1M, with a 200k context. The model page names no successor and points to the "Run longer web research" section of the web search guide. — [OpenAI model page](https://developers.openai.com/api/docs/models/o4-mini-deep-research)
- **o3-deep-research does not appear on the current pricing page (status unverified, probably retired too).** — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- The current equivalent: the `web_search` tool with `return_token_budget: "unlimited"`, paired with a GPT-5+ reasoning model (the example uses `gpt-6.2-astra` with `reasoning: { effort: "xhigh" }`), and `background: true` for asynchronous multi-search runs. The guide warns that `unlimited` "can increase latency and cost". — [OpenAI web search guide](https://developers.openai.com/api/docs/guides/tools-web-search)

**OpenAI embeddings and moderation** — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- **text-embedding-3-small $0.02 per 1M tokens**; text-embedding-3-large $0.13; ada-002 $0.10. No newer embedding model is listed.
- **omni-moderation-latest: Free.**

**Google Gemini (paid tier, per 1M tokens, input / output)** — [Gemini API pricing](https://aistudio.google.com/docs/pricing)
- gemini-4-carbon and gemini-4-argon $4 / $20; gemini-4-neon $3 / $15; gemini-4-hydrogen $1.50 / $7.50 (has a free tier).
- **gemini-3.8-flash: $0.75 / $3.75 through 2026-12-31, then $1.50 / $7.50 from 2027-01-01** (a scheduled price doubling).
- gemini-3.5-flash-lite $0.30 / $2.50; **gemini-3.1-flash-lite $0.25 / $1.50**; gemini-2.5-flash-lite $0.10 / $0.40; gemini-3.1-pro-preview $2 / $12 (≤200k).
- Batch is 50% off.
- **Grounding with Google Search on Gemini 3+: 5,000 free search requests per month (shared across Gemini 3+ models), then $14 per 1,000, capped at 1,500 requests per day.** Grounding is not available on the free tier for Gemini 3+.
- On Gemini 2.5 Flash-Lite, the free tier allows 500 grounded requests per day (shared with Flash). The paid tier gives 1,500 per day free, then $35 per 1,000 grounded prompts.
- All tokens are billed, including thinking tokens and grounding tool instructions.

**Anthropic Claude**
- The web search tool costs **$10 per 1,000 searches, plus standard token costs**. Search results count as input tokens in the current turn and in later turns. Failed searches are not billed. Batch API web searches cost the same as regular ones and are throttled per organization. — [Claude web search tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)
- `max_uses`, `allowed_domains` / `blocked_domains` and `user_location` are supported.
- "Dynamic filtering" (`web_search_20260209`+) runs model-written code to filter results before they enter context, which cuts tokens on search-heavy requests. It is available on Claude 4.6+ models. — [Claude web search tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)

### Inferences
- The cheapest capable OpenAI workers for classification, reranking and JSON extraction are **gpt-5-nano ($0.05/$0.40)** and **gpt-6-luna ($0.10/$0.50)**. Batch or background mode halves them, or takes 30–40% off. A mid tier for syllabus planning: gpt-5-mini ($0.25/$2), gpt-5.4-mini ($0.75/$4.50) or gpt-6.1-terra ($1/$5).
- Flex is being wound down, so do not build on it. Use Batch for offline precomputation of canonical roadmaps, and background mode on eligible models.
- The $200 OpenAI credit can pay for OpenAI tokens and OpenAI `web_search` calls only. Every third-party search API needs its own budget or free tier.

### Gaps
- Claude per-token prices (Haiku/Sonnet/Opus 5.x) were not fetched in this pass. Only the $10/1k web search fee is confirmed.
- No OpenAI successor model named "deep research" was found. Whether o3-deep-research is still callable is unverified.
- The Claude web fetch tool price was not captured.
- Gemini pricing page characters 100,000–108,782 were not read; they may hold extra grounding or Maps detail.

## 2. Search APIs for retrieval: Tavily, Exa, Perplexity, Brave, Serper/SerpAPI, Jina

### Takeaway
Per query, the cheapest options found are **Perplexity Search API in fast mode ($1 per 1k requests, up to 5 queries per request)**, then Exa lite ($4 per 1k) and Brave ($5 per 1k), Tavily (about $5–8 per 1k basic searches) and OpenAI/Claude hosted search ($10 per 1k plus tokens). Stacking the free tiers covers prototyping and early traffic: Tavily 1k credits/month, Exa $10/month, Brave $5/month, Serper 2,500 one-time, Gemini grounding 5k/month and Jina 10M tokens per key.

### Cited Findings
**Tavily** — [Tavily credits docs](https://docs.tavily.com/documentation/api-credits)
- Free: 1,000 credits per month, no card required. Pay-as-you-go: $0.008 per credit.
- Plans: Project 4k credits for $30 ($0.0075/credit); Bootstrap 15k for $100; Startup 38k for $220; Growth 100k for $500 ($0.005/credit).
- Search costs 1 credit (basic) or 2 (advanced). That is **$5–8 per 1k basic searches**, depending on plan.
- Extract costs 1 credit per 5 successful basic extractions. Crawl of 10 pages costs about 3–5 credits. Research costs 4–110 credits (`mini`) or 15–250 credits (`pro`) per request.

**Exa** — [Exa pricing](https://exa.ai/pricing)
- Search (up to 10 results): `lite` $4 per 1k; `auto`/`fast` $7 per 1k. Extra results cost $1 per 1k. AI page summaries cost $1 per 1k pages.
- Deep Search: `deep-lite` / `deep` $12 per 1k; `deep-reasoning` (legacy) $15 per 1k.
- Contents cost $1 per 1k pages per content type. Answer costs $5 per 1k.
- Agent (the closest thing to a "research endpoint"), fixed effort, per request: minimal $0.012, low $0.025, medium $0.10, high $0.50, xhigh $1.00. Metered agent: $0.10 per compute unit plus $0.005 per search call.
- Free: the Starter plan gives $10 in credits per month (about 2,500 lite searches), no card required, plus a one-time $10 onboarding bonus.

**Perplexity** — [Perplexity pricing docs](https://docs.perplexity.ai/getting-started/pricing)
- Search API: **Standard $5.00 per 1k requests; Fast (`search_type: "fast"`) $1.00 per 1k requests.**
- Billing is per successful `POST /search`, and **one request can carry an array of up to 5 queries**. Failed, rate-limited and invalid requests are not billed.
- Sonar, Sonar Pro and Sonar Deep Research token rates were not on that page; they have moved to Agent API / Orchestrator model pages.

**Brave Search API** — [Brave Search API](https://brave.com/search/api/)
- Search plan: **$5 per 1,000 requests, 50 queries per second, $5 in free credits per month.** The header says "Up to $20 in free calls every month", which conflicts with the $5 in the plan sections; the page does not reconcile the two.
- Answers plan: $4 per 1,000 requests plus $5 per 1M tokens, 2 queries per second.
- **Storing results or training on them requires a custom plan** (FAQ answer: "Yes, with a custom plan").

**Serper** — [serper.dev](https://serper.dev/)
- 2,500 free queries, no card required.
- Endpoints: Search, Images, News, Maps, Places, **Videos**, Shopping, **Scholar**, Patents, Autocomplete.
- Price per 1k was not visible in the fetched portion.

**Jina Reader** — [Jina Reader](https://jina.ai/reader/)
- With no key, `r.jina.ai/<url>` is free at 20 requests per minute. A free or paid key gives 500 RPM; Premium gives 5,000 RPM.
- Search (`s.jina.ai`) needs a key and is limited to 100 RPM. Each search costs from 10,000 tokens.
- **Each new key gets 10M free tokens.** Billing is per output token. The per-1M price was not shown on the page. Failed requests cost nothing.

### Inferences
- For discovering educational resources, combine domain-scoped queries with video-specific endpoints. Examples: Serper Videos, Exa restricted to youtube.com, coursera.org or freecodecamp.org, and OpenAI/Claude `allowed_domains`. Neural search (Exa) tends to work better for "best tutorial on X" style queries. **(Unverified: no fetched benchmark compares these APIs on educational content. A 20-topic bake-off is recommended.)**
- Brave's storage clause matters for the reuse strategy. Caching **raw SERP payloads** may breach provider terms unless you are on a custom plan. Storing **your own curated resource records** (URL, title, your quality score, your summary) is the safer pattern. Check each provider's terms before going live.

### Gaps
- Serper and SerpAPI price per 1k: not captured. The Serper page was cut off at 100k characters.
- Jina price per 1M tokens: not shown.
- No independent quality benchmark for finding educational resources was found.

## 3. Resource-specific sources and verification: YouTube, Books, course catalogs, arXiv, Wikipedia, liveness and quality

### Takeaway
On the YouTube Data API, `search.list` is the bottleneck: about 100 searches per day on the default quota. Enrichment calls (`videos.list`, `channels.list`) cost 1 unit each against 10,000 units per day, and `captions.list` costs 50 units. So find candidate videos through a web search API, then use the YouTube API only to verify and enrich them.

### Cited Findings
- YouTube Data API v3 default allocation: "10,000 units per day combined for all other endpoints", plus separate buckets for `search.list` and `videos.insert`. — [YouTube quota cost page](https://developers.google.com/youtube/v3/determine_quota_cost)
- **`search.list`: 1 unit per call, with a separate limit of 100 calls per day.** `videos.list` 1 unit; `channels.list` 1 unit; `playlistItems.list` 1 unit; **`captions.list` 50 units**. `captions.download` was not in the fetched content. — [YouTube quota cost page](https://developers.google.com/youtube/v3/determine_quota_cost) (as summarized by the fetcher; re-check the page)
- Published work that builds a concept graph before recommending a path, all from 2025–2026:
  - KnowLP builds prerequisite and similarity graphs over knowledge concepts for learning-path recommendation. — [arXiv 2506.22303](https://arxiv.org/abs/2506.22303v2)
  - LLM-assisted knowledge-graph construction for higher-education curricula. — [arXiv 2501.12300](https://arxiv.org/abs/2501.12300)
  - KLU4EduRec uses LLMs to interpret resource knowledge inside graph-based educational recommenders. — [IJCAI 2026 proceedings](https://www.ijcai.org/proceedings/2026/0813.pdf)

### Inferences
- **The YouTube search cap shapes the architecture.** Whether the 100/day limit is a separate bucket (fetched page) or the older 100 units out of 10,000 (training knowledge, not re-verified here), the default quota allows only about 100 YouTube searches per day. That is too few for live, per-request YouTube search. The workaround (inference):
  1. Discover video URLs through Serper Videos, Exa, Brave, Perplexity or OpenAI web_search, restricted to youtube.com.
  2. Batch the video IDs into `videos.list` (part=snippet,statistics,contentDetails) at 1 unit per call. **The 50-IDs-per-call batch size is from training knowledge and was not verified.**
  3. Enrich channel authority with `channels.list` (subscriber count).
  4. Ask Google for a quota increase once traffic justifies it.
- Quality signals that can be computed cheaply (inference, unsourced):
  - Views per day since upload; likes/views ratio (public dislike counts were removed years ago, per training knowledge).
  - Channel subscribers; duration that fits the step; recency for fast-moving topics.
  - Caption availability (`contentDetails.caption`, unverified field name) as a proxy for accessibility.
  - Language match (`snippet.defaultAudioLanguage`).
- Liveness check (inference): a HEAD/GET with a timeout, following redirects, and rejecting 404/410 or a "soft 404" (very short body, or a title such as "Page not found"). For YouTube, a video missing from the `videos.list` response is private or deleted. Run checks again periodically on cached canonical roadmaps.

### Gaps
- Google Books API and Open Library quotas, Class Central catalog access, Coursera/Udemy affiliate catalog APIs, and arXiv/Wikipedia API rate limits were **not researched in this pass**. These need a follow-up before committing.
- Whether `captions.download` works on third-party videos was not verified (training knowledge says it generally needs the video owner's authorization, so it is unverified).
- No published "link quality score" methodology was fetched.

## 4. Continuity and no repetition: concept graph first, embeddings dedup, coverage ranking

### Takeaway
The approach backed by the literature and by engineering practice is a two-stage pipeline:
1. An LLM generates a concept or prerequisite graph (the syllabus).
2. Resources are retrieved and mapped per concept, deduplicated by embedding similarity, and ranked by concept coverage and quality.

The three papers in §3 support concept-graph-first sequencing. No open-source end-to-end "roadmap with verified resources" system was found in this pass.

### Cited Findings
- KnowLP generates knowledge-structure graphs (prerequisite plus similarity) from concept names and uses reinforcement learning to avoid blocked paths. — [arXiv 2506.22303](https://arxiv.org/html/2506.22303v2)
- LLMs help experts extract fine-grained topics from lecture material to build curriculum knowledge graphs, evaluated with expert feedback (EDUCON 2025). — [arXiv 2501.12300](https://arxiv.org/abs/2501.12300)
- KLU4EduRec segments learning paths by detecting "learning pattern drift" and prompts LLMs to infer learner patterns per segment. — [IJCAI 2026](https://www.ijcai.org/proceedings/2026/0813.pdf)
- Embedding cost for dedup is negligible: text-embedding-3-small costs $0.02 per 1M tokens. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)

### Inferences
Suggested pipeline (inference, not from a source):
1. **Syllabus**: one structured-output call on gpt-5-mini or gpt-5.4-mini returns 10–20 concepts. Each concept gets prerequisites, learning objectives, key terms, level and an estimated number of hours.
2. **Per-concept retrieval**: 2–3 queries per concept, built from the key terms, the language and the resource type (video, article, book, course), using domain filters.
3. **Embed** candidate title, description and (when available) a short transcript snippet. **Dedup** with a cosine threshold (e.g., > 0.9 means duplicate) across the whole roadmap, not only within a step, to avoid repetition between steps.
4. **Assign** each resource to the single concept whose objectives it best covers: a nano-model judge or embedding similarity against the objectives.
5. **Rank** by quality signals (§3) and budget (free first when budget = 0), then pick 1–3 per step.
6. **Continuity check**: a final cheap pass confirms every step's prerequisites are covered by earlier steps.

Transcript-based dedup is more accurate but needs transcripts, and the official captions endpoint is expensive (50 units) and possibly owner-only. Descriptions plus titles are the cheap default.

### Gaps
- No open-source GitHub project doing end-to-end LLM roadmaps with verified resources was identified in this pass.
- Knowledge-tracing literature (e.g., BKT/DKT) was not fetched.

## 5. Cost through reuse, and how far 200 USD goes: (a) deep-research style vs (b) cheap pipeline plus cache

### Takeaway
**Modeled, not measured.** Under the stated assumptions:
- **(a)**, the deep-research style (flagship reasoning model plus unlimited web_search), costs about **$1.70–$5.60+ per roadmap**, which is **about 35–120 roadmaps for $200** with no cache.
- **(b)**, the cheap pipeline with search paid through OpenAI `web_search`, costs about **$0.40–$0.45 per roadmap**, which is **about 450–500 roadmaps**.
- **(b) with search on third-party free tiers** costs about **$0.02–$0.05 of OpenAI credit per roadmap**. The bottleneck then becomes free-tier search volume (about 200 roadmaps per month in total) rather than the $200.
- A canonical-roadmap cache with an 80% hit rate multiplies all of these by about 4–5×.

### Cited Findings
The unit prices used below:
- OpenAI tokens and web_search at $10 per 1k calls, plus content tokens at model rates. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- Tavily, Exa, Perplexity and Brave prices and free tiers as listed in §2. — [Tavily](https://docs.tavily.com/documentation/api-credits), [Exa](https://exa.ai/pricing), [Perplexity](https://docs.perplexity.ai/getting-started/pricing), [Brave](https://brave.com/search/api/)
- Background mode is 30–40% off on gpt-6.2-astra, gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna. Batch is 50% off. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)

### Inferences
**Assumptions (modeled; calibrate with 3 pilot runs by reading `usage` in the responses):** a roadmap has 12 steps and 3 searches per step, so 36 searches. Each step has about 20 candidates of about 150 tokens of metadata each.

**Design (b): cheap model, search API and cache**

| Item | Calculation | Cost |
|---|---|---|
| Syllabus (gpt-5-mini) | 2k in × $0.25/M + 4k out (including reasoning) × $2/M | ≈ $0.0085 |
| Rerank and select, 12 steps (gpt-5-nano) | per step 3k in × $0.05/M + 1k out × $0.40/M ≈ $0.00055 | ≈ $0.007 |
| (Same rerank on gpt-5-mini instead) | per step ≈ $0.00275 | ≈ $0.033 |
| Embeddings | about 90k tokens × $0.02/M | ≈ $0.002 |
| YouTube `videos.list` enrichment | free quota | $0 |
| **LLM subtotal** | | **≈ $0.02–0.045** |

Search cost for 36 queries per roadmap, by provider:

| Provider | Calculation | Cost per roadmap |
|---|---|---|
| Free tiers | | $0 |
| Perplexity fast | 8 requests × $1/1k (5 queries per request) | ≈ $0.008 |
| Exa lite | 36 × $4/1k | $0.14 |
| Brave | 36 × $5/1k | $0.18 |
| Tavily basic | 36 credits × $0.008 | $0.29 |
| OpenAI web_search | 36 × $10/1k = $0.36, plus about 5k content tokens per call × 36 = 180k tokens (≈ $0.009 on nano, ≈ $0.045 on mini) | ≈ $0.37–0.41 |

- **(b) paid entirely from the OpenAI credit (OpenAI web_search): about $0.40–0.45 per roadmap, so about 440–500 roadmaps for $200.**
- **(b) with third-party search on free tiers: about $0.02–0.05 of OpenAI credit per roadmap, so about 4,000–10,000 roadmaps of LLM budget.** Search volume becomes the limit. At 36 searches per roadmap, the free tiers support about:
  - Tavily 1k/month: about 28 roadmaps per month.
  - Exa about 2.5k lite/month: about 70 per month.
  - Brave $5/month (about 1k): about 28 per month.
  - Serper 2.5k one-time: about 70 once.
  - Gemini grounding 5k/month: about 140 per month, but grounding is billed only alongside Gemini tokens, which the OpenAI credit cannot pay.
  - Total: roughly 200 roadmaps per month. Cutting to 2 searches per step raises this by about 1.5×.

**Design (a): deep-research style**

The deep-research models are retired, so (a) is now gpt-6.2-astra with `web_search` (`return_token_budget: "unlimited"`), `reasoning.effort: "xhigh"` and `background: true`. Assume 40 searches, about 400k content tokens read in total, and about 50k reasoning-plus-output tokens.

| Version | Search calls | Content tokens | Reasoning and output | Total |
|---|---|---|---|---|
| gpt-6.2-astra | 40 × $0.01 = $0.40 | 400k × $8/M = $3.20 | 50k × $40/M = $2.00 | **≈ $5.60** |
| gpt-6.2-astra, 8-hour background (40% off tokens, assumed not to apply to tool fees) | $0.40 | | | **≈ $3.50** |
| gpt-6.2-sol ($2/$10) | $0.40 | $0.80 | $0.50 | **≈ $1.70** |

- Agentic runs can re-read search content across turns. Cached input ($0.40/M on astra) cushions this, but real token counts could be 2–3× higher. **Range: about $1.70 to $10+ per roadmap, so about 20–120 roadmaps for $200.**
- Design (a) also gives the least control over dedup, liveness and quality scoring, because the model decides what to search and what to cite.

**Effect of a canonical-roadmap cache** (hit rate h). On a hit, an existing canonical roadmap is personalized (language, budget, level) with gpt-5-mini: about 5k in and 2k out, so about $0.005.

| Design | h = 0 | h = 50% | h = 80% |
|---|---|---|---|
| (b) OpenAI-only, $0.42 per miss | ≈ 476 roadmaps | ≈ 940 | ≈ 2,270 |
| (a) astra, $5.60 per miss | ≈ 36 | ≈ 71 | ≈ 178 |

**Reuse design (inference):**
- Embed every request (topic + level + goal) with text-embedding-3-small. Match it against existing canonical roadmaps at a cosine threshold. On a hit, run only the personalization layer: language filter, budget filter (free vs. paid resources), dropping steps the user already knows.
- Precompute canonical roadmaps for the top N topics offline with the **Batch API (50% off)**.
- Cache curated resource records, re-run liveness checks weekly, and do not store raw SERPs (§2).

### Gaps
- All per-roadmap figures are **modeled**. No real `usage` data was collected. Token counts for agentic web search runs especially are uncertain.
- No published cache hit rates for learning-topic queries were found.

## 6. Orchestration, durability and observability; safety and moderation

### Takeaway
OpenAI's moderation endpoint (`omni-moderation-latest`) is **free**. For a small team, plain code plus a job queue is likely enough; heavy agent frameworks are optional. That orchestration recommendation is an unsourced inference, because framework, Temporal/Inngest/BullMQ and Langfuse pricing and docs were not fetched in this pass. Fetched web pages are the main prompt-injection surface. Domain allow-lists from OpenAI and Claude reduce the exposure, and treating fetched text as data only (never instructions) is the core mitigation.

### Cited Findings
- `omni-moderation-latest` is listed as Free. — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- OpenAI `web_search` supports `allowed_domains` / `blocked_domains` (up to 100 each), and `background: true` for long asynchronous runs whose final response is fetched later. — [OpenAI web search guide](https://developers.openai.com/api/docs/guides/tools-web-search)
- Claude web search supports domain allow/block lists and `max_uses`. Dynamic filtering runs model-written code over results before they reach context. — [Claude web search tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)

### Inferences
These are unsourced recommendations to be validated:
- **Orchestration**:
  - The pipeline in §4 is a fixed DAG (syllabus → per-step retrieval in parallel → dedup → rank → verify), not an open-ended agent. Plain TypeScript or Python with the official OpenAI SDK and Structured Outputs covers it.
  - LangGraph or LangChain add abstraction and lock-in with little benefit at this size. The OpenAI Agents SDK or Vercel AI SDK are lightweight if a chat UI is wanted.
  - For durability of jobs lasting 30–120 s, a queue with retries and per-step checkpoints is enough: BullMQ on Redis, or Inngest or Trigger.dev step functions. Temporal is heavier to operate. OpenAI `background: true` already makes the single long call durable for design (a).
- **Observability**: log each step's model, tokens, cost, query and accepted/rejected URLs. Langfuse, which is open source and self-hostable (unverified for the 2026 terms), or a simple cost table in Postgres is enough to tune.
- **Safety**:
  1. Run the free moderation endpoint on the user's topic before spending any tokens.
  2. Keep a denylist of harmful topic categories (weapons, self-harm, etc.) with a refusal UX.
  3. Moderate fetched resource titles and descriptions too.
  4. Never pass raw page text to a model that has tools. Extract only structured fields (title, description, duration), delimit them as untrusted data, and validate model output against a schema plus a URL allow-list. Final links must come from the retrieved candidate set, never be generated by the model, so that hallucinated URLs and links injected by a malicious page are blocked.

### Gaps
- LangChain, LangGraph, LlamaIndex, OpenAI Agents SDK and Vercel AI SDK: no 2026 docs fetched.
- Temporal, Inngest and BullMQ pricing and limits: not fetched.
- Langfuse 2026 pricing and free tier: not fetched.
- OpenAI moderation categories and rate limits: not fetched; only "Free" is confirmed.
- No published incident data on prompt injection through search results in learning products was found.
