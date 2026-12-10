# claude-cert-web

Public all-in-1 study site for Anthropic Claude certifications. **I (mkmkmkHL) did not write the study content** — this repo only *repacks* it: it mirrors [Amey Thakur's certification site](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (his repo is his website), wraps everything in a custom Stitch-designed shell (dark/light theme, collapsible nav, search, practice engine), and compiles community add-ons on top. Nothing is vendored — every build re-clones the public upstreams listed below, so the original creators' updates flow in automatically (push or nightly rebuild). Run purely for personal study: no ads, no paywall, no commercial or profit agenda. All content and trademarks belong to their respective authors and Anthropic.

Cloned at build time — the original content creators, each credited on the site's Sources page: [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) · [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) · [vkorost/claude-certified-developer-guide](https://github.com/vkorost/claude-certified-developer-guide) · [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) · [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) · [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) · [gwythyr/ccdv-practice-exam](https://github.com/gwythyr/ccdv-practice-exam) · [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) · [evggzzz/ccao-f-guide](https://github.com/evggzzz/ccao-f-guide) · [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) · [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub). If you are one of these authors and would prefer different attribution or removal here, please open an issue.

Five certifications: Associate–F, Developer–F, Developer–P (CCDV-P, effective Nov 2026), Architect–F, Architect–P.

## Content sources (cloned at build time)

| Site path | Source | Track |
|---|---|---|
| `/` + `/guide/` + exam pages + 320-Q bank | [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (base site) | all |
| `/ray-beecham/` + 56 bank Qs | [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) | Associate – Foundations |
| `/vkorost/` | [vkorost/claude-certified-developer-guide](https://github.com/vkorost/claude-certified-developer-guide) (26-chapter CCDV-F book) | Developer – Foundations |
| `/ccdvp/` + 41 bank Qs | [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) (8-domain CCDV-P notes + bank) | Developer – Professional |
| `/paullarionov/` | [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) | Architect – Foundations |
| `/preporato/` + 150 bank Qs | [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) (per-exam guide + practice questions) | all five exams |
| — + 53 bank Qs | [gwythyr/ccdv-practice-exam](https://github.com/gwythyr/ccdv-practice-exam) (questions by Matthew Purcell, domain-weighted CCDV-F set) | Developer – Foundations |
| — + 570 bank Qs | [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) (9 MIT-licensed mock exams, 570 original scenario questions with rationales) | Architect – Foundations & Professional |
| `/evg/` | [evggzzz/ccao-f-guide](https://github.com/evggzzz/ccao-f-guide) (CC BY 4.0, 7-domain CCAO-F study guide, official sources only) | Associate – Foundations |
| `/hamza/` | [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) (MIT, 5 per-domain CCAR-F cheat sheets) | Architect – Foundations |
| `/hub/` | [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub) (**no license — used with attribution**; 160-page CCAR-F lesson library, consumed as the built `gh-pages` branch so generated code snippets are included) | Architect – Foundations |

## Practice question bank — 1,228 unique questions

Regenerated from the fresh clones on **every build** (push + nightly), so it always matches upstream. Questions are **shuffled per session** (order + answer options), and the build **dedupes across all sources** (case/punctuation-insensitive; first source wins), so the same question is never served twice.

| Exam | Qs | Sources |
|---|---|---|
| Associate – Foundations | 166 | Amey 3 mocks + raybeecham + preporato |
| Developer – Foundations | 163 | Amey 3 mocks + gwythyr (M. Purcell) + preporato |
| Developer – Professional | 141 | Amey 3 mocks + pjsofts + preporato |
| Architect – Foundations | 438 | Amey 3 mocks + preporato + utkarsh1agarwal (6 mocks) |
| Architect – Professional | 320 | Amey 3 mocks + preporato + utkarsh1agarwal (3 mocks) |

Assets: `question-bank.json` (Amey, as-is) + `question-bank-ccdvp.json` + `question-bank-extra.json` (converted by `build.py`). Both practice pages merge them.

**Governance: any bank addition ships only via a pull request the owner reviews and merges manually** (quality gates in `CONTEXT.md`: exam-domain aligned, rationale per question, no dumps).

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
| 2026-12-10 05:44 UTC | [4b9baa1](https://github.com/mkmkmkHL/claude-cert-web/commit/4b9baa1f84f7e2088344eb52d8b102fe3272b82c) — Merge pull request #18 from mkmkmkHL/drop-cert-showcase | [production](https://claude-cert-5aedcf3f5-mkmkmk3.vercel.app) |
| 2026-12-10 05:44 UTC | [4020145](https://github.com/mkmkmkHL/claude-cert-web/commit/40201457e19174cc96622102351d18d5712419c9) — Merge pull request #17 from mkmkmkHL/engine-greyout | [production](https://claude-cert-njd6yfyib-mkmkmk3.vercel.app) |
| 2026-12-10 05:20 UTC | [08b1348](https://github.com/mkmkmkHL/claude-cert-web/commit/08b13482430ff3f6a9de9e35d3815d23494d2864) — practice engine: rename modes - Practice / Test / Exam Engine (beta) | [preview](https://claude-cert-5qf3fp6vf-mkmkmk3.vercel.app) |
| 2026-12-10 05:18 UTC | [0845769](https://github.com/mkmkmkHL/claude-cert-web/commit/084576913d4af2beeec43b92b2a52fba380e3620) — home: remove the maintainer's certificates/badges showcase section | [preview](https://claude-cert-a2t907bzi-mkmkmk3.vercel.app) |
| 2026-12-10 05:18 UTC | [606b5f7](https://github.com/mkmkmkHL/claude-cert-web/commit/606b5f79381d505a77830be937840ea71eff8e3f) — engine mode: grey out non-associate tracks until their scenario banks exist | [preview](https://claude-cert-4aiy6tbk7-mkmkmk3.vercel.app) |
| 2026-12-10 05:12 UTC | [606b5f7](https://github.com/mkmkmkHL/claude-cert-web/commit/606b5f79381d505a77830be937840ea71eff8e3f) — engine mode: grey out non-associate tracks until their scenario banks exist | [preview](https://claude-cert-2k9hckm3l-mkmkmk3.vercel.app) |
| 2026-12-10 05:06 UTC | [d29dcab](https://github.com/mkmkmkHL/claude-cert-web/commit/d29dcab3260f04b6d8952b7135ea79375932155a) — deploy log update [skip ci] | [production](https://claude-cert-f3bfnkdzv-mkmkmk3.vercel.app) |
| 2026-12-10 05:04 UTC | [72d059f](https://github.com/mkmkmkHL/claude-cert-web/commit/72d059f22c01ffc8f829576e729b57433cf693c8) — deploy-log: also refresh the README deploy snapshot block [skip ci] | [production](https://claude-cert-6xwm2gl3a-mkmkmk3.vercel.app) |
| 2026-12-10 05:03 UTC | [6085612](https://github.com/mkmkmkHL/claude-cert-web/commit/6085612f3bf599d827a449c8e165a390d4121adf) — deploy log update [skip ci] | [production](https://claude-cert-79h5owyp1-mkmkmk3.vercel.app) |
| 2026-12-10 05:01 UTC | [3d3933a](https://github.com/mkmkmkHL/claude-cert-web/commit/3d3933af6f1486490778fba0841c486fb472f298) — Merge pull request #16 from mkmkmkHL/full-variant-coverage | [production](https://claude-cert-aexfl1fca-mkmkmk3.vercel.app) |
<!-- deploys:end -->

## Private mirrors (GitHub mkmkmkHL, daily `sync-upstream` workflow)

`claude-cert-ameythakur-certifications`, `claude-cert-raybeecham-associate-foundations`, `claude-cert-vkorost-developer-guide`, `claude-cert-paullarionov-architect-foundations`, `claude-cert-preporato-certification-guide`, `claude-cert-pjsofts-developer-professional`, `claude-cert-jakekelley-developer-materials`, `claude-cert-mrkindly-developer`, plus review-holdings for bank candidates under evaluation: `claude-cert-olivieralter-architect-foundations` (77 CCAR-F Qs); wired sources: `claude-cert-gwythyr-ccdv-practice`, `claude-cert-utkarsh-architect-guide`, `claude-cert-evggzzz-ccao-f-guide`, `claude-cert-hamza-architect-cheats`, `claude-cert-laverde97-cert-hub` (main + gh-pages; sync workflow pending a gh token with `workflow` scope). Backups/notes workspace only — the site build clones the PUBLIC upstreams.

**Agents: read `CONTEXT.md` first — full workflow, gotchas, recipes and the bank-governance rule. Log notable changes in `CHANGELOG.md`.**
