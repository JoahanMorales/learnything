# PROJECT · learnything.ai (marathon mode)

> The project constitution. Humans change it by reviewed PR. uak reads the last block from the remote `main`.

## Purpose
Anyone who wants to learn a subject (a university course, a skill such as infrastructure, a hobby) enters it as a name,
a syllabus or photos of class material, and chooses languages, resource formats (video, article, book, course), budget
and depth/pace. learnything builds a sequenced roadmap whose every step links to real, verified, well-reviewed
resources that never repeat content across steps, then tracks progress with a daily habit loop. Roadmaps other people
generated can be reused, rated and forked.
Outcome: a learner gets a roadmap they would trust over one they assembled themselves, at a cost of cents per roadmap.
Spanish first (Latin America), then global. Market, legal and cost research: `docs/research/`.

## Non-negotiable principles
1. Secure and private by default: least privilege, personal data encrypted and minimized; uploaded syllabi and photos
   are used only to build that user's roadmap and are deleted after processing.
2. Nothing reaches `main` without green CI and the owner's approval.
3. Every decision that is costly to reverse has an ADR (`docs/adr/`).
4. Every resource link in a roadmap comes from a retrieved and verified candidate, never from model text. No invented
   URLs, ever.
5. Third-party resources stay free to view: no paywall in front of embedded YouTube videos or affiliate links (YouTube
   Developer Policies III.F.3.a, Amazon Associates app policy). Paid plans charge for what the AI and tracking add.
6. Organic ranking is decided by quality and learner data only. Sponsored items are labeled on the item itself and the
   ranking factors are published.
7. Quality is measured, not asserted: the roadmap generator ships only when it passes the eval suite in `evals/`.

## Non-functional requirements (measurable)
Proposed targets until the MVP spec (`/uak-spec`) fixes them.
| Attribute | Target | Measured by |
|---|---|---|
| Roadmap quality | eval score ≥ 90 % of the agent baseline on the held-out topics | `evals/` runs |
| Dead links | 0 % at generation; < 2 % at any time on published roadmaps | link checker job |
| Repetition | 0 duplicate resources and no repeated concept across steps | `evals/` checks |
| Generation cost | ≤ 0.05 USD of model spend per new roadmap; ≤ 0.01 USD per reused one | per-step usage log |
| Latency | a new roadmap in < 120 s; a reused one in < 5 s | job timings |
| Frontend | initial JS < 200 KB · LCP < 2.5 s | Lighthouse CI |
| Coverage | every API route and every pipeline stage has a test | CI |

## Environments and ownership
| Env | URL | Deploys | Secrets in |
|---|---|---|---|
| dev | localhost | — | `.env` (git-ignored) |
| prod | learnything.ai (domain not bought yet) | a human, via a semver release | to be decided (ADR) |

CODEOWNERS: `* → @JoahanMorales` · On-call: the owner · Runbook: `docs/runbook.md` (once something is deployed).

## Executable config
```text
Mode: marathon
Backlog-Proposed-Epoch: 0
Backlog-Approved: yes
Autonomy: yes
Auto-Merge: no
Review-Mode: claims
Plan-Channel: main
Freeze-Epoch: 0
Lease-Seconds: 14400
Review-Lease-Seconds: 86400
Events-Per-Session: 150
Checkpoint-Percent: 60
Merge-Lease-Seconds: 1800
Merge-Wait-Seconds: 180
Max-Parallel-Subagents: 3
Opus-Subagents-Per-Session: 4
Pace: auto
Subagent-Hard-Cap: 4
Strong-Hard-Cap: 4
Subagents-Per-Session: 30
Subagents-Per-Machine: 6
Subagent-Burst-Per-Minute: 6
Max-Worktree-Agents: 4
Blackbox: on
Live-URL: -
Additive-Paths: -
Test-First: yes
```
