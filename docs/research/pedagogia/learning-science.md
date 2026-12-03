# Learning science for roadmap evaluation and practice design

Purpose: ground a "simulated student" judge for learnything.ai roadmaps (ordered steps, curated resources, a practice
activity per step) and a redesign of the practice activities. Date of research: 2026-12-03.

## How to read the evidence tags

Every source carries a verification tag. On 2026-12-03 every source that earlier carried a search-summary-only or
background-knowledge tag, or an "authors not verified" flag, was re-checked through a public page that loaded, and numbers
and attributions were corrected where the page disagreed with the earlier draft. Sources that were already tagged [O] in
the earlier pass and were not re-fetched in this one: the Kent State summary, the Psychological Science Observer article,
the Wikipedia pages for the worked-example effect, cognitive load, backward design, constructive alignment and Bloom's
taxonomy, Strobel & van Barneveld (Purdue), and the EDM 2024 PDF. The "Verification log" at the end lists, per
re-checked source, the URL that loaded and what was confirmed or changed.

- **[O]** = a public page or open PDF that loaded and states what the note attributes to it. It was re-fetched on
  2026-12-03 wherever the log gives a URL; the exceptions are the earlier-pass pages listed above. Most checks are at
  abstract or record level; full text was read only where this note says "PDF text read".
- **[B]** = a book, verified with the publisher page plus one independent summary or review page that loaded. Books are
  background, not effect-size evidence. (Only the 4C/ID book qualifies; the other book that was in the earlier draft,
  *Make It Stick*, was dropped because its publisher page would not load.)
- The earlier "search-summary-only" and "background-knowledge" tags no longer appear anywhere in this note. Claims that no loaded page supported were
  corrected, replaced by an equivalent loaded source, or deleted.
- Strength of evidence is my own rating: **Strong** (multiple meta-analyses or large replications), **Moderate**
  (a meta-analysis with heterogeneity, or consistent lab results with limited field data), **Weak** (theory,
  descriptive or practitioner evidence only).

Access notes: PubMed, PMC, SAGE, Springer and ScienceDirect pages block automated fetches. For those papers I used the
Europe PMC public REST record (carries the PubMed abstract), the Crossref API, the ERIC API, or an author- or
university-hosted copy, and the log names the URL that actually loaded.

---

## 1. Retrieval practice, spacing, interleaving

**Finding.** Dunlosky, Rawson, Marsh, Nathan & Willingham (2013, *Psychological Science in the Public Interest*
14(1)) rated 10 study techniques. Practice testing and distributed practice got "high utility"; elaborative
interrogation, self-explanation and interleaved practice got "moderate"; summarization, highlighting, the keyword
mnemonic, imagery for text learning and rereading got "low" [O]. Roediger & Karpicke (2006, *Psychological Science*):
in two prose experiments, on a 5-minute final test restudying beat repeated testing, but on tests after 2 days or
1 week prior testing gave substantially better retention; restudying raised students' confidence in their memory [O].
Adesope, Trevisan & Sundararajan (2017, *Review of Educational Research* 87(3)): practice tests were more beneficial
than restudying and all other comparison conditions, with effects varying by test features, participant and study
characteristics, outcome constructs and methodological features. The abstract page gives no pooled effect size, so none
is quoted (the earlier "g about 0.5-0.7" came from secondary sources and is removed) [O]. Cepeda et al. (2006,
*Psychological Bulletin* 132(3)): 839 assessments from 317 experiments in 184 articles; the spacing that gave the
best retention grew with the retention interval [O]. Brunmair & Richter (2019, *Psychological Bulletin* 145(11)): 59
studies, moderate overall benefit of interleaving for inductive learning (g = 0.42); strongest for paintings and other
visual material (g = 0.67), small for math (g = 0.34), no clear effect for expository texts, and blocked practice beat
interleaving for word-based material (g = -0.39); interleaving worked better when the categories were more alike [O].
The Psychological Science Observer summary adds the key caveat: massed practice wins on an immediate test, and the
benefits of spacing/interleaving appear only after delay; learners predict the opposite of what happens [O].


**Strength.** Retrieval and spacing: Strong. Interleaving: Moderate (depends on material and on discriminating between
similar categories; it can hurt for word-based material). Boundary: nearly all studies are on recall of
facts/concepts and school-type problems, so transfer to "build a real project" is inferred, not shown.

**Sources.**
- Dunlosky et al. 2013, utility ratings table https://www.unb.ca/fredericton/cetl/services/teaching-tips/instructional-methods/effective-learning-techniques.html [O]
- Dunlosky et al. 2013, citation and the ten techniques https://www.readingrockets.org/resources/resource-library/improving-students-learning-effective-learning-techniques-promising [O]
- Dunlosky et al. 2013 (via Kent State summary) https://www.kent.edu/psychology/all-study-strategies-not-created-equal-according-kent-state-researchers [O]
- Roediger & Karpicke 2006 (Europe PMC record of PMID 16507066) https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16507066%20AND%20SRC:MED&resultType=core&format=json [O]
- Adesope et al. 2017 https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842 [O]
- Cepeda et al. 2006 (Europe PMC record of PMID 16719566) https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16719566%20AND%20SRC:MED&resultType=core&format=json [O]
- Brunmair & Richter 2019 (Europe PMC record of PMID 31556629) https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31556629%20AND%20SRC:MED&resultType=core&format=json [O]
- Psychological Science Observer, "Desirable Difficulties" https://www.psychologicalscience.org/observer/desirable-difficulties [O]

---

## 2. Cognitive load theory, worked examples, expertise reversal

**Finding.** Working memory is small; novices cannot hold many interacting elements, so unguided problem solving
consumes capacity that schema building needs. Worked examples beat problem solving for novices (Sweller & Cooper
1985 and later); completion problems (half-worked) performed as well as fully worked ones in one study [O, Wikipedia
"Worked-example effect"]. Barbieri, Miller-Cotto, Clerjuste & Chawla (2023, *Educational Psychology Review* 35:11): 55
studies from 43 articles (181 effect sizes), worked examples in mathematics g = 0.48; correct-only example sets beat
incorrect-only or mixed sets, and adding self-explanation prompts was associated with a negative effect relative to
worked examples without prompts [O]. (The earlier "43 vs 55" discrepancy is resolved: 55 studies in 43 articles.)
Expertise reversal: instructional guidance that helps novices can be redundant or counterproductive for more
knowledgeable learners [O, Wikipedia]. Kalyuga (2007, *Educational Psychology Review* 19(4), 509-539) reviews the
empirical findings, the cognitive-load explanation and the implications for adaptive, learner-tailored instruction [O,
ERIC record]; the original naming paper (Kalyuga, Ayres, Chandler & Sweller 2003, *Educational Psychologist* 38, 23-31)
is confirmed only as a citation on the Wikipedia page, not as an abstract. Kalyuga (2012, *Technology, Instruction,
Cognition and Learning* 9) applies it to exploratory learning: inquiry, discovery and problem-based learning can be
highly demanding for novices, mostly shown in clearly structured domains, and guidance should be adjusted to prior
knowledge [O]. Fading: Salden, Aleven, Schwonke & Renkl (2010, *Instructional Science* 38(3)) compared fixed and
adaptive fading of worked examples in a Cognitive Tutor (one lab and one classroom experiment); adaptive fading gave
better learning than fixed fading in both [O]. (The earlier attribution to "Salden et al. 2010" without authors was
correct as to year and finding; the authors are Salden, Aleven, Schwonke and Renkl.) Limits: worked-example work is
mostly on well-structured tasks (maths, physics), and the generalisation to ill-structured tasks is contested [O].
CLT's three-load split (intrinsic/extraneous/germane) is no longer treated as cleanly additive, and "lower load" does
not guarantee better learning [O, Wikipedia "Cognitive load"]. He-Yueya, Goodman & Brunskill (EDM 2024; arXiv
2403.02795) show an LLM judge (GPT-3.5 as "educational expert") can reproduce the Expertise Reversal and Variability
effects when simulating different student groups, which is directly relevant to the judge [O].

**Strength.** Worked-example effect: Strong for novices on structured tasks (in mathematics, g = 0.48). Expertise
reversal: Moderate (robust in labs, thinner in field and in ill-structured domains). Applying it to programming/AI
projects: inferred.

**Sources.**
- https://en.wikipedia.org/wiki/Worked-example_effect [O]
- https://en.wikipedia.org/wiki/Cognitive_load [O]
- Expertise reversal (definition; Kalyuga et al. 2003 as a cited source) https://en.wikipedia.org/wiki/Expertise_reversal_effect [O]
- Kalyuga 2007 (ERIC record) https://api.ies.ed.gov/eric/?search=title:%22expertise%20reversal%20effect%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=10 [O]
- Kalyuga 2012, "For whom exploratory learning may not work" https://eric.ed.gov/?id=EJ1258248 [O]
- Kalyuga, Rikers & Paas 2012, expertise reversal across fields, Educ Psychol Rev 24(2) https://repub.eur.nl/pub/74301 [O]
- Salden, Aleven, Schwonke & Renkl 2010 https://researchportal.hw.ac.uk/en/publications/the-expertise-reversal-effect-and-worked-examples-in-tutored-prob/ [O]
- Barbieri et al. 2023 https://oaks.kent.edu/hcri/meta-analysis-worked-examples-effect-mathematics-performance [O]
- He-Yueya, Goodman, Brunskill 2024 https://educationaldatamining.org/edm2024/proceedings/2024.EDM-long-papers.6/2024.EDM-long-papers.6.pdf [O, partial] and abstract https://arxiv.org/abs/2403.02795 [O]

