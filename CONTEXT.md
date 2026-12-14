# CONTEXT — how this site is built, deployed, and maintained

Audience: a human or AI agent picking this repo up cold. Read README.md first, this file second, `build/DESIGN.md` before touching any UI. `CHANGELOG.md` holds the project timeline — append an entry whenever you ship a notable change.

## What this is

An "all-in-1 learning station" for Claude certification study. The repo itself contains NO content pages — it contains a build pipeline that clones several public upstream repos at build time, converts their Markdown into one styled static site (`_site/`), and Vercel serves it.

Design philosophy: **overlay over Amey's site**. `Amey-Thakur/CLAUDE-CERTIFICATIONS` is the base — its repo is effectively its own website, and we mirror it faithfully while our shell (Stitch design, nav, search, theme) wraps it. Additional repos (Ray Beecham, paullarionov, future ones) are add-ons compiled on top. Amey keeps updating his repo; every build (push or nightly) re-clones him fresh, and `build.py` scans his exam/guide directories dynamically, so pages he adds appear without code changes. Never fork or vendor his content.

## Repo / account topology

| Thing | Where | Role |
|---|---|---|
| This repo | `mkmkmkHL/claude-cert-web` (PUBLIC since 2026-12-08, branch `main`) | Frontend + build pipeline. Connected to Vercel. |
| Vercel project | `claude-cert-mk` (team `mkmkmk3`, user `mkwork1994-8428`, id `prj_vvbqTix9TtvBdO8TRsBf47i04Urb`) | Auto-builds on every push to `main`. |
| Production URLs | `claude-cert-mk-mkmkmk3.vercel.app`, `claude-cert-theta.vercel.app` | Same deployment. |
| Content sources (public, cloned at build time) | see table below | Input content. |
| **Changed 2026-12-14**: `vkorost/claude-certified-developer-guide` (CCDV-F book) went private and relicensed to All rights reserved. `/vkorost/*` is now served from the **vendored frozen archive** `vendor/vkorost/` (upstream commit `0ece959`, the last CC BY-NC-SA state): not cloned by `build.sh`, never updated, banner on every page. Removal steps in `vendor/vkorost/PROVENANCE.md`. |
| Private mirrors (GitHub `mkmkmkHL/claude-cert-*`) | each has `sync-upstream.yml` (daily merge from upstream) | Backups/notes workspace (ameythakur, raybeecham, vkorost, paullarionov, preporato, pjsofts-developer-professional, jakekelley, mrkindly, gwythyr-ccdv-practice, utkarsh-architect-guide, evggzzz-ccao-f-guide, hamza-architect-cheats, laverde97-cert-hub, + review-holding olivieralter-architect-foundations). The site does NOT read them — it clones the public upstreams (Vercel cannot clone private repos anonymously). |
| Superseded repo | `mkmkmkHL/claude-cert-website` | Older copy of this pipeline. Delete when no longer needed. |

## Content sources (fetched fresh on every build)

