# Competitive landscape: AI-generated personalized learning roadmaps with curated real resources (as of Dec 2026)

Research date: 2026-12-01. Notes in English; the final report will be in Spanish. Self-reported vendor numbers are labelled "(self-reported)". Older information is labelled with its date.

Framing for the writer: competitors split into 5 groups by **how they handle resources**:
1. **Closed catalogs** (only recommend their own content): Coursera Coach, Udemy AI paths, Khanmigo/Khan Academy, Duolingo. Duolingo is the gamification benchmark, not a subject competitor.
2. **General AI tutors** that don't attach a curated resource list: ChatGPT Study Mode, Gemini Guided Learning, Perplexity Learn Mode.
3. **Generators that write their own course content**: Oboe and Wondering for learners. Coursebox, Mindsmith, Coursezy and Mini Course Generator are tools for course *creators*, not learners.
4. **Curators of real third-party resources**, the closest to the planned product: Pathio, Curriculum Society, studymap.ai (acquired), the roadmap.sh AI Tutor, and small YouTube-path tools (Study Path Agent, LearnPath, SkillSeeker, "Cursos en Video", Path AI).
5. **Upload-only tools** (they work only on material you give them): NotebookLM, Google Learn Your Way, Mindgrasp, Recall, Atlas, and syllabus-photo planner apps.

## 1. Which products already generate personalized learning paths with AI, and do they attach real third-party resources?

### Takeaway
Many products generate AI learning paths, but almost none combine all three of these: (a) open-web curation of real resources (videos + books + articles + courses), (b) learner-side personalization (language, format, budget, pace), and (c) gamified follow-through. The closest are small 2024-2026 startups (Pathio, Curriculum Society, studymap.ai) and roadmap.sh's AI Tutor. The best-funded "learn anything" player, Oboe ($16M Series A, a16z, Dec 2025), **generates its own content** rather than curating third-party resources. No product named exactly "learnything" was found.