---

## 3. Deliberate practice (Ericsson) and desirable difficulties (Bjork)

**Finding.** Deliberate practice, as summarised: a well-defined goal, tasks the learner can attempt alone, immediate
feedback, repetition of similar tasks, stretch difficulty, and a teacher/coach designing the task. Practice meeting
all but the teacher element is "purposeful practice" [O, Wikipedia]. The effect is real but smaller than popular
accounts claim: Macnamara, Hambrick & Oswald (2014, *Psychological Science*) found deliberate practice explained 26%
of variance in games, 21% in music, 18% in sports, 4% in education and under 1% in professions, concluding it matters
but is not as important as has been argued [O]. (The earlier "157 effect sizes" is not stated on the abstract record
or the Wikipedia page and has been dropped.) A 2016 follow-up on sports by Macnamara and colleagues found
deliberate practice explained about 18% of variance overall but about 1% among elite performers [O, Wikipedia]. Bjork &
Bjork (chapter "Introducing Desirable Difficulties Into Practice and Instruction" in *In Their Own Words*, eds. Overson,
Hakala, Kordonowy & Benassi, APA Division 2, 2023): current performance is not a reliable index of learning, which is measured
by recall after a delay; "desirable difficulties" (varying conditions, interleaving, spacing, using tests as learning
events) are desirable because they trigger encoding and retrieval processes that support learning and transfer, but if
the learner lacks the background knowledge or skills to respond successfully they become undesirable; generation only
helps if the learner is equipped by prior learning to succeed at it [O]. The "Sans Forgetica" font is a failed example
of a supposed desirable difficulty: three preregistered experiments found no memory benefit (Geller, Davis &
Peterson 2020, *Memory* 28(8)) [O].

**Strength.** Deliberate practice principles: Moderate for the mechanism (feedback, stretch, repetition), Weak-to-
Moderate for the claim that it explains expertise. Desirable difficulties: Strong for spacing/retrieval, Moderate
for the rest. Key design rule: difficulty is only "desirable" if the learner can eventually succeed (needs
prerequisites and feedback).

**Sources.**
- https://en.wikipedia.org/wiki/Deliberate_practice [O]
- Macnamara et al. 2014 (Europe PMC record of PMID 24986855) https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24986855%20AND%20SRC:MED&resultType=core&format=json [O]
- https://www.psychologicalscience.org/observer/desirable-difficulties [O]
- Bjork & Bjork chapter (APA Division 2 volume, 2023), "Introducing Desirable Difficulties Into Practice and Instruction: Obstacles and Opportunities"  https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-introducing-desirable-difficulties-into-practice-and-instruction-bjork-and-bjork.pdf [O] (replaces the Bjork & Bjork 2011 chapter, whose PDF did not load; the year 2023 is the volume date printed in this PDF)
- Geller, Davis & Peterson 2020, "Sans Forgetica is not desirable for learning" https://collaborate.princeton.edu/en/publications/sans-forgetica-is-not-desirable-for-learning/ [O]

---

## 4. Project-based and problem-based learning, authentic tasks, service learning

**Finding.** Two camps. Kirschner, Sweller & Clark (2006, *Educational Psychologist* 41, 75-86) argue that minimally
guided instruction (constructivist, discovery, problem-based, experiential, inquiry-based teaching) fails because it
ignores human cognitive architecture and working-memory limits; the evidence they cite favours guided instruction [O].
Hmelo-Silver, Duncan & Chinn (2007, *Educational Psychologist* 42(2), 99-107) reply that problem-based and inquiry
learning are highly scaffolded and were wrongly grouped with unguided discovery [O]. The meta-analytic record supports
the middle position:
- Alfieri, Brooks, Aldrich & Tenenbaum (2011, *Journal of Educational Psychology* 103(1)), 164 studies: 580
  comparisons favoured explicit instruction over unassisted discovery (d = -0.38, 95% CI -0.44 to -0.31) while 360
  comparisons favoured enhanced/assisted discovery over other instruction (d = 0.30, CI 0.23 to 0.36); the authors
  conclude unassisted discovery does not benefit learners, whereas feedback, worked examples, scaffolding and elicited
  explanations do [O].
- Strobel & van Barneveld (2009), synthesis of 8 meta-analyses: conventional teaching wins for short-term retention
  on standardized exams; PBL is superior for long-term retention, skill development and satisfaction [O, abstract].
- Zhang & Ma (2023, *Frontiers in Psychology* 14), 66 experimental or quasi-experimental studies (190 effect sizes),
  project-based learning vs traditional teaching: random-effects SMD 0.441 overall, 0.650 for academic achievement,
  0.389 for affective attitudes, 0.386 for thinking skills; largest in engineering and technology (0.619); by level,
  high school 0.720 but university only 0.116; groups of 4-5 and experiments of 9-18 weeks did best; heterogeneity was
  high (I2 = 87.4%) and the authors call the effect "moderate" in some places and "large" in others [O]. This replaces
  Chen & Yang (2019), which could not be loaded; the PMC link the earlier draft gave for it actually pointed to this
  Zhang & Ma paper.
- Sinha & Kapur (2021, *Review of Educational Research* 91(5), 761-798), 53 studies / 166 comparisons: a moderate
  advantage for problem-solving before instruction over instruction first, larger when the design follows Productive
  Failure principles, and weaker or reversed for younger learners and domain-general skills [O, ERIC abstract record].
  A press summary adds that the studies were in maths, physics, chemistry, biology and medicine with school and
  university students, that the benefit needs prior knowledge to activate, and that it depends on a final explanation
  phase that teaches the concept [O]. Not shown for novice general skills.
- Service learning: Celio, Durlak & Dymnicki (2011, *Journal of Experiential Education*), 62 studies / 11,837 students:
  significant gains vs controls in five areas (attitudes toward self, attitudes toward school and learning, civic
  engagement, social skills, academic performance), effects 0.27 to 0.43; linking to curriculum, student voice,
  community involvement and reflection were associated with better outcomes [O]. Yorio & Ye (2012, *Academy of
  Management Learning & Education* 11(1), 9-27), 40 articles, university students: understanding of social issues
  (about .34), personal insight (.28), cognitive development (.52); moderated by research design, type of reflection,
  type of measurement and whether the service was optional or required [O, PDF text read].
  Conway, Amel & Gerwien (2009, *Teaching of Psychology*), 103 samples: moderate change for academic outcomes, small for
  personal and citizenship outcomes; programs with structured reflection produced larger changes [O]. Reflection is the
  recurring active ingredient. Evidence is mostly quasi-experimental and college-heavy. (The earlier claim that effects
  on skill outcomes were weaker than on attitudes is withdrawn: Yorio & Ye's cognitive-development effect was the
  largest of their three, and no source here measures technical programming or AI skill.)