| Site path | Upstream repo | Notes |
|---|---|---|
| `/guide/…` (53 pages + quiz/flashcard/tracker widgets) | `Amey-Thakur/CLAUDE-CERTIFICATIONS` | Base site. Assembled via upstream's own `.github/pages/assemble.sh` into `site-src/`, then converted. Exam + guide page lists are SCANNED dynamically — new upstream .md files appear automatically. |
| `/ray-beecham/…` (189 pages, 13 nav groups) | `raybeecham/claude-certified-associate-foundations` | MkDocs-materials style markdown, converted directly. Its `data/questions.json` (56 scenario questions, CCAO-F, per-module domains) → practice bank via `bank_extra()`. |
| `/vkorost/…` (28 pages) | *vendored*: `vendor/vkorost/book/chapters/*.md` (upstream `0ece959`) | CCDV-F book, frozen archive of the last openly licensed state; `VK` points at the repo copy, `vk_groups()` unchanged. No upstream clone. |
| `/paullarionov/…` (single long guide + TOC) | `paullarionov/claude-certified-architect` | Only `guide_en.md` + `README.md`; translations skipped. |
| `/preporato/…` (12 pages) | `preporato/claude-certification-guide` | Per-exam dirs `ccao-f, ccdv-f, cca-f (=Architect-F), ccar-p`: guide + practice questions. The five `practice-questions.md` files (150 Qs, incl. multi-select, exam-weighted domains) are parsed by `bank_extra()` into the practice bank. |
| `/ccdvp/…` (11 pages) | `pjsofts/claude-certified-developer-guide` | CCDV-P (new track, effective Nov 2026): overview/study-plan/cheatsheet + 8 domain notes. Its `exam/questions.json` (all 41 items, incl. 8 multi-select flagged `multi` + `answers`) is converted at build into `/assets/question-bank-ccdvp.json`; Practice Engine is the single practice page (multi-select supported) — deprecated 2026-12-01: `/practice.html` is now a redirect stub; engine is primary, no longer beta. |
| `/evg/…` (1 page) | `evggzzz/ccao-f-guide` | CCAO-F 7-domain study guide (CC BY 4.0), `guide.md` only (skip `.ja` translations). Shown under the "Cheat sheets & study" nav tab. |
| `/hamza/…` (5 pages) | `hamzafarooq/claude-certified-architect` | CCAR-F per-domain cheat sheets (MIT), `cheat-sheet/domain1-5.md`, labels parsed from H1. Shown under the "Cheat sheets & study" nav tab. |
| `/certprep/…` (58 pages) | `CorporateChittyChat/claude-certification-prep` | CC BY-NC-SA 4.0. Per-track dirs (`ccao-f, ccdv-f, ccdv-p, ccar-f, ccar-p`): README / exam-logistics / exam-tips / `domains/*.md` / `practice/*.md`. `ccprep_groups()` walks each track, `certprep/<track>/<path>.html`, nav block under Developer–Foundations. Current for the 7 Dec 2026 blueprints. |
| (bank only) | `Breeganzo/CCDV-F-Preparation` | MIT. `data/questions-*.js`: 180 original CCDV-F questions (8 blueprint domains + supplement, 171 single + 9 multi), each with `why`, per-distractor notes and a doc link. `brz_items()` parses stem/opts/correct (index-based) into the bank; blueprint weights in its headers are pre-Dec-2026 and are not used. |
| `/hub/…` (160 pages) | `Laverde97/claude-certification-hub` | CCAR-F lesson library, no license → attribution only. Consumed as the BUILT `gh-pages` branch (`git clone --branch gh-pages`): source .qmd files pull 400+ code includes from a `_generated/` tree that is not committed, so only the rendered pages are complete. `read_hub()` extracts `<main class="content">`, strips quarto chrome/scripts, rewrites `/…` links under `/hub/`; `hub_groups()` = one nav group per exam domain. Upstream regenerates gh-pages on their side → nightly picks changes up. |

Total 526 pages (2026-12-14). Five certifications now: Associate–F, Developer–F, Developer–P (CCDV-P), Architect–F, Architect–P. `build/build.py` rewrites all internal links; links to files we don't ship are externalized to GitHub.

Amey added the `developer-professional` track 2026-11-29 (README/cheat-sheet/notes/practice-questions/3 mock exams + 70 bank Qs). His pages appear automatically (dynamic scan); the old CCDV-P nav shortcut in `nav_html` self-disables when his pages exist. pjsofts remains wired below his section as `/ccdvp/`.

## Build pipeline (in order)

1. `vercel.json` → `"buildCommand": "bash build/build.sh"`, `"outputDirectory": "_site"`.
   - Vercel hard-caps inline buildCommand at 256 chars — that's why it's a script. Never inline the pipeline again.
2. `build/build.sh`:
   - `python3 -m venv .venv` + `pip install markdown pygments`
   - `git clone --depth 1` each upstream into `_amey/`, `_ray/`, `_vk/`, `_pau/`, `_pre/`
   - run upstream assemble.sh inside `_amey/`
   - run `python build/build.py`
3. `build/build.py`: generates `_site/` — every md → html using the shared SHELL template (topbar with search filter, sidebar nav, prose styling), home page from `build/home_body.html`, shared `site.css` + `tw.js` copied in.
4. Vercel serves `_site/`.

Frontend = Tailwind CDN + `build/tw.js` token config + `build/site.css` (hand-written shell/prose CSS). Design tokens and component rules: `build/DESIGN.md`.

## Question bank governance

Merged practice bank (regenerated every build → always current with upstreams): Amey 390 (5 certs) + pjsofts CCDV-P 41 (33 single + 8 multi) + raybeecham 56 + preporato 150 + gwythyr 53 (CCDV-F, questions by Matthew Purcell) + utkarsh1agarwal 570 (MIT, 9 architect mock exams parsed by `ut_items()`) = **1,228 Qs** across the five exams (build-dedupe may drop overlaps; current drop: 0). Files: `question-bank.json` (Amey, copied as-is), `question-bank-ccdvp.json` and `question-bank-extra.json` (both converted by `build.py`). `build.py` dedupes everything against the Amey bank first (`_normq`/`dedup_list`: case/punctuation-insensitive stem match, first source wins) and logs `question bank: N unique … dropped` each build — never add a source that duplicates existing items without expecting the duplicate to be dropped.

