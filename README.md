# claude-cert-web

Public all-in-1 study site for Anthropic Claude certifications. **I (mkmkmkHL) did not write the study content** — this repo only *repacks* it: it mirrors [Amey Thakur's certification site](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (his repo is his website), wraps everything in a custom Stitch-designed shell (dark/light theme, collapsible nav, search, practice engine), and compiles community add-ons on top. Nothing is vendored — every build re-clones the public upstreams listed below, so the original creators' updates flow in automatically (push or nightly rebuild). Run purely for personal study: no ads, no paywall, no commercial or profit agenda. All content and trademarks belong to their respective authors and Anthropic.

Cloned at build time — the original content creators, each credited on the site's Sources page: [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) · [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) · [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) · [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) · [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) · [gwythyr/ccdv-practice-exam](https://github.com/gwythyr/ccdv-practice-exam) · [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) · [evggzzz/ccao-f-guide](https://github.com/evggzzz/ccao-f-guide) · [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) · [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub) · [CorporateChittyChat/claude-certification-prep](https://github.com/CorporateChittyChat/claude-certification-prep) · [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) · vkorost/claude-certified-developer-guide (archived: licence withdrawn upstream, we serve his last open snapshot from `vendor/vkorost/`). If you are one of these authors and would prefer different attribution or removal here, please open an issue.

Five certifications: Associate–F, Developer–F, Developer–P (CCDV-P, effective Nov 2026), Architect–F, Architect–P.

## Content sources (cloned at build time)

Grouped by certification — the same grouping the site's navigation and its per-certification pages use.
Pages listed are what that source contributes; what the build does with each one is in [NOTES.md](NOTES.md).

| Site path | Source | Certification |
|---|---|---|
| `/` + `/guide/` + all exam pages + 510 bank Qs | [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (base site) | all five |
| `/preporato/` + 150 bank Qs | [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) (per-exam guide + practice questions) | all five |
| `/certprep/` (85 pages) | [CorporateChittyChat/claude-certification-prep](https://github.com/CorporateChittyChat/claude-certification-prep) (CC BY-NC-SA 4.0, per-track guides, logistics and mocks for the Dec 2026 blueprints) | all five |
| `/ray-beecham/` (178 pages) + 56 bank Qs | [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) | Associate – Foundations |
| `/evg/` | [evggzzz/ccao-f-guide](https://github.com/evggzzz/ccao-f-guide) (CC BY 4.0, 7-domain CCAO-F study guide, official sources only) | Associate – Foundations |
| `/vkorost/` (28 chapters) | vkorost/claude-certified-developer-guide (**archived**: relicensed upstream, served as a frozen CC BY-NC-SA snapshot from `vendor/vkorost/`) | Developer – Foundations |
| — + 53 bank Qs | [gwythyr/ccdv-practice-exam](https://github.com/gwythyr/ccdv-practice-exam) (**no license — attribution only**; questions by Matthew Purcell, domain-weighted CCDV-F set) | Developer – Foundations |
| — + 180 bank Qs | [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) (MIT, original CCDV-F questions with per-distractor notes) | Developer – Foundations |
| `/ccdvp/` (11 pages) + 41 bank Qs | [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) (8-domain CCDV-P notes + bank) | Developer – Professional |
| `/paullarionov/` | [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) (guide + practical exam simulator) | Architect – Foundations |
| `/hamza/` | [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) (MIT, 5 per-domain CCAR-F cheat sheets) | Architect – Foundations |
| `/hub/` (160 pages) | [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub) (**no license — used with attribution**; CCAR-F lesson library, consumed as the built `gh-pages` branch so generated code snippets are included) | Architect – Foundations |
| — + 570 bank Qs | [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) (MIT, 9 mock exams of original scenario questions with rationales) | Architect – Foundations & Professional |

## Practice question bank — 1,528 unique questions

Regenerated from the fresh clones on **every build** (push + nightly), so it always matches upstream. Questions are **shuffled per session** (order + answer options), and the build **dedupes across all sources** (case/punctuation-insensitive; first source wins), so the same question is never served twice.

| Exam | Qs | Sources |
|---|---|---|
| Associate – Foundations | 186 | Amey 3 mocks + raybeecham + preporato |
| Developer – Foundations | 371 | Amey 3 mocks + gwythyr (M. Purcell) + preporato + Breeganzo (180) |
| Developer – Professional | 175 | Amey 3 mocks + pjsofts + preporato |
| Architect – Foundations | 453 | Amey 3 mocks + preporato + utkarsh1agarwal (6 mocks) |
| Architect – Professional | 343 | Amey 3 mocks + preporato + utkarsh1agarwal (3 mocks) |

Assets: `question-bank.json` (Amey, as-is) + `question-bank-ccdvp.json` + `question-bank-extra.json` (converted by `build.py`). Both practice pages merge them.

**Governance: any bank addition ships only via a pull request the owner reviews and merges manually** (quality gates in [NOTES.md](NOTES.md): exam-domain aligned, rationale per question, no dumps).

## Practice

- `/practice-engine.html` — the practice page: exam-workstation UI with one-line HUD, timer, flags, question matrix (capped height), Domain Readiness meters, explanations panel; supports **multi-select** items (toggle choices + Check answer; exact-set grading); Answer mode marks instantly, exam mode scores at the end (80% pass line, per-domain breakdown).
- `/practice.html` — deprecated 2026-12-01, redirects to the engine (kept for old bookmarks).

## How it works

- `build/build.sh` — venv, clone upstreams (`_amey/_ray/_vk/_pau/_pre/_ccdvp/_gw/_ut/_evg/_hamza`, plus `_hub` at its `gh-pages` branch), run Amey's `assemble.sh`, run `build/build.py`.
- `build/build.py` — converts every .md to HTML in the shared shell, builds nav/sidebar (collapsible sections), home page from `build/home_body.html`, converts the extra question banks + dedupes. Exam/guide page lists are scanned dynamically: new upstream pages appear with no code change.
- Theming: design tokens as CSS variables in `build/site.css` (`:root` light, `html[data-theme=dark]` warm charcoal); toggle in the top bar; `build/tw.js` maps Tailwind colors to the tokens. Design spec: `build/DESIGN.md`.
- `vercel.json` — `bash build/build.sh`, output `_site/`; `ignoreCommand` skips rebuilds for deploy-log commits.

## Deploy & history log

Vercel project `claude-cert-mk` ← git integration, production = `main`. Push to main → live in ~1 min. Nightly `.github/workflows/daily-rebuild.yml` fires the Vercel deploy hook to refresh upstream content. `.github/workflows/deploy-log.yml` mirrors every Vercel deployment into [DEPLOYS.md](DEPLOYS.md) and refreshes the snapshot below (needs repo secret `DEPLOYLOG` = Vercel API token).

<!-- deploys:begin -->

Latest deployments (full history: [DEPLOYS.md](DEPLOYS.md)):

| When | Commit | Target / URL |
|---|---|---|
| 2026-12-22 16:56 UTC | [6b39071](https://github.com/mkmkmkHL/claude-cert-web/commit/6b39071dbc1845d664f0c8f06bf55d093bc5b740) — deploy log update [skip ci] | [production](https://claude-cert-j805m6mso-mkmkmk3.vercel.app) |
| 2026-12-22 14:27 UTC | [991d2df](https://github.com/mkmkmkHL/claude-cert-web/commit/991d2dfc7c4c8321c3f80c8d00ca80ada351127f) — deploy log update [skip ci] | [production](https://claude-cert-qb3jfzgpb-mkmkmk3.vercel.app) |
| 2026-12-22 11:31 UTC | [0af4d4a](https://github.com/mkmkmkHL/claude-cert-web/commit/0af4d4adbc01cdfb42ea76f812c4fdf73378261b) — Harvest paullarionov's five banks and publish utkarsh's study guides | [preview](https://claude-cert-q8vw71mlm-mkmkmk3.vercel.app) |
| 2026-12-22 09:06 UTC | [991d2df](https://github.com/mkmkmkHL/claude-cert-web/commit/991d2dfc7c4c8321c3f80c8d00ca80ada351127f) — deploy log update [skip ci] | [production](https://claude-cert-l09dmp4lx-mkmkmk3.vercel.app) |
| 2026-12-22 01:35 UTC | [ab3326b](https://github.com/mkmkmkHL/claude-cert-web/commit/ab3326b7f93b4056959c3b0f69c9832d460b6d80) — deploy log update [skip ci] | [production](https://claude-cert-4v7pxa9n8-mkmkmk3.vercel.app) |
| 2026-12-22 01:05 UTC | [68750fd](https://github.com/mkmkmkHL/claude-cert-web/commit/68750fd9c16a8021795eb8472184dcb8d26e71ab) — deploy log update [skip ci] | [production](https://claude-cert-br0brie6k-mkmkmk3.vercel.app) |
| 2026-12-22 01:04 UTC | [8114331](https://github.com/mkmkmkHL/claude-cert-web/commit/8114331fe92c0a257ce77477de8056b7e80586c8) — Merge pull request #24 from mkmkmkHL/bank-refresh-2026-12-22 | [production](https://claude-cert-b0jidfzxz-mkmkmk3.vercel.app) |
| 2026-12-21 19:10 UTC | [128c9a3](https://github.com/mkmkmkHL/claude-cert-web/commit/128c9a36e0c8638e62ff981f0df9df213d2e1b5b) — deploy log update [skip ci] | [production](https://claude-cert-ffq0s3l01-mkmkmk3.vercel.app) |
| 2026-12-21 17:52 UTC | [4ec986b](https://github.com/mkmkmkHL/claude-cert-web/commit/4ec986bd91759940d44c240eae586fc15e1fe801) — Refresh the bank to 1,528 and stop flavouring attaching to the wrong question | [preview](https://claude-cert-7b5el60ej-mkmkmk3.vercel.app) |
| 2026-12-21 15:55 UTC | [1c93596](https://github.com/mkmkmkHL/claude-cert-web/commit/1c93596cf5bf2c4ca6b253173e4792452d6651de) — deploy log update [skip ci] | [production](https://claude-cert-ej5zrf0p4-mkmkmk3.vercel.app) |
<!-- deploys:end -->

## Private mirrors (GitHub mkmkmkHL, daily `sync-upstream` workflow)

`claude-cert-ameythakur-certifications`, `claude-cert-raybeecham-associate-foundations`, `claude-cert-vkorost-developer-guide` (frozen: upstream went private 2026-12, its sync workflow is disabled), `claude-cert-paullarionov-architect-foundations`, `claude-cert-preporato-certification-guide`, `claude-cert-pjsofts-developer-professional`, `claude-cert-jakekelley-developer-materials`, `claude-cert-mrkindly-developer`, plus review-holdings for bank candidates under evaluation: `claude-cert-olivieralter-architect-foundations` (77 CCAR-F Qs); wired sources: `claude-cert-gwythyr-ccdv-practice`, `claude-cert-utkarsh-architect-guide`, `claude-cert-evggzzz-ccao-f-guide`, `claude-cert-hamza-architect-cheats`, `claude-cert-laverde97-cert-hub` (main + gh-pages). Backups/notes workspace only — the site build clones the PUBLIC upstreams.

**Agents: read [NOTES.md](NOTES.md) first** — per-certification inventory, bank governance, recipes and the gotchas. Docs are split by audience, not by topic: `NOTES.md` = how it is maintained (the only place maintenance facts go), `CHANGELOG.md` = what changed and why, `DEPLOYS.md` = generated deployment history, `build/DESIGN.md` = UI tokens. This file is the public front page.

<!-- 2026-12-14: vkorost/claude-certified-developer-guide removed from this site and from the build. The author relicensed the repository to All rights reserved; its pages are no longer cloned or published. The last CC BY-NC-SA chapters (upstream commit 0ece959) are vendored under `vendor/vkorost/` and served as a frozen archive with a banner on every page: not cloned, not updated, credited to the author. `vendor/vkorost/PROVENANCE.md` lists the exact steps to take it back down. The private mirror stays for the record with its sync workflow disabled. -->