- "Authentic tasks" (Herrington; Merrill's first principles): theoretically well motivated, but no meta-analysis that
  loaded in this pass tests authenticity as such. The nearest verified evidence is the PBL and service-learning
  results above and the 4C/ID results in section 7. Treat "authentic artifact" as a design heuristic with indirect
  support.

**Adult self-learners and novices starting with open-ended projects (added in the verification pass).**
- Lee & Ko (2015, ICER '15), 60 novices randomly assigned: those who completed a Codecademy Python course or a guided
  debugging game (Gidget) more than doubled their correct answers from pre-test to post-test, but those who used the
  open-ended puzzle designer to write programs from scratch showed no measurable learning gains; all groups still did
  poorly overall (best median post-test 50%). The authors conclude discretionary online resources can teach novices
  introductory concepts "when explicitly guided by a curriculum" [O]. This is the most direct evidence on "novices start
  with an open-ended project": unguided open-ended work did not produce measurable gains in that short study.
- Wang et al. (2021, arXiv 2104.11806), 44 novices on an open-ended Snap project with a code-example tool: open-ended
  projects motivate but are hard for novices; three barriers (decision, search and integration) [O].
- Loksa et al. (2016, CHI '16), 48 high-school students in two summer camps: explicit instruction on a six-stage
  problem-solving process plus reflection prompts increased productivity, independence, self-efficacy, metacognitive
  awareness and growth mindset on open-ended programming work [O]. Learners were adolescents, not adults.
- Doo & Zhu (2023, *Journal of Computer Assisted Learning* 40(1), DOI 10.1111/jcal.12865), 43 studies
  / 152 samples: self-directed learning in online environments, overall g = 0.508 on achievement; self-management showed
  smaller effects than motivation and self-monitoring; includes correlational samples, so not causal [O].
- Sweigart (2026-01-14, practitioner blog, not evidence): says beginners tend to overestimate project scope, and that
  "just build your own project" is too simplistic advice for them [O].
- Gap: I found no study that tests service-learning or social-impact projects for adult self-learners acquiring
  technical skills. Everything above is indirect (university students, adolescents, short lab studies).

**Strength.** "Guidance matters for novices; real problems help once guided": Moderate-to-Strong. Social-impact
projects improve motivation/attitudes: Moderate; effect on technical skill is not established. PBL effects vary widely
by context (university 0.116 vs high school 0.720 in one meta-analysis).

**Sources.**
- Kirschner, Sweller, Clark 2006 (title and abstract) https://caseresources.hsph.harvard.edu/resource/why-minimal-guidance-during-instruction-does-not-work [O]; volume and pages confirmed from the authors' 2007 reply https://ntnu.no/wiki/download/attachments/8324914/sweller_kirschner_clark_reply_ep07.pdf [O]
- Hmelo-Silver et al. 2007 https://scholarship.libraries.rutgers.edu/esploro/outputs/journalArticle/Scaffolding-and-Achievement-in-Problem-Based-and/991031758567904646 [O]
- Alfieri et al. 2011 https://www.fisme.science.uu.nl/publicaties/literatuur/2011_alfieri_discovery_learning.pdf [O, PDF text read]
- Strobel & van Barneveld 2009 https://docs.lib.purdue.edu/ijpbl/vol3/iss1/4/ [O]
- Zhang & Ma 2023 https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1202728/full [O]
- Sinha & Kapur 2021 (DOI 10.3102/00346543211019105) ERIC record https://api.ies.ed.gov/eric/?search=author:%22Sinha%2C%20Tanmay%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=10 [O]; press summary https://phys.org/news/2021-09-productively-wiser.html [O]
- Celio et al. 2011, Conway et al. 2009 (ERIC records) https://api.ies.ed.gov/eric/?search=title:%22service-learning%22%20AND%20title:%22meta-analysis%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=10 [O]
- Yorio & Ye 2012 https://www.depts.ttu.edu/servicelearning/EffectsofSLonSocialPersonalCognitiveOutcomes.pdf [O, PDF text read]
- Lee & Ko 2015 https://faculty.washington.edu/ajko/papers/Lee2015EvaluatingGidget.pdf [O, PDF text read]
- Wang et al. 2021 https://arxiv.org/abs/2104.11806 [O]
- Loksa et al. 2016 https://faculty.washington.edu/ajko/papers/Loksa2016ProgrammingProblemSolving.pdf [O, PDF text read]
- Doo & Zhu https://www.citedrive.com/en/discovery/a-metaanalysis-of-effects-of-selfdirected-learning-in-online-learning-environments/ [O] (abstract) and https://api.crossref.org/works/10.1111/jcal.12865 [O] (journal, year, volume)
- Sweigart 2026 (practitioner view, not evidence) https://inventwithpython.com/blog/tutorial-hell-bad-advice.html [O]

---

## 5. Backward design, Bloom/constructive alignment, mastery learning

**Finding.** Backward design (Wiggins & McTighe): (1) define desired results, (2) define acceptable evidence, (3) plan
activities and resources last. Support is mostly descriptive/case-study; criticisms: assessment validity is hard,
little guidance on how learning happens, fixed goals may limit discovery [O, Wikipedia]. Constructive alignment
(Biggs): align intended outcomes, learning activities and assessment so the activity makes the learner do the verb of
the outcome; the page offers no empirical evidence [O, Wikipedia]. Revised Bloom (Anderson & Krathwohl 2001):
Remember, Understand, Apply, Analyze, Evaluate, Create; critics doubt a strict hierarchy, and lower levels support
higher ones, so use it as a vocabulary for matching verbs, not as a ladder [O]. Mastery learning: Bloom (1984,
*Educational Researcher*, "The 2 Sigma Problem") compared group instruction with one-to-one tutoring and mastery
learning [O, ERIC record]. Von Hippel (2024): Bloom's table gives mastery learning about 1.00 SD and tutoring 2 sigma,
but the 2-sigma figure rests largely on two student dissertations (Anania and Burke) and a hand-drawn figure; large
reviews show about 0.33 SD (Cohen, Kulik & Kulik 1982) to 0.37 SD (Nickow, Oreopoulos & Quan 2020, 96 randomized
studies, none reaching 2 SD) for tutoring; and testing and feedback explain about half of Bloom's tutoring gain [O].
Kulik et al. (1990, *Review of Educational Research*) synthesised 108 controlled evaluations and report positive effects
of mastery-learning programs on examination performance [O, ERIC record, which gives no effect size; the earlier
"about 0.5" figure is not supported by any page that loaded and is removed]. Slavin (1987, *Review of Educational
Research*), reviewing group-based mastery learning of at least four weeks, found essentially no evidence of effects on
standardized measures and effects that were "generally positive, though moderate" on experimenter-made measures, with
little evidence they lasted; Bloom (1987) replied that Slavin used a selective set of studies [O, ERIC records].
Conclusion: "do not advance until you can show the skill" has a real but contested and moderate effect on
researcher-made tests; the best-supported mechanism is frequent testing with feedback and correction.

**Strength.** Backward design / alignment: Weak as measured evidence, high face validity and cheap to check.
Mastery learning: Weak-to-Moderate and contested (positive on researcher-made tests, not on standardized tests in
Slavin's review; 2-sigma is not replicated).

**Sources.**
- https://en.wikipedia.org/wiki/Backward_design [O]
- https://en.wikipedia.org/wiki/Constructive_alignment [O]
- https://en.wikipedia.org/wiki/Bloom%27s_taxonomy [O]
- https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/ [O]
- Bloom 1984 (ERIC record) https://api.ies.ed.gov/eric/?search=title:%222%20Sigma%20Problem%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 [O]
- Slavin 1987, Bloom 1987 reply (ERIC records) https://api.ies.ed.gov/eric/?search=title:%22Mastery%20Learning%20Reconsidered%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 [O]
- Kulik et al. 1990 (ERIC record) https://api.ies.ed.gov/eric/?search=title:%22Effectiveness%20of%20Mastery%20Learning%20Programs%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 [O]

---

## 6. Motivation, MOOC completion, "tutorial hell"

**Finding.** Self-determination theory identifies three innate psychological needs (competence, autonomy,
relatedness); when met, motivation and well-being improve (Ryan & Deci 2000, *American Psychologist*) [O]. Bureau,
Howard, Chong & Guay (2022, *Review of Educational Research* 92(1), 46-72; online 2021), 144 studies and over 79,000
students: competence is the strongest predictor of self-determined motivation, then autonomy, then relatedness, and
teacher autonomy support predicts need satisfaction and self-determined motivation more strongly than parental
support [O]. Patzak & Zhang (2025, *Educational Psychology Review* 37:17), 94 studies / 110 effect sizes: autonomy
support and structure reinforce each other (large effect) and both raise motivation, engagement and need satisfaction
(moderate to large) [O]. For a roadmap: choice of goal and of project (autonomy), visible early wins at the right
difficulty (competence), a community/audience (relatedness). MOOC completion: Jordan (2015, *IRRODL* 16(3)), 221 MOOCs:
completion 0.7% to 52.1%, median 12.6%; longer courses had lower completion, more recent courses higher, courses with
auto-graded-only assessment higher; the first two weeks were critical for engagement [O]. (The earlier draft said
"129 MOOCs"; the abstract says 221. Jordan's 2014 *IRRODL* 15(1) paper gave an average completion of 6.5%.) Kizilcec,
Piech & Schneider (2013, LAK '13), three computer-science MOOCs: a classifier consistently found four prototypical
engagement trajectories, named completing, auditing, disengaging and sampling in the paper [O]. Gardner & Brooks
(arXiv 1711.06349), a review of 87 studies of MOOC student-success prediction: self-reported commitment and intention to
complete are among the strongest reported predictors of dropout [O]. (The earlier draft attributed to this review
claims about grit and self-regulated-learning strategies and "specific motivations weak predictors"; those were not
found in the text and are withdrawn. Self-directed-learning effects are covered by Doo & Zhu in section 4.)
"Tutorial hell": I found no empirical study of the named phenomenon. Kim & Ko (2017, SIGCSE '17) analysed 30 popular
online coding tutorials: they largely taught similar content bottom-up and gave goal-directed practice with immediate
feedback, but few were tailored to learners' prior knowledge and only a few told learners how to transfer and apply
what they learned; their introduction notes that explicit guidance through tutorials has some evidence of improving
learning, little evidence of robust programming knowledge from MOOCs and open-ended environments, and that the research
is sparse [O]. Lee & Ko (2015, section 4) found that a guided tutorial course produced real gains for novices, so
tutorials are not useless as such. The idea that passive follow-along does not transfer is consistent with the general
findings on retrieval, generation and productive struggle (sections 1-3) but is **inferred, not directly tested** here.

**Strength.** SDT: Moderate (large meta-analyses, mostly correlational). MOOC completion predictors: Moderate,
descriptive. Tutorial hell: Weak (practitioner folklore plus indirect support).

**Sources.**
- Ryan & Deci 2000 (Europe PMC record of PMID 11392867) https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:11392867%20AND%20SRC:MED&resultType=core&format=json [O]
- Bureau et al. 2022 https://research-repository.uwa.edu.au/en/publications/pathways-to-student-motivation-a-meta-analysis-of-antecedents-of-/ [O]
- Patzak & Zhang 2025 https://selfdeterminationtheory.org/wp-content/uploads/2025/09/2025_PatzakZhang_BlendingTeacher.pdf [O, PDF text read]
- Jordan 2015 https://www.irrodl.org/index.php/irrodl/article/view/2112 [O]; Jordan 2014 https://www.irrodl.org/index.php/irrodl/article/view/1651 [O]
- Kizilcec, Piech & Schneider 2013 https://web.stanford.edu/~cpiech/bio/papers/deconstructingDisengagement.pdf [O, PDF text read]
- Gardner & Brooks, "Student Success Prediction in MOOCs" https://arxiv.org/abs/1711.06349 [O] (PDF text read at https://arxiv.org/pdf/1711.06349v2.pdf)
- Kim & Ko 2017, "A Pedagogical Analysis of Online Coding Tutorials" https://faculty.washington.edu/ajko/papers/Kim2017CodingTutorialEvaluation.pdf [O, PDF text read]
- Practitioner view (not evidence) https://inventwithpython.com/blog/tutorial-hell-bad-advice.html [O]
- Reich & Ruipérez-Valiente 2019 ("The MOOC pivot") was never located and has been deleted.

---

## 7. Chunking vs over-fragmentation, whole-task models (4C/ID)

**Finding.** CLT says to reduce intrinsic load by teaching complex material in parts. Pollock, Chandler & Sweller (2002,
*Learning and Instruction*) ran four experiments with 83 Australian vocational students and apprentices testing a
two-phase "isolated-interacting elements" approach (parts first, then the integrated whole); the results suggest it
helps certain groups of learners absorb complex information [O]. But the integration cost is real: Wickens, Hutchins,
Carolan & Cumming (2013, *Human Factors* 55(2), 461-470; online 2012) meta-analysed 37 transfer studies and found
part-task training often produced negative transfer when the parts had to be performed concurrently within the whole
task, but not when they were performed in sequence; increasing difficulty helped only when it was adapted to the
learner, not when raised in fixed steps; and experienced learners gained less or were harmed more [O]. (The earlier
draft left the authors unverified and said part-task training was "often less effective than whole-task training";
the abstract states the concurrent-versus-sequential finding, which is what is kept.) The Shute 1996 claim ("one
part-task regime as effective as whole-task") is dropped: the paper (Goettl & Shute 1996, *Journal of Experimental
Psychology: Applied* 2(3)) exists, but no page that loaded gave readable abstract text. 4C/ID (van Merriënboer): the
model organises training around four components, learning tasks, supportive information, procedural information and
part-task practice, which are the part and step headings of the current edition of the book [B]. The idea that
learning tasks are whole, authentic and sequenced from simple to complex with support fading is the model's
well-known design stance, but it is not spelled out on the loaded book pages, so here it is supported only
indirectly by the Salden et al. (fading) and Wickens et al. (adaptive difficulty) results above. A meta-analysis
(Costa, Miranda & Melo 2022, *Learning Environments Research*) of more than 20 years of 4C/ID research found a large
positive effect on performance (d = 0.79) regardless of subject area, study design, or whether knowledge or complex
skills were measured; education level moderated the effect, with higher education benefiting most [O, ERIC record;
control conditions are not stated there]. A programming-specific study (Costa & Miranda 2019, *Informatics in
Education*) combining 4C/ID with Alice in introductory programming found both school groups improved on programming
knowledge with no significant difference between them [O, ERIC record]. The synthesis: sequence simple-to-complex
*whole tasks* with fading support, and use isolated drills only for specific automatisable sub-skills, followed by an
integrating task.

**Strength.** Moderate. CLT-based claim that fragments harm integration is plausible and partially supported, but
the direct evidence is mixed and depends on whether parts have to be coordinated in the final task.

**Sources.**
- Pollock, Chandler, Sweller 2002 (ERIC record) https://api.ies.ed.gov/eric/?search=title:%22Assimilating%20complex%20information%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 [O]
- Wickens, Hutchins, Carolan & Cumming 2013 (Crossref record) https://api.crossref.org/works/10.1177%2F0018720812451994 [O]
- Costa, Miranda & Melo 2022; Costa & Miranda 2019 (ERIC records) https://api.ies.ed.gov/eric/?search=author:%22Costa%22%20AND%20title:%224C%2FID%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 [O]
- van Merriënboer, Kirschner & Frèrejean, *Ten Steps to Complex Learning* (4th ed., Routledge, 2024): publisher page https://www.routledge.com/Ten-Steps-to-Complex-Learning-A-Systematic-Approach-to-Four-Component-Instructional-Design/vanMerrienboer-Kirschner-Frerejean/p/book/9781032333113 and independent library record https://cris.maastrichtuniversity.nl/en/publications/ten-steps-to-complex-learning-a-systematic-approach-to-four-compo/ [B]. The 1997 book *Training Complex Cognitive Skills* was not verified and is no longer cited.

---

## 8. Simulated learners, LLM-as-student, evaluating curricula and learning paths

**Finding.**
- He-Yueya, Goodman & Brunskill (EDM 2024; arXiv 2403.02795): one LM generates math word-problem worksheets, another
  judges them as a stand-in for educators; GPT-3.5 judgments reproduced the Expertise Reversal Effect and the
  Variability Effect, and human teachers' preferences showed significant alignment with the LM judgments; the authors
  flag possible divergences between human and LM opinions and pitfalls in automating instructional design [O].
- Lu & Wang (2024, "Generative Students", L@S '24, arXiv 2405.11591): 45 GPT-4 "generative students", each defined by
  the knowledge components it has mastered, is confused about or has no evidence of knowing, answered 20 multiple-choice
  questions; responses were "logical and believable", correlated highly with real students', and both groups flagged
  many of the same difficult questions [O]. Benedetto et al. (2024, Findings of EMNLP 2024, pp. 11351-11368,
  "Using LLMs to simulate students' responses to exam questions"): an engineered GPT-3.5 prompt simulating different
  ability levels worked across three public datasets (one science, two reading comprehension) and on unseen data, but
  transferred poorly to other models, so prompts need per-model tuning; the quality of chain-of-thought rationales did
  not predict simulation accuracy [O]. (The earlier draft described these as flagging "problematic items"; that is
  Lu & Wang's use case, not Benedetto et al.'s.)
- Main known failure: the **competence paradox**. Yuan et al. (2026, arXiv 2601.05473, a conceptual synthesis with no
  new system) say highly capable LLMs asked to imitate partial-knowledge learners produce unrealistic error patterns and
  learning dynamics, and propose an explicit *Epistemic State Specification* (what the learner can access, how errors
  are structured, how knowledge changes over time), arguing for epistemic fidelity over surface realism [O]. Li et al.
  (arXiv 2512.18880, v2 May 2026), over 20 models: models show a "machine consensus" rather than human-like difficulty,
  scale does not reliably improve alignment, strong problem-solving can hurt difficulty estimation, and models struggle
  to simulate weaker students even when prompted to adopt a proficiency level [O].
- Learning-path benchmarks exist but test structure, not learning. Steiner & Hochweber (arXiv 2611.13667, Nov 2026,
  Knowledge Space Theory benchmark, 2,400 responses from six models in four maths domains): exact-set accuracy 61.3%
  with descriptions only, 62.8% when the model reconstructs prerequisites, 96.3% when prerequisite relations are
  supplied, 98.2% with the complete knowledge space; recommendation sets matched across two catalogue orders in 85.25%
  of pairs; the authors say scores show structural accuracy, not learning benefit [O]. PersonaPath (Liu et al.,
  arXiv 2609.18861, accepted to AACL-IJCNLP 2026): 2,000 learner personas over a knowledge graph of 347 textbooks, 1,751
  units and 4,092 concepts; best model 29.5% final pass rate in Basic Education and no model above 44.7% on adaptivity
  [O]. The other benchmark papers here are arXiv preprints (late 2026) that I did not find peer-reviewed.
- LLM-as-judge general bias (position, verbosity, self-enhancement, limited reasoning) is documented by Zheng et al.
  (2023, NeurIPS 2023 Datasets and Benchmarks, arXiv 2306.05685); strong judges such as GPT-4 reach over 80% agreement
  with human preferences, matching human-human agreement. Relevant because roadmaps are long and a judge may reward
  length [O].
- Reliability of LLM judges on educational content (added in the verification pass): Gao, Shen & Li (AIME-Con 2026,
  pp. 612-621), two LLM scorers against human ratings of single-turn Socratic STEM tutoring responses: mixed
  reliability, stronger for observable features such as Cognitive Demand and weaker for interpretive dimensions
  (Encouraging Metacognition, Differentiation), with the two scorers differing systematically [O]. He et al. (arXiv
  2602.13243, 2026): GPT-4o, Claude and Gemini rated 12 K-12 science curriculum units on the 9 EQuIP rubric items (648
  outputs) and two experts marked agreement; the abstract reports where judgments match or diverge but gives no
  agreement rate [O]. Lin et al. (arXiv 2608.08852, 2026, Teaching Monster Challenge): the LLM judge separates the clear
  low-performing tail from the rest but gives the strongest systems nearly identical scores, so its ranking of them does
  not match human preference [O].
- Pedagogical evaluation of LLM tutors: Maurya et al. (2024/2025, NAACL 2025, arXiv 2412.09416) propose an 8-dimension
  taxonomy and the MRBench benchmark (192 conversations, 1,596 responses from seven tutors) and assess Prometheus2 and
  Llama-3.1-8B as evaluators; the abstract does not report their agreement with humans [O]. (The earlier draft credited
  this paper with "LLM judges track humans on surface qualities and are weaker on subtle pedagogy"; that pattern is
  supported instead by Gao et al. and Lin et al. above.)
- I did not find any published work that evaluates a whole *roadmap with resources* by simulating a student walking
  through it; none of the sources above does so. The idea is novel enough that it needs its own validation against real
  learner outcomes or expert ratings.
- Dropped: a Research Square item described as a "review of generative students / simulation"; the page title loaded
  ("Large Language Models in Student Simulation: A Survey") but authors, abstract and review status did not, so it is not
  cited.

**Strength.** Weak-to-Moderate and young. The evidence supports using LLMs for *structural* checks and for
*relative* comparisons, and warns against trusting a single LLM "student" to predict real difficulty or a single LLM
judge to rank strong candidates.

**Sources.**
- https://educationaldatamining.org/edm2024/proceedings/2024.EDM-long-papers.6/2024.EDM-long-papers.6.pdf [O, partial]; https://arxiv.org/abs/2403.02795 [O]
- Lu & Wang 2024 https://arxiv.org/abs/2405.11591 [O]
- Benedetto et al. 2024 https://aclanthology.org/2024.findings-emnlp.663/ [O]
- Yuan et al. 2026 https://arxiv.org/abs/2601.05473 [O]
- Li et al. https://arxiv.org/abs/2512.18880 [O]
- Steiner & Hochweber https://arxiv.org/abs/2611.13667 [O]
- Liu et al. (PersonaPath) https://arxiv.org/abs/2609.18861 [O]
- Zheng et al. 2023 https://arxiv.org/abs/2306.05685 [O]
- Gao, Shen & Li 2026 https://aclanthology.org/2026.aimecon-main.69.pdf [O, PDF text read]
- He et al. 2026 https://arxiv.org/abs/2602.13243 [O]
- Lin et al. 2026 https://arxiv.org/abs/2608.08852 [O]
- Maurya et al. taxonomy https://arxiv.org/abs/2412.09416 [O]

---

## Checkable criteria for a roadmap

Each criterion is observable on the roadmap JSON (steps, resources with type/duration, practice activity text,
dependencies). "Judge" means the LLM judge; some are fully deterministic and should be computed by code, not by the
LLM. Sections in brackets point to the supporting findings above. Thresholds (the numbers) are **design
proposals, not values from the literature**; tune them against human-rated roadmaps.

Re-check after verification (2026-12-03): all 25 criteria still follow from the corrected findings. Citations were
adjusted where the support changed: criterion 2 (Adesope abstract does not mention feedback), 6 (interleaving can hurt
word-based material), 7 and 12 (unguided open-ended work for novices, Lee & Ko), 11 (resource fit), 16 (no verified meta-analysis of
authenticity), 19 (mastery learning is contested and the "about 0.5 SD" figure was removed), 20, 22, 23, 24 and 25. Two
criteria are weaker than before: 16 is a design heuristic with indirect support, and 19 keeps the "observable check" but
no longer carries an effect-size claim.

**A. Practice and retrieval**

1. **Produce-without-looking.** Each step's practice requires the learner to produce an artifact, answer or
   explanation without having the resource open (closed-book attempt first, then check). Fail if the practice only
   says "watch/read/review/understand/familiarise". [1: retrieval beats restudy; Dunlosky]
2. **Feedback path.** Each practice names how the learner finds out if it is right (test suite, expected output,
   rubric, answer key, peer/AI check, a public result). Fail if success cannot be recognised by the learner alone.
   [3: deliberate practice feedback; 4: Alfieri, feedback among the features that make guided discovery work; 5: von
   Hippel, feedback and retesting explain about half of the tutoring gain]
3. **Verb/outcome match.** The practice verb is at or above the step's stated outcome verb on Bloom (e.g. outcome
   "build" is not practised with "summarise"). Flag outcome verbs "understand/know" with no observable evidence.
   [5: constructive alignment, Bloom]
4. **No low-utility practice as the main activity.** Fraction of steps whose only practice is summarising,
   highlighting, rereading, "take notes", or watching again must be below ~10%. [1: Dunlosky low-utility list]
5. **Spaced revisit.** At least one step in a later third explicitly re-uses or re-tests material from a step at
   least 3 steps (or a stated gap in days/weeks) earlier; a roadmap longer than ~6 steps with zero revisits fails.
   [1: spacing]
6. **Interleaving where categories are confusable.** If the topic has easily confused concepts (e.g. similar
   algorithms, similar library calls), at least one practice mixes them and requires choosing which applies. Do not
   demand interleaving for unrelated topics, for vocabulary-style (word-based) content or for expository reading.
   [1: Brunmair & Richter: benefit larger when categories are more alike; blocked practice won for word-based material,
   g = -0.39, and expository text showed no clear effect]

**B. Load, guidance and fading**

7. **Novice scaffolding first.** In the first third, practice gives support (a worked example, template, starter
   code or partial solution, a clear spec); in the last third a comparable task is given with less support (fading).
   Fail if the very first step is an open-ended project with no example, or if the last step is still fully guided.
   [2: worked-example, fading, Salden et al.; 4: unassisted discovery d = -0.38, Alfieri; Lee & Ko: novices who wrote
   programs from scratch in an open-ended designer showed no measurable gains]
8. **Prerequisite closure.** Every concept or tool used in a step's practice is either taught in an earlier step,
   listed as a stated prerequisite of the roadmap, or explicitly taught by that step's own resources. Count
   violations (concept used before introduced). Zero tolerance for hidden prerequisites. [2: intrinsic load; 8:
   prerequisite violations are a known LLM failure; benchmarks]
9. **Step load budget.** Each step introduces no more than ~3 new interacting concepts and its resources fit a time
   budget consistent with the roadmap's stated weekly hours. Flag steps whose resources total more than stated time
   or that pile 4+ new tools/ideas together. [2: element interactivity]
10. **Stretch not leap.** Difficulty step to step rises gradually: the judge's simulated student, who has only the
    prior steps' knowledge, rates the next practice as "doable with effort", not "impossible" or "trivial".
    [3: deliberate practice stretch; Bjork "desirable" requires ability to succeed]
11. **Resource fit to learner level.** Each resource is rated for level and format and is not a mismatch (an expert
    reference as a novice's first resource, or a beginner's tutorial for an advanced step). Prefer one primary
    resource per step plus optional extras instead of 5 equal-weight links. [2: expertise reversal; 6: tutorial
    mismatch with prior knowledge: Kim & Ko found few of 30 tutorials were tailored to it]

**C. Whole task, integration, authenticity**

12. **Early integrative project.** A project that combines two or more skills and produces a tangible artifact
    appears by the first third of the roadmap (a small version), not only at the end, and it is scaffolded (starter,
    spec or worked example) rather than a blank page. [7: whole-task; 4: PBL after guidance; Lee & Ko: unguided
    open-ended work gave no measurable novice gains in a short study]
13. **Later steps reuse earlier skills.** At least 50% of steps after the first third require applying skills from 2
    or more earlier steps (checked from dependencies or by judge). Isolated sequences of unconnected mini-topics
    fail. [7: integration cost of fragments, 4C/ID]
14. **Fragmentation guard.** Number of steps whose practice is a standalone toy exercise with no link to any project
    or to the final goal must stay under ~25%. Many tiny steps with no integrating task between them is a flag.
    [7: part-task transfer]
15. **Progressive complexity of tasks.** Task type progresses simple whole task, then more complex whole task, with
    support fading (4C/ID shape), not a straight list of topics. [7]
16. **Authentic artifact.** The final project produces something that exists in the world (deployed app, dataset
    analysis with real data, published write-up, PR to a real repo, tutoring a person), not a quiz or an essay for
    nobody. [4: PBL and service-learning meta-analyses give indirect, mostly attitudinal support; authenticity itself was
    not tested by any verified meta-analysis, so treat this as a design heuristic]
17. **Productive struggle with a safety net.** Where practice asks the learner to attempt before being shown the
    answer (problem before instruction), a hint ladder or reference solution is available. [4: Sinha & Kapur needs
    activation of prior knowledge; Alfieri enhanced discovery]

**D. Alignment, mastery, motivation**

18. **Backward alignment.** The roadmap states a concrete end goal and a capstone evidence of success; every step
    maps to a sub-skill the capstone needs, and no step is unrelated to it (orphan steps flagged). [5: backward
    design]
19. **Mastery gate.** Each step (or group of steps) has an explicit "you are ready to move on when..." check that is
    observable, not self-assessed ("I feel I understand"). [5: mastery learning is contested, positive and moderate on
    researcher-made tests but no effect on standardized measures in Slavin 1987; the best-supported mechanism is
    frequent testing plus feedback and correction; 1: Roediger & Karpicke, Adesope]
20. **Early win.** The first step produces a visible working result within the first ~2 hours of effort (or
    equivalent), to establish competence. [6: competence is the strongest predictor of self-determined motivation,
    Bureau et al. 2022; MOOC engagement is decided early, the first two weeks in Jordan 2015]
21. **Autonomy and relatedness hooks.** The roadmap offers at least one real choice (topic or project variant,
    optional branch) and at least one social element (share, review, community, audience). [6: SDT]
22. **Reflection.** Social-impact or service-style projects include a structured reflection prompt (what did I
    learn, what would I change), not just "do the project". [4: Yorio & Ye reflection-type moderator; Celio et al.;
    Conway et al.]
23. **Reasonable length and pacing.** Total effort is plausible for the learner's stated time, with a smaller
    version of the goal if not; completion-friendly structure (shorter, with checkpoints and auto-checkable
    assessments). [6: Jordan 2015: longer courses had lower completion, auto-graded-only courses higher]
24. **Tutorial-hell guard.** No more than 2 consecutive steps are "follow along with a video/tutorial" without an
    intervening step where the learner builds or answers something unaided. [6, 1, 2: inferred, tutorial hell
    itself is not directly tested; Lee & Ko found guided tutorials do help novices, so the guard targets unbroken
    follow-along, not tutorials as such]

**E. Judge-method checks (about how the judge itself is built)**

25. **Walk-through protocol.** The simulated student receives *only* the knowledge implied by the profile and the
    previous steps (an explicit epistemic state), attempts each practice with only that, and reports where it would
    get stuck, which prerequisite is missing, and how long it would take. Report per-step "could do / could do with
    help / blocked". Do not let the judge solve the task using its own expertise. [8: competence paradox; Yuan et
    al.; Li et al.: models struggle to simulate weaker students even when prompted]

Notes for implementation:
- Criteria 5, 8 (partly), 9, 12 (partly), 13, 14, 24 are mostly computable from the JSON structure and should be
  code, not LLM, to avoid verbosity and position bias [8: Zheng et al.].
- Validate the judge against a small set of human-rated roadmaps and, ideally, real-learner completion/performance
  before trusting its scores. The literature says LLM judges agree more with humans on observable features than on
  interpretive pedagogy (Gao et al.), can rank the strongest candidates poorly (Lin et al.), and structural benchmarks
  do not measure learning [8].
- Use a pairwise or rubric format with swapped order, and report the criteria failed (not only a number).

---

## What makes a practice activity valuable vs. school busywork

**Rule of thumb.** A practice activity is valuable when (a) the learner must *generate* something from memory or
from scratch (retrieval, generation), (b) it is slightly beyond what they can do now but achievable with the
resources they have (stretch, scaffolding), (c) they can tell if they got it right (feedback), (d) the product or
skill is used again later (spacing, integration), and (e) it has an audience or purpose beyond being graded
(authenticity, autonomy, relatedness). It is busywork when it can be completed without thinking about the thing
you want to learn, or when it just mimics the resource.

| Dimension | Valuable | Busywork |
|---|---|---|
| Cognitive operation | Produce, decide, debug, explain in own words, predict then check | Copy, recite, fill in blanks that were just shown, "write a summary" |
| Relation to resource | Closed-book attempt first, then compare with the resource | Do it while following along line by line |
| Difficulty | Just beyond current ability, with hints available | Trivial (already known) or impossible (hidden prerequisites) |
| Feedback | Tests pass, expected output, rubric, answer key, peer/AI critique, real-world response | "Reflect on what you learned", no way to know if right |
| Reuse | Later steps depend on the result; revisit after a gap | One-off, discarded |
| Purpose | A real artifact, real data or a real person benefits | Produces a document nobody uses |
| Format | Varied: build, debug a broken thing, compare two approaches, teach someone | The same template (quiz, essay, short answer) every step |

**Good examples (domain-neutral and technical).**
1. *Closed-book recall then build.* "Without opening the tutorial, write a function that does X. When it works or
   you are stuck for 15 minutes, compare with the tutorial and write down what you missed." (retrieval, feedback)
2. *Predict, run, explain.* "Before running this code, write what it prints and why. Run it. For each mismatch,
   explain the cause." (retrieval, productive struggle with built-in feedback)
3. *Fix the broken example.* A working project with 3 planted bugs; find and fix them using the debugging concept
   from this step. (worked example, completion-problem style, authentic)
4. *Completion, then fading.* Step 2: finish a half-written program. Step 5: write the same kind of program from
   a blank file. (guidance fading; expertise reversal)
5. *Interleaved review.* "Here are 6 problems; each needs one of the 3 techniques from steps 3, 4 and 5. Decide
   which, then solve." (interleaving, spaced revisit)
6. *Teach it.* "Explain this concept to a friend or in a short post, then ask them one question." (generation,
   relatedness; also needs a feedback path, otherwise weak)
7. *Small authentic project with an audience.* "Build a tool for a real person or group (a club, a relative's shop,
   a nonprofit), ship a first version in a week, and collect one piece of feedback." (service-learning/authentic,
   autonomy and relatedness; include a reflection prompt)
8. *Capstone integrating earlier steps.* The project in step 6 must use skills from steps 1, 3 and 4 and cannot be
   solved by a single tutorial.

**Bad examples.**
1. "Read chapter 3 and write a summary." (low-utility technique, no feedback)
2. "Watch the video again and take notes." (restudy; Roediger and Karpicke restudy illusion)
3. "Reflect on what you learned this week." (no observable output, cannot be checked)
4. "Reproduce the tutorial project exactly." (copy-along; looks like progress, may not build ability to transfer;
   inference only, tutorial hell is not directly tested)
5. "Write a 500-word essay on the importance of X." (school-style, audience of none)
6. "Answer these 10 questions at the end of the chapter" when the answers are in the very next paragraph (no
   retrieval, can be completed while looking).
7. "Build a full-stack app with authentication, payments and deployment" in week 2 with no scaffold (unassisted
   discovery for novices; hidden prerequisites).
8. A different quiz for every step with no project and no link between steps (fragmentation, no integration).

**Caveat on "school-like" quizzes.** Low-stakes retrieval quizzes are *not* busywork: they are among the best-
supported techniques (Dunlosky; Adesope). What makes them feel like homework is that they are detached from a
purpose and give no useful feedback. The fix is to keep the retrieval and add purpose and feedback (for example,
quiz questions that the learner will need to answer to unlock the next build step).

**Caveats on this whole document.**
- Thresholds in the criteria are design proposals, not research values.
- Most evidence comes from school, university and lab populations; adult self-directed online learners (the
  learnything audience) are under-studied. MOOC data are descriptive. The adult-self-learner and open-ended-project
  evidence in section 4 is indirect (short lab studies with novices, adolescents, university students).
- Interventions were studied one at a time, but a roadmap combines many; interactions are unknown.
- A judge that applies these criteria still has to be calibrated against real outcomes.
- Verification was at abstract or record level for most sources; PDF text was read for the sources marked "PDF text
  read". Effect sizes should be re-checked against full texts before being quoted externally.

---

## Verification log

Date: 2026-12-03. Method: WebSearch and WebFetch only; no paywall or access-control workarounds. "Record" means the
public metadata/abstract record served by Europe PMC (mirrors PubMed), Crossref, or ERIC, or a PDF that loaded and whose
text I read. Status codes: **confirmed** (page loaded and matches), **corrected** (page loaded, the earlier text was
wrong or unsupported and was fixed), **replaced** (the original source did not load; an equivalent loaded source is
used), **dropped** (nothing loaded that supports the claim; claim or source removed). PubMed, PMC, SAGE, Springer,
ScienceDirect pages blocked automated fetch, so the canonical URLs for those were not "loaded"; the URL shown is the one
that did load.

### Section 1
- Dunlosky et al. 2013: https://www.unb.ca/fredericton/cetl/services/teaching-tips/instructional-methods/effective-learning-techniques.html and https://www.readingrockets.org/resources/resource-library/improving-students-learning-effective-learning-techniques-promising . Confirmed authors (Dunlosky, Rawson, Marsh, Nathan, Willingham), PSPI 14(1) 4-58, ratings: high = practice testing, distributed practice; moderate = elaborative interrogation, self-explanation, interleaving; low = the other five. Added full author list and venue.
- Roediger & Karpicke 2006: Europe PMC record of PMID 16507066. Confirmed (Psych Sci; 5-minute test favours restudy; 2-day and 1-week tests favour testing; restudy raises confidence).
- Adesope et al. 2017: https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842 . Corrected: abstract gives no pooled effect size and does not name feedback or format as moderators; the "g about 0.5-0.7" figure was removed. Confirmed the main finding and Rev Educ Res 87(3), 659-701.
- Cepeda et al. 2006: Europe PMC record of PMID 16719566. Confirmed 839 assessments, 317 experiments (adds 184 articles), Psych Bull 132(3); optimal gap grows with retention interval.
- Brunmair & Richter 2019: Europe PMC record of PMID 31556629. Corrected: g = 0.42 overall, 0.67 visual, 0.34 math confirmed; added that blocked practice beat interleaving for word-based material (g = -0.39) and expository text had no clear effect; the "early conference results" remark on elementary math was dropped (unsupported).
- Psychological Science Observer: unchanged [O] (already opened in the original pass).
- Make It Stick (book): dropped. The WashU news page (https://source.washu.edu/2014/04/science-of-learning-book-offers-tips-to-make-it-stick/) and the Education Review record (https://edrev.asu.edu/index.php/ER/article/view/1970) loaded, but the Harvard University Press pages (book page, author page, sample PDF) all returned an empty body, so the publisher-page requirement for a [B] tag could not be met. The sentence and source were removed; no finding in the note depended on it.

### Section 2
- Barbieri et al. 2023: https://oaks.kent.edu/hcri/meta-analysis-worked-examples-effect-mathematics-performance . Corrected: g = 0.48 confirmed; study count resolved to 55 studies from 43 articles (181 effect sizes), not "43 vs 55"; moderators confirmed. Educ Psych Rev 35:11.
- Kalyuga 2007: ERIC record https://api.ies.ed.gov/eric/?search=title:%22expertise%20reversal%20effect%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=10 . Confirmed at abstract level (Kalyuga, Slava; Educational Psychology Review 2007; review of expertise reversal findings, the cognitive-load explanation, and implications for adaptive instruction). The Springer page and the PDF copy did not load. Kalyuga et al. 2003 (Educ Psychologist 38, 23-31) is confirmed only as a citation on https://en.wikipedia.org/wiki/Expertise_reversal_effect , not at abstract level.
- Kalyuga 2012: https://eric.ed.gov/?id=EJ1258248 and Kalyuga, Rikers & Paas 2012: https://repub.eur.nl/pub/74301 . Added as loaded support for expertise reversal and exploratory learning.
- Salden et al. 2010: https://researchportal.hw.ac.uk/en/publications/the-expertise-reversal-effect-and-worked-examples-in-tutored-prob/ and ERIC record (same ERIC query as Kalyuga 2007). Confirmed as written: adaptive fading beat fixed fading; added the authors (Salden, Aleven, Schwonke, Renkl) and venue (Instr Sci 38(3), 289-307). The classroom-study detail was not kept because only a search summary stated it.
- He-Yueya, Goodman, Brunskill 2024: https://arxiv.org/abs/2403.02795 plus the earlier opened EDM PDF. Confirmed GPT-3.5 reproduces expertise-reversal and variability effects, significant alignment with teachers, divergence caveat.
- Wikipedia "Worked-example effect" and "Cognitive load": unchanged [O].

### Section 3
- Macnamara, Hambrick & Oswald 2014: Europe PMC record of PMID 24986855 and https://en.wikipedia.org/wiki/Deliberate_practice . Corrected: 26%, 21%, 18%, 4%, under 1% confirmed (Psych Sci); "157 effect sizes" is not on either page and was dropped. The unsourced sentence about "stricter re-analyses" was deleted and replaced by the Macnamara et al. 2016 sports follow-up (about 18% overall, about 1% among elite performers) as stated on the Wikipedia page.
- Bjork & Bjork 2011 chapter: the PDF did not load (connection refused). Replaced by the Bjork & Bjork chapter "Introducing Desirable Difficulties Into Practice and Instruction: Obstacles and Opportunities" in *In Their Own Words* (eds. Overson, Hakala, Kordonowy, Benassi; APA Division 2): https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-introducing-desirable-difficulties-into-practice-and-instruction-bjork-and-bjork.pdf (PDF text read). The volume page prints "Division 2, American Psychological Association 2023"; the chapter's own date is not printed, so the note cites the 2023 volume date and not a chapter year (an earlier edit of this note said 2020, which came from in-text citations and was wrong). Confirms the "learner must have the background to respond successfully" condition and the performance-vs-learning point.
- Sans Forgetica: https://collaborate.princeton.edu/en/publications/sans-forgetica-is-not-desirable-for-learning/ . Confirmed: Geller, Davis & Peterson 2020, Memory 28(8), three preregistered experiments, no benefit.

### Section 4
- Kirschner, Sweller & Clark 2006: https://caseresources.hsph.harvard.edu/resource/why-minimal-guidance-during-instruction-does-not-work (title and abstract; this page lists the authors as Sweller, Kirschner, Clark and names no journal) and https://ntnu.no/wiki/download/attachments/8324914/sweller_kirschner_clark_reply_ep07.pdf (the authors' 2007 reply, PDF text read: Kirschner, Sweller & Clark 2006, Educational Psychologist 41, 75-86). Confirmed as written (author order Kirschner, Sweller, Clark was already right); added the venue.
- Hmelo-Silver, Duncan & Chinn 2007: https://scholarship.libraries.rutgers.edu/esploro/outputs/journalArticle/Scaffolding-and-Achievement-in-Problem-Based-and/991031758567904646 . Confirmed (Educ Psychologist 42(2), 99-107).
- Alfieri et al. 2011: https://www.fisme.science.uu.nl/publicaties/literatuur/2011_alfieri_discovery_learning.pdf (PDF text read). Confirmed and made exact: 164 studies; 580 comparisons d = -0.38 (CI -0.44 to -0.31) favouring explicit over unassisted discovery; 360 comparisons d = 0.30 (CI 0.23 to 0.36) favouring enhanced discovery; authors Alfieri, Brooks, Aldrich, Tenenbaum; J Educ Psychol 103(1) (printed on the PDF).
- Strobel & van Barneveld 2009: unchanged [O].
- Chen & Yang 2019: not found on any page that loaded (ScienceDirect 403; not in Europe PMC or ERIC). The PMC link in the original note (PMC10411581) is actually Zhang & Ma 2023, a different paper. Dropped, and replaced by Zhang & Ma: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1202728/full (66 studies, 190 effect sizes, SMD 0.441 overall, 0.650 achievement, 0.389 affective, 0.386 thinking skills, university 0.116, high school 0.720, I2 87.4%).
- Sinha & Kapur 2021: ERIC record https://api.ies.ed.gov/eric/?search=author:%22Sinha%2C%20Tanmay%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=10 and https://phys.org/news/2021-09-productively-wiser.html . Corrected: the abstract says a moderate advantage for problem-solving first, larger under Productive Failure design, weaker or reversed for younger learners and domain-general skills; 53 studies / 166 comparisons confirmed. The earlier specific "conceptual understanding and transfer" claim and the strength of the advantage were removed.
- Celio, Durlak & Dymnicki 2011 and Conway et al. 2009: ERIC API record https://api.ies.ed.gov/eric/?search=title:%22service-learning%22%20AND%20title:%22meta-analysis%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=10 . Corrected: five outcome areas named (attitudes toward self, attitudes toward school and learning, civic engagement, social skills, academic performance), effects 0.27-0.43, J Experiential Education; reflection among associated practices.
- Yorio & Ye 2012: https://www.depts.ttu.edu/servicelearning/EffectsofSLonSocialPersonalCognitiveOutcomes.pdf (PDF text read). Confirmed .34 / .28 / .52 and the four moderators; 40 articles; AMLE 11(1), 9-27. Corrected: the note's claim that skill effects were weaker than attitude effects was withdrawn (cognitive development had the largest effect).
- Authentic tasks (Herrington, Merrill): no loaded support; reworded as an unverified-by-meta-analysis design heuristic with pointers to the verified indirect evidence; the unverified tag is gone.
- Added for the adult-self-learner and novice-open-ended-project gap: Lee & Ko 2015 (https://faculty.washington.edu/ajko/papers/Lee2015EvaluatingGidget.pdf, PDF text read, ICER '15), Wang et al. 2021 (https://arxiv.org/abs/2104.11806), Loksa et al. 2016 (https://faculty.washington.edu/ajko/papers/Loksa2016ProgrammingProblemSolving.pdf, PDF text read, CHI '16), Doo & Zhu (https://www.citedrive.com/en/discovery/a-metaanalysis-of-effects-of-selfdirected-learning-in-online-learning-environments/ for the abstract, and https://api.crossref.org/works/10.1111/jcal.12865 for the journal, J Comput Assist Learn 40(1), online 2023), Sweigart 2026 blog (practitioner, not evidence).

### Section 5
- Bloom 1984: ERIC record https://api.ies.ed.gov/eric/?search=title:%222%20Sigma%20Problem%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 . Confirmed existence, Educational Researcher 1984; the 1 sigma / 2 sigma numbers are confirmed through von Hippel (Education Next page, unchanged [O]).
- Slavin 1987: ERIC record https://api.ies.ed.gov/eric/?search=title:%22Mastery%20Learning%20Reconsidered%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 . Corrected and the conclusion changed: no evidence of effects on standardized measures, generally positive but moderate on experimenter-made measures; Bloom 1987 replied that the review was selective.
- Kulik et al.: ERIC record https://api.ies.ed.gov/eric/?search=title:%22Effectiveness%20of%20Mastery%20Learning%20Programs%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 . Corrected: the paper is Kulik et al. 1990 (RER), 108 evaluations, positive on examination performance; the record gives no effect size, so the earlier "Kulik 1986, about 0.5 SD" was dropped.
- Wikipedia pages (backward design, constructive alignment, Bloom's taxonomy) and von Hippel: unchanged [O].

### Section 6
- Ryan & Deci 2000: Europe PMC record of PMID 11392867. Confirmed (American Psychologist; competence, autonomy, relatedness).
- Bureau et al.: https://research-repository.uwa.edu.au/en/publications/pathways-to-student-motivation-a-meta-analysis-of-antecedents-of-/ . Corrected year to 2022 (RER 92(1), 46-72; online 2021), authors Bureau, Howard, Chong, Guay; 144 studies, over 79,000 students, competence > autonomy > relatedness confirmed.
- Patzak & Zhang 2025: https://selfdeterminationtheory.org/wp-content/uploads/2025/09/2025_PatzakZhang_BlendingTeacher.pdf (PDF text read). Confirmed (Educ Psych Rev 37:17; 94 studies, 110 effect sizes; autonomy support and structure reinforce each other and raise motivation, engagement, need satisfaction).
- Jordan: https://www.irrodl.org/index.php/irrodl/article/view/2112 and https://www.irrodl.org/index.php/irrodl/article/view/1651 . Corrected: the 0.7%-52.1% range and 12.6% median come from Jordan 2015 (IRRODL 16(3)) with 221 MOOCs, not 129; Jordan 2014 gives an average of 6.5%. Correlates confirmed (longer courses lower, auto-graded-only higher, first two weeks critical).
- Kizilcec, Piech & Schneider 2013: https://web.stanford.edu/~cpiech/bio/papers/deconstructingDisengagement.pdf (PDF text read, LAK '13). Confirmed four clusters (completing, auditing, disengaging, sampling), three CS MOOCs.
- arXiv 1711.06349: https://arxiv.org/abs/1711.06349 . Corrected: this is Gardner & Brooks, "Student Success Prediction in MOOCs", a review of 87 studies; it does not contain the Jordan range/median, grit, or self-regulated-learning claims the note attached to it. Kept only: 87-study review, commitment/intention among strongest dropout predictors.
- Kim & Ko 2017: https://faculty.washington.edu/ajko/papers/Kim2017CodingTutorialEvaluation.pdf (PDF text read). Corrected: authors are Ada S. Kim and Amy J. Ko; SIGCSE '17; 30 tutorials; findings confirmed. The note's "tutorials have some evidence of improving learning but little evidence of robust knowledge" comes from the paper's introduction.
- inventwithpython blog: https://inventwithpython.com/blog/tutorial-hell-bad-advice.html . Confirmed as a practitioner post (Al Sweigart, 2026-01-14); stays labelled not evidence.
- Reich & Ruipérez-Valiente 2019: never located; deleted.

### Section 7
- Pollock, Chandler & Sweller 2002: ERIC record https://api.ies.ed.gov/eric/?search=title:%22Assimilating%20complex%20information%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 . Confirmed (Learning and Instruction; four experiments, 83 vocational students/apprentices).
- Part-task meta-analysis: https://api.crossref.org/works/10.1177%2F0018720812451994 . Authors verified: Wickens, Hutchins, Carolan, Cumming; Human Factors 55(2), 461-470 (online 2012); 37 transfer studies. Corrected: the claim "often less effective than whole-task" replaced by the concurrent-vs-sequential finding the abstract states.
- Shute 1996: Crossref confirms Goettl & Shute 1996, J Exp Psychol: Applied 2(3), 227-249, but no loaded page gave a readable abstract (the FSU PDF is a scanned image). Dropped.
- Costa, Miranda & Melo 2022: ERIC record https://api.ies.ed.gov/eric/?search=author:%22Costa%22%20AND%20title:%224C%2FID%22&format=json&fields=title,author,publicationdateyear,source,description,id&rows=5 . Confirmed d = 0.79 and the higher-education moderation (Learning Environments Research). Also added Costa & Miranda 2019.
- 4C/ID book: https://www.routledge.com/Ten-Steps-to-Complex-Learning-A-Systematic-Approach-to-Four-Component-Instructional-Design/vanMerrienboer-Kirschner-Frerejean/p/book/9781032333113 and https://cris.maastrichtuniversity.nl/en/publications/ten-steps-to-complex-learning-a-systematic-approach-to-four-compo/ . Tagged [B], 4th edition 2024. The pages confirm the four components as chapter headings but not the fading-support detail, which is now stated as indirectly supported. The 1997 book is no longer cited.

### Section 8
- He-Yueya et al.: see section 2 (EDM PDF and https://arxiv.org/abs/2403.02795). Confirmed.
- Lu & Wang 2024: https://arxiv.org/abs/2405.11591 . Confirmed as written (title "Generative Students", authors Xinyi Lu and Xu Wang, L@S '24); added the design details (45 GPT-4 students, 20 questions, high correlation with real students).
- EMNLP 2024 Findings paper: https://aclanthology.org/2024.findings-emnlp.663/ . Authors verified (Benedetto, Aradelli, Donvito, Lucchetti, Cappelli, Buttery); corrected the description (prompt for simulating ability levels, poor transfer across models; not about flagging problematic items).
- Research Square survey: https://www.researchsquare.com/article/rs-8148343/v1 . Only a title loaded; dropped.
- Yuan et al. 2026: https://arxiv.org/abs/2601.05473 . Confirmed; added that it is a conceptual synthesis.
- Steiner & Hochweber: https://arxiv.org/abs/2611.13667 . Confirmed and made exact: 61.3% descriptions only, 62.8% reconstruct, 96.3% supplied prerequisites, 98.2% complete knowledge space.
- PersonaPath: https://arxiv.org/abs/2609.18861 . Confirmed 29.5%; corrected: it is accepted to AACL-IJCNLP 2026 (not simply "not peer reviewed"); 44.7% adaptivity ceiling added.
- Zheng et al. 2023: https://arxiv.org/abs/2306.05685 . Confirmed biases and over 80% agreement; NeurIPS 2023 Datasets and Benchmarks.
- Maurya et al.: https://arxiv.org/abs/2412.09416 . Corrected: the abstract confirms the 8-dimension taxonomy (NAACL 2025, MRBench) but does not report LLM-judge agreement with humans; the note's sentence about surface vs subtle pedagogy was moved to sources that do report it.
- Added (b) sources: Li et al. https://arxiv.org/abs/2512.18880 ; Gao, Shen & Li https://aclanthology.org/2026.aimecon-main.69.pdf (PDF text read); He et al. https://arxiv.org/abs/2602.13243 ; Lin et al. https://arxiv.org/abs/2608.08852 .

### Criteria
- Re-checked all 25 criteria against the corrected findings; edits to citations or wording on criteria 2, 6, 7, 11, 12, 16, 19, 20, 22, 23, 24 and 25 and the implementation notes. No criterion was deleted. Criterion 16 (authentic artifact) and 19 (mastery gate) have the weakest support; the numeric thresholds remain design proposals, not literature values.

### Totals
- Sources that carried a search-summary-only or background-knowledge tag, or an "authors not verified" flag, in the original
  note: 41 (counting Jordan, Kizilcec and the arXiv 1711.06349 review as three, and Salden et al. 2010 and the Kulik figure
  separately).
- Verified and now tagged [O] or [B]: 35. Of these, 18 were confirmed as written (some with added detail), 16 were
  corrected, and 1 was replaced by an equivalent loaded source.
- Confirmed (18): Dunlosky et al., Roediger & Karpicke, Cepeda et al., Kalyuga 2007 (abstract level), Hmelo-Silver et al.,
  Alfieri et al., Kirschner et al. (venue added), Salden et al. (authors added), Bloom 1984, Ryan & Deci, Patzak & Zhang,
  Kizilcec et al., Sweigart blog (as a practitioner post), Pollock et al., Costa et al. 2022, the 4C/ID book [B], Zheng
  et al., Lu & Wang.
- Corrected (16): Adesope (no pooled g, no feedback moderator), Brunmair & Richter (word-based and text results), Barbieri
  (55 studies / 43 articles), Macnamara ("157" removed, unsupported sentence replaced), Sinha & Kapur (outcome claim removed,
  effect is moderate), Celio (outcome areas and effect range), Yorio & Ye (skill-vs-attitude claim withdrawn), Slavin (no
  standardized-test effect), Kulik (1990, no 0.5 figure), Bureau (2022, not 2021), Jordan (221 MOOCs, not 129; 2015), Gardner
  & Brooks (arXiv 1711.06349 does not contain the claims attributed to it), Kim & Ko (authors), Wickens et al. (authors
  and finding wording), Benedetto et al. (description), Maurya et al. (no agreement result in the abstract). One further
  correction outside the original scope: PersonaPath was described as not peer reviewed but is accepted to AACL-IJCNLP 2026.
- Replaced (1): the Bjork & Bjork 2011 chapter (did not load) by the Bjork & Bjork chapter in the 2023 APA Division 2
  volume.
- Dropped (6): Chen & Yang 2019 (replaced in the text by Zhang & Ma 2023), the "authentic tasks" meta-analysis claim,
  Reich & Ruipérez-Valiente 2019, Shute 1996, the Research Square survey, and the *Make It Stick* book. Also dropped as
  claims: "157 effect sizes", Kulik "about 0.5 SD", the "stricter re-analyses" sentence, the grit/self-regulation
  attribution to arXiv 1711.06349, and the 1997 4C/ID book citation.
- Added to deepen areas (a) and (b): 13 sources (Zhang & Ma, Lee & Ko, Wang et al., Loksa et al., Doo & Zhu, Conway et al.,
  Kalyuga 2012, Kalyuga/Rikers/Paas 2012, Costa & Miranda 2019, Li et al., Gao et al., He et al., Lin et al.).
- Known limits: Kalyuga et al. 2003 is confirmed at citation level only (Wikipedia); the chapter year of the Bjork & Bjork
  chapter is not printed (the note cites the 2023 volume); the Sinha & Kapur press summary is used only for details the
  ERIC abstract does not give; the earlier-pass [O] pages named in the header were not re-fetched.