**Rule: any addition to the question bank ships only via a pull request that the owner reviews and merges manually.** Quality gates before proposing: exam-domain aligned, rationale per question, plausible distractors, no exam dumps (paraphrased community items only), no duplicate-of-duplicate padding. Candidate repos awaiting review (not yet wired): `OlivierAlter/Claude-Certified-Architect-Foundations-Certification-Exam` (77 CCAR-F scenario Qs, single md, no license), `EnkrateiaLucca/claude-dev-cert-prep` (13 original CCDV-F). `gwythyr/ccdv-practice-exam` has no LICENSE file: author credit only — same for Laverde97 hub. Owner accepted both for this site even after it went public (2026-12-08); honour any takedown request immediately.

## Refresh / deploy triggers

- Push to `main` → Vercel git integration builds (~15 s) → new production deployment.
- Nightly: `.github/workflows/daily-rebuild.yml` (cron 06:30 UTC) curls the Vercel **deploy hook** (repo secret `VERCEL_DEPLOY_HOOK`, hook name `daily-rebuild`, branch main) → fresh clones of upstreams. Without this the content stays frozen until the next push.
- The mirror repos sync from their upstreams separately (their own workflow, ~05:17 UTC).

## Editing recipes

- **Add a content source**: add a `git clone` line in `build.sh` + a conversion section in `build.py` (copy the paullarionov section — it's the simplest: N md files → N html + nav entry). Also add a mirror repo with `sync-upstream.yml` if you want a backup.
- **Change styling**: `build/site.css` (shell, prose, nav) and `build/home_body.html` + `build/tw.js` (home page Tailwind tokens). Keep hex values in sync with `build/DESIGN.md`.
- **Change content**: never vendor upstream files here — content lives upstream; this repo only converts. Fork + mirror if you need edits.

## Local testing

Requires git-bash (Windows) or any bash, and python 3.11+:

```bash
bash build/build.sh            # full pipeline, produces _site/ (~1 min)
# or fast iteration after one full run (keeps _amey/_ray/_pau clones):
python3 build/build.py && python3 -m http.server -d _site
```

Link audit after changes: any 404-checker over `_site/` (all `href`/`src` ending in .html/.css/.js must resolve locally).

## Gotchas (learned the hard way)

- Vercel `buildCommand` > 256 chars → build fails at config time, not at build time.
- Building from a repo Vercel's GitHub app can't read → **empty deployment marked Ready** (site 404s with no error). `vercel project inspect --json` → check `link.repo` matches this repo. If a bad deploy ships, recover with `vercel rollback <last-good-url>`.
- Private repos cannot be cloned inside a Vercel build without a token — only clone public upstreams.
- pip on corporate network needs `--trusted-host pypi.org --trusted-host files.pythonhosted.org` (Vercel itself doesn't).
- `guide/` widgets load their JS from the same origin; don't break the `/guide/` mount when renaming.
- Don't reintroduce mkdocs/mkdocs-material into the build — pure `markdown` + `pygments` only.

## Known in-progress / open items

- Theme toggle DONE: theme tokens live in `build/site.css` (`:root` = light, `html[data-theme="dark"]` = warm charcoal). Button `#theme-toggle` in the top bar, persisted in localStorage `cc-theme`, default light. Keep any new colors as tokens so both themes stay in sync.
- Widgets (quiz/flashcards/tracker) come from upstream `stylesheets/extra.css`, which requires mkdocs-material `--md-*` variables — these are mapped to the theme in `site.css`. If a widget looks unstyled after an upstream change, check for new `--md-*` usages there.
- Stale pinned aliases `claude-cert-mk.vercel.app` / `claude-cert-mkm.vercel.app` need manual removal in the Vercel dashboard (CLI refuses).
- Reviewed 2026-12-14 and not wired: `kuljotSB/Claude-Certified-Developer-CCDV-F` (32★, lab/course material, stale since Aug), `panaversity/learn-mcp` (86★, CCDV-F bootcamp labs, no licence), `AntonioMiglio/claude-certifications-study-guides-2026` (6★, all five tracks but PDF-only → needs a different pipeline), `EnkrateiaLucca/claude-dev-cert-prep` (hosts an O'Reilly deck → third-party copyright), `AndyMDH/claude_developer_foundations` (small notes, superseded by Breeganzo + CorporateChittyChat).
- New add-on recipe: clone step in `build.sh` + a `xxx_groups()` returning `[{label, prefix, pages:[(url,label,path)]}]` + entry in `src_specs` + optional `nav_groups_block` call — see `vk_groups` (flat md dir) or `pre_groups` (fixed dirs).
