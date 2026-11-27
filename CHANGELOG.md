# Changelog — project timeline

Book-keeping log of what changed and why. Newest first. Dates are when work landed on `main`.

## 2026-11-27 — deploy log + question bank 361 → 567 (PR)

- **`deploy-log` workflow**: mirrors Vercel deployments into `DEPLOYS.md` (time · commit link + heading · URL), runs on push + hourly; `vercel.json ignoreCommand` skips rebuilds for log commits.
- **Question bank expansion** (PR, owner-review gate — new rule in CONTEXT.md): `bank_extra()` adds raybeecham's 56 CCAO-F scenario questions and preporato's 150 exam-weighted questions (incl. 32 multi-select) as `question-bank-extra.json`, fetched by both practice pages (5-choice support A–F). Bank per exam now: CCAO-F 166, CCDV-F 110, CCDV-P 71, CCAR-F 110, CCAR-P 110. Home tagline 360+ → 560+.

## 2026-11-27 — Practice Engine beta polish + multi-select

- Practice Engine (`/practice-engine.html`): one-line HUD + tighter question card so question, options and buttons fit without scrolling; question matrix compacted (12-col cells, capped height with inner scroll for big sessions).
- **Multi-select support**: pjsofts' 8 multi-answer CCDV-P items now ship — bank has all 41 CCDV-P questions (was 33). Engine: multi questions get a "Multi-select · all that apply" tag, tap-to-toggle choices + **Check answer** button (exam mode keeps end-scoring); correct set must match exactly. Legacy `/practice.html` stays single-answer and filters multi items out.

## 2026-11-25 — Developer – Professional (CCDV-P) + polish

- **CCDV-P track added** (new Anthropic cert, effective Nov 2026): `pjsofts/claude-certified-developer-guide` wired in as `/ccdvp/` (overview, study plan, cheat sheet, 8 domain notes). Tab appears under **Developer** in the sidebar; will fold in Amey's own pages automatically if/when he adds the track.
- **Practice tests page** (`/practice.html`): pick exam + question count + mode — *Answer mode* (instant right/wrong + rationale) or *Practice quiz* (score, per-domain breakdown and review only at the end, 80% pass line). Serves Amey's 4×80 bank **plus** pjsofts' 33 CCDV-P single-answer questions (8 multi-select skipped).
- pjsofts' bank merged at build time into `/assets/question-bank-ccdvp.json`; `practice.js` fetches and merges both banks.
- Home page: certifications comparison table gained the CCDV-P row (70 items, 120 minutes, $175); "4 Tracks · 320+ Questions" → "5 Tracks · 360+"; "four certifications" → "five"; Amey's **which-certification decision flowchart** (`card-choose-certification.svg`) added above the table (click to zoom).
- Sidebar: categories renamed to the real program structure — **Associate / Developer / Architect** (both Architect paths under one header; old Foundations/Professional labels gone). Hierarchy made clearer: 14px semibold top-level tabs, brand-orange bold section headers, stronger category labels.
- New private mirror `mkmkmkHL/claude-cert-pjsofts-developer-professional` with daily `sync-upstream`.
- Fixed: home CTA text invisible in light mode (`.prose a` was overriding Tailwind text utilities); nav filter now auto-expands collapsed groups while typing.
- All sidebar tabs are collapsible dropdowns (exam tracks, Program guide, course sections); compact default — only the current section auto-expands.

## 2026-11-23 — content sources, dark mode, deploy pipeline

- **Repo created** (`mkmkmkHL/claude-cert-web`) with the Stitch-designed frontend + multi-source build (`build/build.sh` clones upstreams at build time; `build/build.py` converts markdown → styled static site; `vercel.json` → Vercel project `claude-cert-mk`).
- Fixed a broken git link that had been serving an empty deployment (Vercel was pointed at the wrong repo) — rolled back, reconnected, verified push→deploy works.
- **Dark/light theme toggle**: all colors converted to CSS variable tokens (`:root` warm-ivory light / `html[data-theme=dark]` warm charcoal), toggle button in the top bar, persisted in localStorage. Upstream widget CSS (quiz/flashcards/tracker) fixed by mapping its mkdocs `--md-*` variables into the theme.
- **Collapsible navigation**: per-module dropdowns, whole-section collapse by header, later applied to every tab.
- Upstream page lists switched to **dynamic scanning** — new pages Amey adds flow in with no code change.
- **New content sources** cloned at build: `vkorost` CCDV-F book (26 pages) and `preporato` per-exam guides (12 pages, incl. Architect–Professional). ~280 pages total.
- Private mirrors created on `mkmkmkHL` for every source (daily `sync-upstream.yml`). Decision recorded: mirrors + sync workflow kept instead of GitHub forks (functionally equivalent; forks don't auto-update either, and the site always clones upstream fresh).
- `README.md` + `CONTEXT.md` written for agents (workflow, recipes, gotchas).

## Earlier (setup, before this repo)

- Private mirrors of Amey/Ray Beecham/Jake Kelley/mrKindly/paullarionov repos with daily upstream sync.
- First prototype deployed from a clone of Amey's repo; Stitch frontend designed; decision made to keep this dedicated overlay repo instead.