### Cited Findings
**Name check**
- A search found no product or company named exactly "learnything". Similar names exist: **LearnAnything.now** (Product Hunt; AI personalized learning path delivered as bite-size SMS lessons) and **LearnAnythingAI** (turns YouTube tutorials into interactive lessons and quizzes) — [Product Hunt: learnanything now](https://www.producthunt.com/posts/learnanything-now); [Peerlist: LearnAnythingAI](https://peerlist.io/aravind19/project/learnanythingai). There is also a Product Hunt "Learn Anything" open-source agent skill that builds a local study app — [Product Hunt](https://www.producthunt.com/products/agent-skills-learn-anything). This is a potential brand/SEO collision.

**Group 4: curators of real resources (closest competitors)**
- **roadmap.sh AI Tutor / AI roadmap generator.** The changelog says an AI tutor "to help you learn anything" was introduced in April 2025, and community-made courses were added in May 2025. Later entries describe an AI Learning Plan Generator and prompt-to-roadmap in the editor — [roadmap.sh changelog](https://roadmap.sh/changelog). The AI page offers four output types (Roadmap, Course, Guide, Quiz) and a "Roadmaps from the community" / "Browse community" section — [roadmap.sh/ai](https://roadmap.sh/ai). The page does not say whether generated output attaches external links or videos (unverified).
- **Pathio** (Pathio, Inc., © 2026). Builds "video learning paths" from any topic, sequences videos so "each builds on the last", says its AI "handpicks the best videos on the web", and adds an AI tutor beside each video. It shows "popular paths". It claims 12,400+ paths generated and 340+ topics (self-reported). Languages, gamification and prices are not stated on the homepage — [pathio.ai](https://www.pathio.ai/).
- **Curriculum Society** (Product Hunt, about 8 months before capture, so roughly 2026). Builds a 12–24 week curriculum using "real books, verified videos, and articles", with progress tracking, AI feedback on writing, a certificate, and a free first curriculum. It does not explain how resources are verified. Traction is minimal (0 reviews, 4 followers) — [Product Hunt](https://www.producthunt.com/p/curriculum-society).
- **studymap.ai** (Product Hunt launch 2024: 151 upvotes, #9 of the day). Generates courses on any subject and can use YouTube videos or websites as "input resources". Each lesson links to external, non-AI-generated sources. The maker admitted accuracy checks were not implemented and content is mostly limited to model knowledge. The product has since been **acquired** — [Product Hunt](https://www.producthunt.com/products/studymap-ai?launch=studymap-ai).
- **Small YouTube-path tools (2025–2026):**
  - **Study Path Agent:** curriculum with chapters, a dependency graph and YouTube picks, plus YouTube playlist export — [studypathagent.com](https://www.studypathagent.com/about).
  - **LearnPath:** AI-curated YouTube paths with quizzes and spaced repetition — [learnwithpath.com](https://learnwithpath.com/features).
  - **SkillSeeker:** free curated YouTube paths, mainly for AI tools — [skill-seeker.com](https://www.skill-seeker.com/).
  - **"Cursos en Video":** a solo-built, Spanish-named tool that orders existing YouTube videos by prerequisite and adds time estimates — [DEV Community](https://dev.to/lanba_a7241f798242396b44f/i-built-an-ai-that-turns-any-topic-into-a-structured-youtube-course-3-real-lessons-from-shipping-3jko).
  - **Path AI:** a solo Gemini project that links each topic to a YouTube *search* — [DEV Community](https://dev.to/shabbir_hr/i-built-a-free-ai-learning-roadmap-generator-in-3-weeks-45mi).
- **Other Product Hunt AI curriculum generators** (traction and resource policy not verified):
  - **AICurriculums:** 25 free credits — [PH](https://www.producthunt.com/products/aicurriculums).
  - **CurioVerse** — [hunted.space](https://hunted.space/product/curioverse).
  - **Strive:** questionnaire, then modules, lessons and quizzes — [PH](https://www.producthunt.com/p/strive-10/strive-13).
  - **Coursezy:** courses "with quizzes and video suggestions" — [PH](https://www.producthunt.com/products/coursezy?launch=coursezy).
  - **Unfold** — [PH](https://www.producthunt.com/products/unfold-6).
  - **notclass:** YouTube videos to courses — [hunted.space](https://hunted.space/product/notclass-3).
  - **MagicPath AI:** for creators turning *their own* YouTube channel into a course — [PH](https://www.producthunt.com/products/magicpath-ai).
  - **Show HN: LearnOS:** "open-source, AI-native Coursera you run locally" — [hn.svelte.dev](https://hn.svelte.dev/item/49182432).
- **Open-source clones** show this is easy to prototype: Gemini + YouTube/Drive/Notion — [GitHub](https://github.com/Pradeep-vishwakarma23/MCP--Learning-Path-Generator_streamlit-app); FastAPI/React + YouTube Data API with weekly paths — [GitHub](https://github.com/alibhatti02/Learning-Path-Generator-Group-Project).

**Group 3: generators that write their own content**
- **Oboe.** The user states a learning goal and the AI "create[s] a course" with chapters, inline quizzes, flashcards and an adaptive audio podcast. Its focus is STEM. The article does not say whether it uses YouTube or articles; it only says the company "worked on sourcing the best material" — [TechCrunch, Dec 10 2025](https://techcrunch.com/?p=3074607).
- **Wondering** (YC, listed as S2026). An AI platform that generates personalized structured courses on many subjects. Founders: Cheng-Wei Hu and Angelica Kosasih — [YC](https://www.ycombinator.com/companies/wondering). Dealroom lists a $125k seed (thin source) — [Dealroom](https://app.dealroom.co/companies/wondering).
- **Creator-side course generators** (B2B authoring, not learner roadmaps):
  - **Coursebox:** free-forever plan plus Creator/Plus/Pro/Business tiers — [coursebox.ai/pricing](https://www.coursebox.ai/pricing.md); Capterra lists a $40/month start — [Capterra](https://www.capterra.com/p/276074/Coursebox/pricing/).
  - **Mindsmith:** free plan with 1 shared lesson and 5 premium generations; $29 start per SoftwareSuggest — [Capterra](https://www.capterra.com/p/10019493/MindSmith/); [SoftwareSuggest](https://www.softwaresuggest.com/mindsmith/pricing).
  - **Mini Course Generator:** YouTube/PDF to course — [blog](https://minicoursegenerator.com/blog/turn-youtube-videos-into-courses-with-ai/).
- **YC learning startups (mostly K-12 / own-material, not open-web curation):**
  - **Bloomy:** adaptive K-12 — [YC](https://www.ycombinator.com/companies/bloomy).
  - **Alice:** W2025, course materials to personalized exam prep — [YC](https://www.ycombinator.com/companies/alice).
  - **YouLearn:** college tutor from your materials — [YC](https://www.ycombinator.com/companies/youlearn).
  - **Tegore:** K-12 curricula — [YC](https://www.ycombinator.com/companies/tegore).
  - **StudyDojo** — [YC launch](https://www.ycombinator.com/launches/MG4-studydojo-ai-tutors-for-students).
  - Directory: [YC AI-Enhanced Learning](https://www.ycombinator.com/companies/industry/AI-Enhanced%20Learning).

**Group 1: closed catalogs**
- **Coursera Coach.** An AI tutor grounded in course material (beta April 2023). An April 2025 update added guidance toward 60 in-demand roles. A Nov 2025 post says it is integrated into 97% of courses and available in 26 languages. As of June 2025 it had exchanged 34M+ messages with 2.4M+ learners. It is included in most paid subscriptions. Path Builder (curated role-based paths) is aimed at institutional admins, not individual learners — [Coursera blog](https://blog.coursera.org/coursera-coach-providing-essential-learner-support); [Coursera blog: from catalog to compass](https://blog.coursera.org/from-catalog-to-compass); [coursera.org/explore/coach](https://www.coursera.org/explore/coach). Recommendations come only from the Coursera catalog.
- **Udemy.** The AI Assistant summarizes and explains content. "Skills Mapping and AI-powered learning paths" can be created only by admins (Udemy Business, **Enterprise plan only**; the Team plan excludes them). They are built from the Udemy Business catalog — [Udemy Business help](https://business-support.udemy.com/hc/articles/26247590042647); [Udemy community announcement](https://community.udemy.com/en/discussion/158463/announcement-the-ai-assistant-and-skills-mapping-and-ai-powered-learning-paths-are-live).
- **Khan Academy / Khanmigo.** $4/month for individual learners; the content library stays free. It "never gives you the answer" — [khanmigo.ai/learners](https://khanmigo.ai/learners). In Jan 2025 Khan decided to rebuild Khan Academy and Khanmigo "from the ground up" (pilot with about 5,100 students in 2025–26) — [Khan Academy blog](https://blog.khanacademy.org/?p=21419). Recommendations come only from Khan content.
- **Duolingo (gamification benchmark).**
  - Q3 2025: 50.5M DAU (+36% YoY), 135.3M MAU, 11.5M paid subscribers — [SEC 8-K Q3 2025 shareholder letter](https://www.sec.gov/Archives/edgar/data/1562088/000162828025049514/q3fy25duolingo9-30x25share.htm).
  - About 12.2M paid subscribers at Dec 31 2025 — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1562088/000162828026012494/duol-20251231.htm).
  - Expansion beyond languages: math, music (piano; acquired NextBeat's team in 2025) and chess. Duolingo says chess is its fastest-growing subject, at about 7M daily users less than a year after launch (secondary source) — [Global Brands Magazine](https://www.globalbrandsmagazine.com/duolingo-beyond-languages/); [Duolingo blog](https://blog.duolingo.com/product-highlights/).
  - All content is first-party, with no external resources and no "learn anything" input.

**Group 2: general AI tutors (no curated resource attachment)**
- **ChatGPT Study Mode.** Launched July 29 2025 for Free, Plus, Pro and Team. Socratic questions, chunked content, quizzes, toggled from "Study and learn". The initial version is built on custom system instructions. OpenAI said it planned goal setting and progress tracking across chats — [OpenAI](https://openai.com/index/chatgpt-study-mode/); [TechCrunch](https://techcrunch.com/2025/07/29/openai-launches-study-mode-in-chatgpt).
- **Google:**
  - **Gemini Guided Learning** (2025) can "lay out a study plan for a topic" before walking through each step — [Google blog](https://blog.google/products/gemini/guided-learning-google-gemini/).
  - **NotebookLM** has a Learning Guide chat setting (Sept 2025), plus flashcards, quizzes and study guides generated from *your uploaded sources* — [Google blog](https://blog.google/technology/google-labs/notebooklm-student-features/?via=getnews.me).
  - **Learn Your Way** is a Google Research / Labs experiment (Sept 16 2025) on LearnLM that turns textbook material into mind maps, audio lessons and quizzes adapted to grade level and interests. In Google's study, users scored 11 percentage points higher on long-term recall than with a standard digital reader — [Google blog](https://blog.google/outreach-initiatives/education/learn-your-way/).
- **Perplexity.** Comet was opened to students worldwide on Sept 3 2025 with a Study Mode, flashcards and an ad blocker — [LatestLY](https://www.latestly.com/socially/technology/perplexity-comet-browser-now-available-for-all-students-worldwide-comes-with-dedicated-study-mode-to-focus-on-exam-preparations-7093133.html). The help center now calls it "Learn Mode": step-by-step explanations, inline flashcards and quizzes. Sources conflict on availability: one line says it is "only available via the toggle to verified students", another says it will be available to all verified student accounts — [Perplexity help center](https://www.perplexity.ai/help-center/en/articles/12120542-what-is-learn-mode). Perplexity does cite real web sources by design, but it is not a roadmap product.
- **Claude Learning Mode** (April 2025) is mentioned as a comparable feature in coverage of ChatGPT Study Mode — [TechCrunch](https://techcrunch.com/2025/07/29/openai-launches-study-mode-in-chatgpt).

**Group 5: upload-only tools / syllabus apps**
- **Mindgrasp:** turns PDFs, articles and YouTube videos *you provide* into notes, summaries, flashcards and quizzes. App Store EUR pricing: Scholar €14.99/month — [App Store](https://apps.apple.com/app/id1638182014); [fast.io review 2026](https://fast.io/resources/mindgrasp-ai-review-2026/).
- **Recall:** a knowledge base and YouTube summarizer. Free tier with limited AI summaries — [recall.it](https://www.recall.it/mindgrasp-alternatives).
- **Atlas:** several unrelated apps share the name — [Capterra](https://www.capterra.com/p/10038702/Atlas-AI/).
- **Syllabus-photo apps** (2025–2026) mostly extract deadlines or schedules, not resource roadmaps:
  - **Ahead - AI Student Planner:** photo or PDF syllabus to a 7-day study plan, $9.99/month — [App Store](https://apps.apple.com/us/app/id6756762430).
  - **Sylly:** extracts assignments and exams — [App Store](https://apps.apple.com/us/app/id6759631749).
  - **ProPlan Scholar:** extracts courses, class times and due dates — [App Store](https://apps.apple.com/au/app/id6777539187).
  - **Syllabot:** deadlines and reminders — [App Store](https://apps.apple.com/us/app/syllabot/id6758374658).

**Class Central**
- Its AI subject hub offers picks from the Class Central catalog, plus personalized recommendations and reminders for tracked subjects. It is an aggregator of real courses, but no AI roadmap generator was found — [Class Central](https://www.ClassCentral.com/subject/ai?page=2). A third-party listing mentions a "Class Central AI" tool; this is unverified — [everydev.ai](https://www.everydev.ai/tools/class-central-ai).

### Inferences
- The "AI course generator" category is crowded and cheap to clone (many solo or open-source projects). The defensible part is not generation but **resource curation quality + verification + follow-through + network effects (community library)**.
- Big platforms (Coursera, Udemy, Khan, Duolingo) are structurally barred from recommending competitors' content. General assistants (ChatGPT, Gemini, Perplexity) could add curated-resource roadmaps at any time. That is the main platform risk; ChatGPT already announced plans for goal setting and progress tracking.
- Oboe is the best-funded direct "learn anything" competitor, but it bets on self-generated content. A "real curated resources" positioning differentiates from it.

### Gaps
- Not researched or no verified info found for: **Google Learn About** (a separate product from Learn Your Way), **Brilliant** (AI features or funding), **Learney**, **Edcafe**, **Heyday**, **Synthesis**, **Lectful**, **Ivy**, **Glasp**, **Tutor AI**, **Learnly**. Fluently (YC, AI English coach, $2M seed June 2024 — [TechCrunch](https://techcrunch.com/2024/06/28/yc-alum-fluentlys-ai-powered-english-coach-attracts-2m-seed-round)) is language-only and out of category.
- Whether roadmap.sh AI outputs attach real external links/videos was not confirmed.
- No systematic sweep of Crunchbase or a16z lists was done. Only funding found via press is reported.

## 2. Per-competitor details: resources, deduplication/continuity, languages, pricing, traction

### Takeaway
Pricing clusters at free tier + about $10–$40/month. Language support for third-party resources is almost never stated (Oboe is English-only; Coursera Coach works in 26 languages but only on Coursera content). Traction numbers for the closest competitors are small or self-reported. Oboe and roadmap.sh are the only ones with meaningful scale signals.

### Cited Findings
- **Oboe**
  - Founders: Nir Zicherman and Michael Mignano (Anchor co-founders, ex-Spotify).
  - Funding: $16M Series A led by a16z on Dec 10 2025 (with Eniac, Haystack, Offline, Factorial, and angels incl. Garry Tan and Adam D'Angelo), after a $4M seed in 2024. Officially launched Sept 2025.
  - Users: the article gives no user numbers.
  - Languages and platform: English only; localization planned. Web only; mobile planned.
  - Pricing after the Series A: free unlimited course generation; $15/month ($144/year) for more chapters; $40/month ($384/year) Pro with unlimited chapters and export — [TechCrunch](https://techcrunch.com/?p=3074607).
  - **Pricing conflict:** earlier coverage gave 5 free courses, Plus $15 for 30 courses and Pro $40 for 100 courses — [EdTech Innovation Hub](https://www.edtechinnovationhub.com/news/oboe-rolls-out-major-platform-update-alongside-16-million-series-a); AutomateEd says "five free courses per month" — [AutomateEd](https://automateed.com/oboe-review). The TechCrunch article says generation was "previously capped" and is now unlimited, so the older figures are pre-Dec 2025.
  - **Seed date conflict:** TechCrunch reported the seed in Oct 2024 — [TechCrunch 2024](https://techcrunch.com/2024/10/24/after-selling-anchor-to-spotify-co-founders-reunite-to-build-ai-educational-startup-oboe); Sacra lists 2025 — [Sacra](https://sacra.com/c/oboe).
  - Continuity: a reviewer reports that "multiple agents review the content for internal consistency" — [AutomateEd](https://automateed.com/oboe-review).
- **roadmap.sh** (all self-reported)
  - Free: 20 AI chats, 2 AI courses (5 lessons), 2 guides, 2 roadmaps, 2 quizzes. These are one-time allowances that do not reset.
  - Pro: unlimited, with up to 100 custom roadmaps and a fair-use policy. Teams: $10/seat/month. Pro monthly and yearly prices were not visible on the page.
  - Claims: "3.2M active learners", "18K+" (headline "joined by" figure, unexplained versus the 3.2M), 160K+ roadmaps created, 150K+ courses generated, 1M+ AI conversations.
  - Source: [roadmap.sh/premium](https://roadmap.sh/premium).
  - Origin is developer-focused; the GitHub repo is one of the most-starred projects (star count not verified here) — [GitHub](https://github.com/nilbuild/developer-roadmap).
- **Pathio:** curated video only. Claims sequencing (continuity) and 12,400+ paths (self-reported). Languages and pricing not stated — [pathio.ai](https://www.pathio.ai/).
- **Curriculum Society:** real books, videos and articles; 12–24 weeks; progress tracking; first curriculum free. Negligible traction on Product Hunt — [Product Hunt](https://www.producthunt.com/p/curriculum-society).
- **studymap.ai:** external links per lesson; no accuracy checks; acquired — [Product Hunt](https://www.producthunt.com/products/studymap-ai?launch=studymap-ai).
- **Coursera Coach:** 26 languages; 97% of courses; 2.4M+ learners (June 2025); Coursera catalog only; included in paid subscriptions — [Coursera blog](https://blog.coursera.org/from-catalog-to-compass).
- **Khanmigo:** $4/month for learners — [khanmigo.ai](https://khanmigo.ai/learners).
- **ChatGPT Study Mode:** free tier included — [OpenAI](https://openai.com/index/chatgpt-study-mode/).
- **Duolingo:** 50.5M DAU, 11.5M paid (Q3 2025) — [SEC](https://www.sec.gov/Archives/edgar/data/1562088/000162828025049514/q3fy25duolingo9-30x25share.htm).
- **Ahead (syllabus app):** $9.99/month or $29.99/year — [App Store](https://apps.apple.com/us/app/id6756762430).

### Inferences
- Continuity or deduplication across *third-party* resources (avoiding three videos that cover the same intro) is not explicitly claimed by any competitor found. Pathio claims sequencing, but not overlap removal.
- A "free tier + about $10/month" price point is the market norm. Oboe moved to unlimited free generation, which pushes the market toward monetizing depth, export and follow-through rather than generation itself.

### Gaps
- No user or revenue numbers for Oboe, Pathio, Curriculum Society or Wondering from primary sources.
- roadmap.sh Pro price not captured. Languages supported by roadmap.sh AI, Pathio and Curriculum Society not stated.

## 3. What do users complain about in existing tools?

### Takeaway
No relevant Reddit or Hacker News complaint threads were found in this research pass. The evidence comes from reviews, studies and builder write-ups. Recurring problems: (1) hallucinated or broken links, (2) uneven depth or accuracy and outputs that need cleanup, (3) no diagnostic, spaced review or mastery checks, and (4) weak follow-through (students don't engage with AI tutors). Builders often dodge the link problem by not giving direct links at all.

### Cited Findings
- **Hallucinated links:**
  - An Ahrefs study of 16M URLs found ChatGPT the worst offender: 2.38% of cited URLs and 1.01% of clicked URLs return 404, against baselines of 0.84% and 0.15%. Claude, Copilot, Perplexity and Gemini also hallucinate URLs. Ahrefs is an SEO vendor, so treat with caution — [Ahrefs](https://ahrefs.com/blog/how-often-do-ai-assistants-hallucinate-links).
  - Nieman Lab (June 2024) found ChatGPT generating fake links to partner publishers' investigations, some leading to 404s — [Nieman Lab](https://www.niemanlab.org/2024/06/chatgpt-is-hallucinating-fake-links-to-its-news-partners-biggest-investigations/).
  - Netcraft (via TechRadar) found 34% of login links given by LLMs were not owned by the named brands. Smaller brands are more vulnerable — [TechRadar](https://www.techradar.com/pro/security/chatgpt-and-other-ai-tools-could-be-putting-users-at-risk-by-getting-company-web-addresses-wrong).
  - (Older, 2023) Fabricated bibliographic citations from ChatGPT — [Scientific Reports](https://www.nature.com/articles/s41598-023-41032-5.pdf).
  - A user reports fabricated URLs in web mode even after asking for verification (individual report) — [OpenAI community](https://community.openai.com/t/critical-hallucinated-urls-fake-article-titles-in-web-mode-despite-verification-requests/1253893).
- **Builder workarounds that show the problem:**
  - One open-source roadmap generator gives resource names only, with no links, to avoid invented URLs, and tells users to verify — [GitHub](https://github.com/muhammadaalyan233/AI-learning-roadmap).
  - Another uses search URLs "so they never 404" — [DEV Community](https://dev.to/ankit_ghosal_cc3e524edc49/built-a-free-site-that-generates-learning-roadmaps-and-generate-courses-links-3io6).
  - Weekly link checks on curated roadmaps find broken and unverifiable links (e.g., 1 broken and 16 unverifiable of 376) — [GitHub issue](https://github.com/Ankky-Zhao/llm-agent-roadmap/issues/1); [GitHub issue](https://github.com/bettyguo/ai-engineer-roadmap/issues/12).
  - One YouTube-based generator reports weeks with no videos when the daily YouTube Data API quota runs out (429 errors) — [GitHub](https://github.com/alibhatti02/Learning-Path-Generator-Group-Project).
- **Depth and accuracy:**
  - TechRadar: because Oboe builds courses so fast, accuracy and depth may vary, especially on fringe or controversial topics — [TechRadar](https://www.techradar.com/ai-platforms-assistants/gemini/oboe-just-launched-its-an-ai-powered-platform-that-helps-you-learn-anything).
  - AutomateEd: "not magic"; a couple of outputs needed cleanup — [AutomateEd](https://automateed.com/oboe-review).
  - The studymap.ai maker conceded there are no accuracy checks and content is limited to model knowledge — [Product Hunt](https://www.producthunt.com/products/studymap-ai?launch=studymap-ai).
- **Shallow pedagogy:** a Substack review says Oboe has no robust diagnostic of prior knowledge and no built-in spaced review or mastery checks, so it is best treated as a supplement — [Substack](https://tomstakesaitools.substack.com/p/obeo-fresh-bite-size-ai-pathways).
- **No follow-through / low engagement:** students who tried Khanmigo mostly didn't want its help or its questions — [KQED MindShift](https://www.kqed.org/mindshift/66662/students-didnt-get-answers-from-khanmigo-they-didnt-want-its-questions-either); [FutureEd](https://www.future-ed.org/students-tried-khanmigos-ai-tutor-most-didnt-want-its-help/). A large study of Khan's math program found no extra benefit from AI (as summarized by Hechinger) — [Hechinger Report](https://hechingerreport.org/proof-points-khanmigo-math-ai-tutor/).
- **Missing persistence in general assistants:** at launch, OpenAI listed goal setting and progress tracking across chats as *future* work for Study Mode, so it did not track progress at launch — [TechCrunch](https://techcrunch.com/2025/07/29/openai-launches-study-mode-in-chatgpt).

### Inferences
- Link validity is a solvable but real engineering cost: you need resolution and verification against live APIs (YouTube Data API quotas, book APIs), not LLM-generated URLs. This is both a risk and a differentiator.
- Engagement or follow-through is the hardest problem (the Khanmigo evidence). Duolingo-style streaks address exactly this, and Duolingo's numbers (50.5M DAU) show the mechanic works at scale.

### Gaps
- **No Reddit (r/learnprogramming, r/edtech, r/GetStudying) or Hacker News complaint threads were found or read** for these specific products. User sentiment beyond reviews is unverified.
- No complaints were found for Pathio, roadmap.sh AI or Curriculum Society (likely low review volume).
- "Repeated content across resources" as a complaint was not found in sources. It is plausible, but unverified.

## 4. Which gaps remain open?

### Takeaway
Among the products checked, **none shows the full combination** of: open-web curation of real resources across formats (video + books + articles + courses), verification of link validity and quality, budget-aware (free vs. paid) filtering, multilingual resource selection, syllabus or photo input mapped to external resources, cross-resource non-repetition, and Duolingo-style streaks. Some individual pieces are already taken: community roadmap libraries (roadmap.sh) and sequenced video curation (Pathio).

### Cited Findings
- **Community library of reusable roadmaps: NOT open.** roadmap.sh added community-made courses to its AI tutor (May 2025) and has a "Browse community" section, claiming 160K+ roadmaps created (self-reported) — [roadmap.sh changelog](https://roadmap.sh/changelog); [roadmap.sh/ai](https://roadmap.sh/ai); [roadmap.sh/premium](https://roadmap.sh/premium). Pathio shows "popular paths" — [pathio.ai](https://www.pathio.ai/).
- **Continuity / sequencing: PARTLY addressed.** Pathio claims each video "builds on the last" — [pathio.ai](https://www.pathio.ai/). Oboe reportedly uses multi-agent consistency review, but over its own content — [AutomateEd](https://automateed.com/oboe-review). Explicit deduplication across third-party resources was not seen in any product checked.
- **Verification of resource quality: OPEN, based on what was checked.** studymap.ai had no accuracy checks — [Product Hunt](https://www.producthunt.com/products/studymap-ai?launch=studymap-ai). Curriculum Society says "verified" without explaining how — [Product Hunt](https://www.producthunt.com/p/curriculum-society). Open-source builders avoid direct links entirely — [GitHub](https://github.com/muhammadaalyan233/AI-learning-roadmap).
- **Multilingual third-party resources: OPEN, based on what was checked.** Oboe is English-only — [TechCrunch](https://techcrunch.com/?p=3074607). Coursera Coach is multilingual (26 languages) but only over Coursera content — [Coursera blog](https://blog.coursera.org/from-catalog-to-compass). Pathio, Curriculum Society and roadmap.sh do not state resource language options.
- **Budget-aware paths (free vs. paid resources, book purchase links): OPEN.** None of the products checked advertises a free/paid budget filter. Closed catalogs (Coursera, Udemy) assume their own paid content.
- **Syllabus / photo input mapped to curated external resources: OPEN, based on what was checked.** Syllabus-photo apps extract deadlines or study schedules — [Ahead](https://apps.apple.com/us/app/id6756762430); [Sylly](https://apps.apple.com/us/app/id6759631749). Upload tools (NotebookLM, Mindgrasp, Learn Your Way) work only within the uploaded material and do not attach outside resources — [Google blog](https://blog.google/technology/google-labs/notebooklm-student-features/?via=getnews.me); [App Store: Mindgrasp](https://apps.apple.com/app/id1638182014).
- **Gamification and streaks for a "learn anything" roadmap: largely OPEN.** Duolingo's streak model works (50.5M DAU — [SEC](https://www.sec.gov/Archives/edgar/data/1562088/000162828025049514/q3fy25duolingo9-30x25share.htm)) but only for its own subjects. LearnPath mentions spaced repetition — [learnwithpath.com](https://learnwithpath.com/features). No streak mechanics were found in Oboe, Pathio or roadmap.sh in the pages read.

### Inferences
- The defensible wedge is likely: **verified, real, multilingual, budget-filtered resources + sequencing without overlap + habit loop**, with the community library as a growth and caching moat (reuse cuts LLM and API cost per user). The library alone is not novel, because roadmap.sh has it.
- Spanish-language and LatAm resource curation (videos and articles in Spanish, free-first budget) appears unserved by the products checked. This is an inference from the absence of stated language support, not a verified market fact.
- Main threats:
  - roadmap.sh expanding beyond developer topics.
  - Oboe adding external resources or localization (localization is already planned).
  - ChatGPT or Gemini adding persistent roadmaps with progress tracking (already announced as planned by OpenAI).

### Gaps
- Not every product's full feature set was verified hands-on. "Open" means "not shown in the pages and sources checked", not "no one does it".
- Brilliant, Google Learn About, Learney and the other names in Q1 Gaps were not checked. Any of them could close one of these gaps.
- No market-size or demand data was gathered in this note (other researchers may cover it).
