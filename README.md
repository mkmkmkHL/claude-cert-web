# claude-cert-web

Public all-in-1 study site for Anthropic Claude certifications. **I (mkmkmkHL) did not write the study content** — this repo only *repacks* it: it mirrors [Amey Thakur's certification site](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (his repo is his website), wraps everything in a custom Stitch-designed shell (dark/light theme, collapsible nav, search, practice engine), and compiles community add-ons on top. Nothing is vendored — every build re-clones the public upstreams listed below, so the original creators' updates flow in automatically (push or nightly rebuild). Run purely for personal study: no ads, no paywall, no commercial or profit agenda. All content and trademarks belong to their respective authors and Anthropic.

Cloned at build time — the original content creators, each credited on the site's Sources page: [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) · [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) · [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) · [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) · [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) · [gwythyr/ccdv-practice-exam](https://github.com/gwythyr/ccdv-practice-exam) · [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) · [evggzzz/ccao-f-guide](https://github.com/evggzzz/ccao-f-guide) · [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) · [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub) · [CorporateChittyChat/claude-certification-prep](https://github.com/CorporateChittyChat/claude-certification-prep) · [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) · vkorost/claude-certified-developer-guide (archived: licence withdrawn upstream, we serve his last open snapshot from `vendor/vkorost/`). If you are one of these authors and would prefer different attribution or removal here, please open an issue.

Five certifications: Associate–F, Developer–F, Developer–P (CCDV-P, effective Nov 2026), Architect–F, Architect–P.

## Content sources (cloned at build time)

| Site path | Source | Track |
|---|---|---|
| `/` + `/guide/` + exam pages + 320-Q bank | [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (base site) | all |
| `/ray-beecham/` + 56 bank Qs | [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) | Associate – Foundations |
| `/ccdvp/` + 41 bank Qs | [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) (8-domain CCDV-P notes + bank) | Developer – Professional |
| `/paullarionov/` | [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) | Architect – Foundations |
| `/preporato/` + 150 bank Qs | [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) (per-exam guide + practice questions) | all five exams |
| — + 53 bank Qs | [gwythyr/ccdv-practice-exam](https://github.com/gwythyr/ccdv-practice-exam) (questions by Matthew Purcell, domain-weighted CCDV-F set) | Developer – Foundations |
| — + 570 bank Qs | [utkarsh1agarwal/claude-architect-exam-guide](https://github.com/utkarsh1agarwal/claude-architect-exam-guide) (9 MIT-licensed mock exams, 570 original scenario questions with rationales) | Architect – Foundations & Professional |
| `/evg/` | [evggzzz/ccao-f-guide](https://github.com/evggzzz/ccao-f-guide) (CC BY 4.0, 7-domain CCAO-F study guide, official sources only) | Associate – Foundations |
| `/hamza/` | [hamzafarooq/claude-certified-architect](https://github.com/hamzafarooq/claude-certified-architect) (MIT, 5 per-domain CCAR-F cheat sheets) | Architect – Foundations |
| `/hub/` | [Laverde97/claude-certification-hub](https://github.com/Laverde97/claude-certification-hub) (**no license — used with attribution**; 160-page CCAR-F lesson library, consumed as the built `gh-pages` branch so generated code snippets are included) | Architect – Foundations |

## Practice question bank — 1,427 unique questions

Regenerated from the fresh clones on **every build** (push + nightly), so it always matches upstream. Questions are **shuffled per session** (order + answer options), and the build **dedupes across all sources** (case/punctuation-insensitive; first source wins), so the same question is never served twice.

| Exam | Qs | Sources |
|---|---|---|
| Associate – Foundations | 169 | Amey 3 mocks + raybeecham + preporato |
| Developer – Foundations | 351 | Amey 3 mocks + gwythyr (M. Purcell) + preporato + Breeganzo (180) |
| Developer – Professional | 141 | Amey 3 mocks + pjsofts + preporato |
| Architect – Foundations | 446 | Amey 3 mocks + preporato + utkarsh1agarwal (6 mocks) |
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
| 2026-12-13 03:01 UTC | [73b4c16](https://github.com/mkmkmkHL/claude-cert-web/commit/73b4c16f7e44ac508d251e3e9b8362fa754d3987) — deploy log update [skip ci] | [production](https://claude-cert-6rsvhmv7s-mkmkmk3.vercel.app) |
| 2026-12-12 22:34 UTC | [ec0fe2f](https://github.com/mkmkmkHL/claude-cert-web/commit/ec0fe2fe57f731f5c1de1e3f593d65a3664a28ec) — deploy log update [skip ci] | [production](https://claude-cert-1dmsus14h-mkmkmk3.vercel.app) |
| 2026-12-12 11:14 UTC | [ec0fe2f](https://github.com/mkmkmkHL/claude-cert-web/commit/ec0fe2fe57f731f5c1de1e3f593d65a3664a28ec) — deploy log update [skip ci] | [production](https://claude-cert-jqra97wus-mkmkmk3.vercel.app) |
| 2026-12-11 23:49 UTC | [d6cf476](https://github.com/mkmkmkHL/claude-cert-web/commit/d6cf476288cb11bd5cdec6079e73da6cb6d7aeae) — deploy log update [skip ci] | [production](https://claude-cert-gi9lwd895-mkmkmk3.vercel.app) |
| 2026-12-11 21:01 UTC | [d6cf476](https://github.com/mkmkmkHL/claude-cert-web/commit/d6cf476288cb11bd5cdec6079e73da6cb6d7aeae) — deploy log update [skip ci] | [production](https://claude-cert-atiu7f4an-mkmkmk3.vercel.app) |
| 2026-12-11 12:56 UTC | [d47612c](https://github.com/mkmkmkHL/claude-cert-web/commit/d47612c3d062e10dc30b228074df669e8ab9327b) — deploy log update [skip ci] | [production](https://claude-cert-q7rhsr1lx-mkmkmk3.vercel.app) |
| 2026-12-11 12:54 UTC | [b32aa1c](https://github.com/mkmkmkHL/claude-cert-web/commit/b32aa1c52055f6549cea0bc0caaac0edd805f997) — Merge pull request #22 from mkmkmkHL/full-bank-adaptation | [production](https://claude-cert-ccuotvtgi-mkmkmk3.vercel.app) |
| 2026-12-11 12:53 UTC | [0a0a3da](https://github.com/mkmkmkHL/claude-cert-web/commit/0a0a3dac3eee528675db323a2779b790043b37a4) — exam engine: scenario coverage for 100% of Associate bank (166/166), 22 items with adapted options | [preview](https://claude-cert-8aig1nzhu-mkmkmk3.vercel.app) |
| 2026-12-11 12:47 UTC | [2fa6966](https://github.com/mkmkmkHL/claude-cert-web/commit/2fa6966982fda2404ff98b3371e515c73db6a2ee) — deploy log update [skip ci] | [production](https://claude-cert-kxufbdb6l-mkmkmk3.vercel.app) |
| 2026-12-11 12:47 UTC | [1938ee8](https://github.com/mkmkmkHL/claude-cert-web/commit/1938ee865e760db199bf0d0a1e0761a534698662) — Merge pull request #21 from mkmkmkHL/adapted-options | [production](https://claude-cert-bcb06823s-mkmkmk3.vercel.app) |
<!-- deploys:end -->

## Private mirrors (GitHub mkmkmkHL, daily `sync-upstream` workflow)

`claude-cert-ameythakur-certifications`, `claude-cert-raybeecham-associate-foundations`, `claude-cert-vkorost-developer-guide` (frozen: upstream went private 2026-12, its sync workflow is disabled), `claude-cert-paullarionov-architect-foundations`, `claude-cert-preporato-certification-guide`, `claude-cert-pjsofts-developer-professional`, `claude-cert-jakekelley-developer-materials`, `claude-cert-mrkindly-developer`, plus review-holdings for bank candidates under evaluation: `claude-cert-olivieralter-architect-foundations` (77 CCAR-F Qs); wired sources: `claude-cert-gwythyr-ccdv-practice`, `claude-cert-utkarsh-architect-guide`, `claude-cert-evggzzz-ccao-f-guide`, `claude-cert-hamza-architect-cheats`, `claude-cert-laverde97-cert-hub` (main + gh-pages). Backups/notes workspace only — the site build clones the PUBLIC upstreams.

**Agents: read `CONTEXT.md` first — full workflow, gotchas, recipes and the bank-governance rule. Log notable changes in `CHANGELOG.md`.**

<!-- 2026-12-14: vkorost/claude-certified-developer-guide removed from this site and from the build. The author relicensed the repository to All rights reserved; its pages are no longer cloned or published. The last CC BY-NC-SA chapters (upstream commit 0ece959) are vendored under `vendor/vkorost/` and served as a frozen archive with a banner on every page: not cloned, not updated, credited to the author. `vendor/vkorost/PROVENANCE.md` lists the exact steps to take it back down. The private mirror stays for the record with its sync workflow disabled. -->
