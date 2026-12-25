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
| `/paullarionov/` + 260 bank Qs | [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) (**no license — attribution only**; guide, practical exam simulator, and his five per-exam question banks) | all five exams |
| `/hamza/` | [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) (MIT, 5 per-domain CCAR-F cheat sheets) | Architect – Foundations |
| `/hub/` (160 pages) | [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub) (**no license — used with attribution**; CCAR-F lesson library, consumed as the built `gh-pages` branch so generated code snippets are included) | Architect – Foundations |
| `/utkarsh/foundations/`, `/utkarsh/professional/` (23 pages) + 570 bank Qs | [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) (MIT, 9 mock exams of original scenario questions with rationales, plus his exam-prep guides: domain deep dives, study plan, cheat sheets) | Architect – Foundations & Professional |

## Practice question bank — 1,788 unique questions

Regenerated from the fresh clones on **every build** (push + nightly), so it always matches upstream. Questions are **shuffled per session** (order + answer options), and the build **dedupes across all sources** (case/punctuation-insensitive; first source wins), so the same question is never served twice.

| Exam | Qs | Sources |
|---|---|---|
| Associate – Foundations | 236 | Amey 3 mocks + raybeecham + preporato + paullarionov (50) |
| Developer – Foundations | 421 | Amey 3 mocks + gwythyr (M. Purcell) + preporato + Breeganzo (180) + paullarionov (50) |
| Developer – Professional | 225 | Amey 3 mocks + pjsofts + preporato + paullarionov (50) |
| Architect – Foundations | 513 | Amey 3 mocks + preporato + utkarsh1agarwal (6 mocks) + paullarionov (60) |
| Architect – Professional | 393 | Amey 3 mocks + preporato + utkarsh1agarwal (3 mocks) + paullarionov (50) |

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
| 2026-12-25 14:09 UTC | [0951edb](https://github.com/mkmkmkHL/claude-cert-web/commit/0951edbfd385c8b9e305762b8fb604ee0ff8b2c7) — deploy log update [skip ci] | [production](https://claude-cert-6c84j74gb-mkmkmk3.vercel.app) |
| 2026-12-25 14:03 UTC | [0951edb](https://github.com/mkmkmkHL/claude-cert-web/commit/0951edbfd385c8b9e305762b8fb604ee0ff8b2c7) — deploy log update [skip ci] | [production](https://claude-cert-288mrm8pe-mkmkmk3.vercel.app) |
| 2026-12-25 06:21 UTC | [f0ea27f](https://github.com/mkmkmkHL/claude-cert-web/commit/f0ea27f9a43f17bfeaac00402c396f88a7b15cec) — deploy log update [skip ci] | [production](https://claude-cert-570peq57g-mkmkmk3.vercel.app) |
| 2026-12-24 23:34 UTC | [7b68a97](https://github.com/mkmkmkHL/claude-cert-web/commit/7b68a9793596cb59e21b7b79408d9c943d45b47a) — deploy log update [skip ci] | [production](https://claude-cert-cgg2jwfbt-mkmkmk3.vercel.app) |
| 2026-12-24 18:54 UTC | [902ccab](https://github.com/mkmkmkHL/claude-cert-web/commit/902ccab73b034fc16e6c8b575c9b8677a9d647dc) — deploy log update [skip ci] | [production](https://claude-cert-7d833pkaa-mkmkmk3.vercel.app) |
| 2026-12-24 14:13 UTC | [93ec987](https://github.com/mkmkmkHL/claude-cert-web/commit/93ec9877d19166b80c6fecc13b2488ee3b67b0a9) — deploy log update [skip ci] | [production](https://claude-cert-hti2wfzbc-mkmkmk3.vercel.app) |
| 2026-12-24 13:25 UTC | [93ec987](https://github.com/mkmkmkHL/claude-cert-web/commit/93ec9877d19166b80c6fecc13b2488ee3b67b0a9) — deploy log update [skip ci] | [production](https://claude-cert-omy03c4ll-mkmkmk3.vercel.app) |
| 2026-12-24 13:23 UTC | [e1303bd](https://github.com/mkmkmkHL/claude-cert-web/commit/e1303bd1419ea804c1d8e5e989d6e7a1137f69d1) — Merge pull request #25 from mkmkmkHL/bank-2026-12-22-banks-and-guides | [production](https://claude-cert-m44mbpwlv-mkmkmk3.vercel.app) |
| 2026-12-24 11:40 UTC | [0f6a664](https://github.com/mkmkmkHL/claude-cert-web/commit/0f6a6643f00a5633ecc1bfc8eba96ea754583517) — deploy log update [skip ci] | [production](https://claude-cert-c909tvujb-mkmkmk3.vercel.app) |
| 2026-12-24 03:26 UTC | [8f3824e](https://github.com/mkmkmkHL/claude-cert-web/commit/8f3824e8237f076eb9648c930088b5250b38f1b2) — deploy log update [skip ci] | [production](https://claude-cert-n0ie6346u-mkmkmk3.vercel.app) |
<!-- deploys:end -->

## Private mirrors (GitHub mkmkmkHL, daily `sync-upstream` workflow)

`claude-cert-ameythakur-certifications`, `claude-cert-raybeecham-associate-foundations`, `claude-cert-vkorost-developer-guide` (frozen: upstream went private 2026-12, its sync workflow is disabled), `claude-cert-paullarionov-architect-foundations`, `claude-cert-preporato-certification-guide`, `claude-cert-pjsofts-developer-professional`, `claude-cert-jakekelley-developer-materials`, `claude-cert-mrkindly-developer`, plus review-holdings for bank candidates under evaluation: `claude-cert-olivieralter-architect-foundations` (77 CCAR-F Qs); wired sources: `claude-cert-gwythyr-ccdv-practice`, `claude-cert-utkarsh-architect-guide`, `claude-cert-evggzzz-ccao-f-guide`, `claude-cert-hamza-architect-cheats`, `claude-cert-laverde97-cert-hub` (main + gh-pages). Backups/notes workspace only — the site build clones the PUBLIC upstreams.

**Agents: read [NOTES.md](NOTES.md) first** — per-certification inventory, bank governance, recipes and the gotchas. Docs are split by audience, not by topic: `NOTES.md` = how it is maintained (the only place maintenance facts go), `CHANGELOG.md` = what changed and why, `DEPLOYS.md` = generated deployment history, `build/DESIGN.md` = UI tokens. This file is the public front page.

<!-- 2026-12-14: vkorost/claude-certified-developer-guide removed from this site and from the build. The author relicensed the repository to All rights reserved; its pages are no longer cloned or published. The last CC BY-NC-SA chapters (upstream commit 0ece959) are vendored under `vendor/vkorost/` and served as a frozen archive with a banner on every page: not cloned, not updated, credited to the author. `vendor/vkorost/PROVENANCE.md` lists the exact steps to take it back down. The private mirror stays for the record with its sync workflow disabled. -->
