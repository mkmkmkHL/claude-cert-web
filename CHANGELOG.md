# Changelog — project timeline

Book-keeping log of what changed and why. Newest first. Dates are when work landed on `main`.

## 2026-12-28 — a new source: EnkrateiaLucca's two Architect courses (1,908 questions, 589 pages)

- **Bank 1,788 → 1,908 (+120), pages 573 → 589.** `EnkrateiaLucca/claude-architect-foundations-cert` and `claude-architect-pro-cert` are the first new upstream since the Architect banks: 60 original scenario questions per tier (`elu_items()`), 5 of the Professional ones two-answer with five options, each with `why` for the right answer and a note on every distractor. His `lessons/` publish alongside them - `/elu/foundations/` (7 pages) and `/elu/professional/` (9) - so the questions come with the reading that explains them. Architect–Foundations is 573 questions / 237 pages, Architect–Professional 453 / 44. Domain names come from his own blueprint table (`elu_domains()`); his CCAR-P table has no `D3` row, so the code falls back to the `**Exam domain:** D3` header in `lessons/03-integration.md` rather than being invented.
- **Neither repo carries a LICENSE.** Served attribution-only, the way `gwythyr` and the Laverde97 library already are; the Sources card and `NOTES.md` say so and a takedown request comes down first. Screened before taking: the questions are written work with real distractors, not scraped exam items.
- **paullarionov is no longer unlicensed.** Upstream added **CC BY-NC 4.0** on 2026-12-27, so his card and the docs now name the licence instead of saying *no license*. Nothing else changed for his 260 items.
- **`site_checks.py` now fails on a stale `_site`.** It had been reading a five-day-old build (the local mirror's `bash` call had died on a Windows path) and reporting 0 failures on content that was never regenerated. The checks now compare the oldest page in `_site` with the newest file in `build/`.
- Also checked the rest of the field for new material: Amey has not pushed since 2026-12-18, `preporato` and CorporateChittyChat's 2026-12-27 commits reword guides and answers without adding questions, and paullarionov's five banks are still exactly 260 items, all already in ours. Rejected as study-site poison: `srinipusuluri/CCAO-F-SET1` (10 CSV mock exams whose distractors are joke-grade) and `OrMizrahi12/ccdv-f-course` (lab scaffolding, no licence, no item bank worth serving). Held for later: `lsszz2100/Claude-architect-Certification` (98 pages, unlicensed) and `RitOnchain/awesome-claude-certifications` as a discovery index.
- Verified: `site_checks.py` 0 failures over 589 pages, bank 1,908 with 0 duplicates dropped; the Exam Engine walk still classifies an 80-question Associate session with no raw-wording fallback (the engine is Associate-only, so the new Architect items are Practice-page only); flavouring guard 292 assertions; sidebar check.

## 2026-12-22 — paullarionov's five banks and utkarsh's study guides: 1,788 questions, 573 pages

- **Bank 1,528 → 1,788 unique (+260), 556 → 573 pages.** `pau_items()` harvests `paullarionov/claude-certified-architect`'s five `exams/<track>/questions.en.json` banks — 60 CCAO-F items and 50 on each other track, with his `blueprint.domains` as the domain and his `explanations` as the rationale, 0 duplicates dropped. Per certification: 236 / 421 / 225 / 513 / 393. His repo has **no LICENSE file**: the owner accepted attribution-only serving on 2026-12-22, and a takedown request comes down before anything else here does.
- **utkarsh1agarwal's 23 MIT prep-guide pages now publish** (`ut_guide_groups()`): 11 under `/utkarsh/foundations/`, 12 under `/utkarsh/professional/`. That is the fix for Architect–Professional's thin library — 7 domain deep dives, a study plan, about-the-exam and his cheat sheets, which fold into *Cheat sheets* rather than the domain folds.
- **`selfcase`: his Associate items are no longer wrapped in a persona.** His stems are already written as second-person scenarios, so a persona on top put two "you are" stories on one card. The build marks those items `selfcase`; the engine then shows the source stem under a **Scenario from the source** pill and skips the persona block. Writing persona flavouring for those 50 items is optional polish and sits in Parked.
- Sources cards, the Exam Engine footer credit line, `README.md` and `NOTES.md` updated for both sources. Dropped a stale claim that `pjsofts`' 8 MIT domain notes are unshipped: `/ccdvp/` is 11 pages and they are among them.
- Verified: `site_checks.py` 0 failures over 573 pages; a headless walk of an 80-question Exam Engine session — 57 cards persona-flavoured with their pill, 23 source-scenario cards with no persona block, 0 cards whose pill disagreed with the bank, console clean; the flavouring guard runs 292 assertions and now also fails on any unflavoured Associate item that is not marked `selfcase`; the three gate failure modes (`h` mismatch, orphan key, missing stamp) each still fail a run; sidebar check 12/12.

## 2026-12-22 — Bank refresh, and flavouring that cannot attach to the wrong question

- **Bank 1,427 → 1,528 unique (+101), 526 → 556 pages.** Nothing was added: the nightly re-clone picked up Amey's 2026-12-18 push (17 CCAO-F, 20 CCDV-F, 34 CCDV-P, 7 CCAR-F, 23 CCAR-P questions) and the 2026-12-21 pushes from paullarionov and CorporateChittyChat (+30 guide pages). Per certification now: 186 / 371 / 175 / 453 / 343, still 0 duplicates dropped.
- **Six Exam Engine flavourings were describing the wrong question.** Amey had moved those items from `mock*-N` ids to new `practice-N` ids and refilled the mocks with different questions, so the id-keyed scenario text was attached to whatever now owned the id — silently, with a plausible stem and a mismatched answer key. Moved each entry to the id that now holds its question and wrote fresh flavouring for the six replacements.
- **`h:` stem hash on every id-keyed flavouring.** `variantsFor()` drops an entry whose `h` disagrees with the question in the bank, so a recycled id or a reworded stem degrades to persona-plus-raw-stem instead of serving a scenario about something else. `site_checks.py` now fails a build on an `h` mismatch, on a flavouring keyed to a question that no longer exists, and on an entry that was never stamped; it prints the hash to re-stamp. All three failure modes were proven by tampering with a built copy, and the guard itself by running the shipped lookup against the built bank (290 assertions).
- **Every Associate item is flavoured: 186 of 186** (was 169 of 169 covered, with the 17 new items showing raw stems inside a persona). The 17 new items got two personas each, chosen by domain match, with the correct option rewritten in that persona's voice and its meaning intact.
- Verified: `site_checks.py` 0 failures over 556 pages; a headless walk of an 80-question Exam Engine session shows flavoured wording and a scenario on every question, no raw-stem fallback, console clean; sidebar check 12/12; engine deep link and fold state unaffected.
- Surveyed for growth rather than taking it: `paullarionov` ships five unlicensed question banks (260 items) — parked for an owner decision; `preporato`'s new `practice/*.json` is the same 150 questions we already parse from his markdown; `pjsofts` has 8 unshipped MIT domain guides; `utkarsh1agarwal` has 23 MIT study-guide pages we do not publish yet. Recorded in `NOTES.md`.

## 2026-12-16 — Sidebar: certification, then kind of material

- **The sidebar's second level is now what the material *is*, not who wrote it.** Each certification holds one fold per kind it has — `Practice`, `Course`, `Guides`, `Cheat sheets`, `Lesson library`, `Archived` — instead of a header per upstream. That header tier repeated 16 times on every page (each source appeared once per certification it feeds); it is 19 kind folds across the five certifications now, and a certification shows 14–31 rows instead of 41 rows plus 16 author banners.
- **Authorship moved into the labels**: `Exam guide · preporato`, `Architect guide · paullarionov`, and where one source owns a whole fold, `Course · Ray Beecham`. A `WHAT` vocabulary table names the coarse per-certification groups, killing the four competing label styles ("Developer Foundations", "Developer Foundations – prep", "Associate – prep"…). The certification landing page stays grouped by source: the sidebar is for moving, the index is for crediting.
- **`build/checks/site_checks.py` replaces the throwaway check scripts.** It asserts: no unfilled placeholders; nav purity and reachability per certification; folds are kinds with no repeated labels; landing-page and sidebar counts match the assembled bank; no broken internal links; nothing orphaned. It restates the source → certification map independently, so a mistagged `sec` fails a build rather than quietly dropping pages from the nav.
- **`Practice` is the first fold and deep-links the engine** for that certification (`/practice-engine.html?exam=<certification>`; an unknown value falls back to the default deck). The duplicate engine row under Resources is gone, and the dead "no Amey pages for CCDV-P" nav shortcut went with it.
- Folds are keyboard-operable (`role=button`, Enter/Space), remember their state (`cc-nav-open`), and stay open on the fold holding the page you are reading.
- **Kept one visible engine row.** The first cut put the practice engine *only* inside each certification's `Practice` fold, which is collapsed by default: from the home page, and from the engine page itself, the site's main action had no row at all. It is now a single always-visible row under Home, carrying `?exam=` when you are inside a certification, and `site_checks.py` fails a build that buries it behind a fold.
- Two bugs the new checks caught: the paullarionov practical-test simulator appeared in **every** certification's Practice fold (extras had no certification filter), and a fold that started open ignored its first click (the open class lived on the body while the toggle read the header).
- Verified: 526 pages, 0 broken internal links, bank unchanged at 1,427 (169 / 351 / 141 / 446 / 320); headless sidebar check 15/15 — fold click, state surviving navigation, keyboard toggle, `?exam=` deep link, mobile drawer, console clean.

## 2026-12-15 — Site and notes organised by certification

- **Navigation is now generated per certification.** Every upstream is one row in a `SOURCES` registry in `build.py`, and every page group carries the certification it belongs to. The sidebar shows only that certification's material, so Developer–Foundations no longer lists Architect prep and preporato's Associate guides no longer hide under Architect–Professional. The “Cheat sheets & study” grab-bag is gone: evggzzz now sits under Associate, pjsofts’ cheat sheet under Developer–Professional, hamza under Architect–Foundations.
- **Each certification's landing page gained “All study material for this certification”**: every upstream that feeds it, page counts, and that certification's live question count (`{{QSC}}`, filled from the assembled bank like the hero's `{{QS}}`).
- **paullarionov's practical exam simulator is now reachable** — it was copied into the build but nothing linked it. It ships as the self-contained app it is, linked from the Architect–Foundations nav and its material index; its 8 non-English copies are no longer built (we ship English content everywhere else).
- **Notes consolidated into `NOTES.md`, organised by certification** (was: overlapping source tables in `README.md` and `CONTEXT.md`, plus scattered build/ licence / engine facts). `CONTEXT.md` is deleted; its still-true facts moved into the certification sections or the cross-cutting ones. README keeps the public story and now lists sources grouped by certification, with the three rows that had drifted off it (CorporateChittyChat, Breeganzo, the vkorost archive).
- Checked: 526 pages, 0 broken internal links, every certification's sidebar holds only its own material and reaches every page of it, and all five landing pages show a count matching the bank (169 / 351 / 141 / 446 / 320 = 1,427).

## 2026-12-14 — Upstream refresh: vkorost frozen, two new CCDV-F sources, bank 1,427 (PR)

- **vkorost/claude-certified-developer-guide: frozen archive instead of a live source.** The upstream went private and relicensed to “All rights reserved” (it was CC BY-NC-SA 4.0 when we wired it). Owner decision: keep the knowledge published but stop touching upstream, so the 28 chapters now come from `vendor/vkorost/` — a vendored copy of upstream commit `0ece959`, the last CC BY-NC-SA state, with that licence file and `PROVENANCE.md` (which also lists the exact removal steps). `build.sh` no longer clones it, the mirror’s `sync-upstream` workflow is disabled, every page carries a banner saying it is a frozen snapshot, and the Sources card reads “Archived snapshot · not updated”.
- **Amey bank: root `question-bank.json` is now the source of truth** (409 questions). Upstream has been updating that file and letting `site-src/assets/question-bank.json` go stale since 2026-12-09; the build now prefers whichever file has more questions, so the site tracks the live bank. **+19 questions** (CCAO-F +3, CCDV-F +8, CCAR-F +8). Amey also reworded 136 existing questions; no answer key changed.
- **preporato published `ccdv-p/practice-questions.md`** (30 CCDV-P questions) - now parsed, so Developer - Professional went 111 → 141. That file was listed in our parser and in the README table since it was announced, but upstream had not committed it, so the published bank was 30 smaller than the headline said.
- **Bank total is now generated, not typed**: the hero badge and the engine blurb use a `{{QS}}` placeholder that `build.py` fills with the real assembled count after dedup. The hero’s “N Community Sources” number is computed the same way (clone count + the vendored archive). Bank per exam: CCAO-F 169, CCDV-F 351, CCDV-P 141, CCAR-F 446, CCAR-P 320 = **1,427** (was 1,198 in practice / 1,228 as advertised before this PR). 526 pages built, 0 broken internal links.
- **Engine:** `practice-27` option override retargeted (upstream changed what option C says — it is now the vague “stating it should be thorough” distractor, so both A and C are overridden). The 3 new CCAO-F questions are flavoured for Exam Engine (Nadia · clinic); Associate coverage stays complete at **169/169**.
- **Two new Developer–Foundations sources** (the owner asked for replacements once vkorost stopped being a live source): `Breeganzo/CCDV-F-Preparation` (MIT — 180 original CCDV-F questions, blueprint-weighted over 8 domains plus a supplement, each with a rationale and why-every-distractor-fails notes; `brz_items()`) and `CorporateChittyChat/claude-certification-prep` (CC BY-NC-SA 4.0 — 58 pages of per-track guides, exam logistics and mock exams for all five certifications, written for the 7 Dec 2026 blueprints; `ccprep_groups()`, nav block “Cert prep · CorporateChittyChat”). Reviewed and declined: kuljotSB (stale labs), panaversity/learn-mcp (no licence), AntonioMiglio (PDF-only), EnkrateiaLucca (hosts an O’Reilly deck).
- Upstream restructuring checked and absorbed with no parser changes: paullarionov moved content into `exams/` + `anki/` (guide files still at root, “View original” links verified 200), preporato added `ccao-ccav-exam-prep`, `cca-f`, `ccav-f` and an LLM study model next door (the same 797 extra questions as before).

## 2026-12-08 — Site goes public: landing revamp + curator README (PR)

- Repo `mkmkmkHL/claude-cert-web` is now **PUBLIC**. The hub presents itself as a curator, not an author: hero rewritten (stats badge 1,228 questions / 12 sources / refreshed nightly, new "How this hub works" panel), Amey-note callout removed from the hero, and Amey links there/quick-jump/feedback now point at **this** repo (header GitHub button too). Original authors keep full credit on the Sources section + per-page footers ("Unofficial study hub · content © its authors").
- README: curator statement (personal study repack, no commercial agenda, all rights with the named authors, takedown-request note) + explicit clone list with links + a deploy-history snapshot block (markers `<!-- deploys:begin/end -->`) that `deploy-log.yml` now refreshes along with DEPLOYS.md.
- CONTEXT: repo marked PUBLIC; gwythyr + Laverde97 (no-license sources) accepted by owner for the public site, honour takedowns immediately.

## 2026-12-08 — CCAR-F lesson library wired: Laverde97 hub (PR)

- **New source: Laverde97/claude-certification-hub** (no license → attribution only, owner-approved). 160 pages: a complete CCAR-F lesson library (5 domain groups × task-statement units × lessons with exercises/solutions/flashcards). Shown in a new nav block **"CCAR-F lesson library · Laverde97"** inside Architect – Foundations + Sources card on home.
- Consumed as the **built `gh-pages` branch** (`build.sh` clones `--branch gh-pages`): the repo's `.qmd` sources `{{< include >}}` ~420 code/scenario snippets from a `_generated/` tree that the author never commits, so raw sources render with holes; the rendered pages are the complete artifact. `read_hub()` extracts `<main class="content">` into our shell (title-block, quarto scripts/styles, back-to-top stripped; absolute links remapped under `/hub/`); relative page links resolve 1:1 because the output mirrors the branch layout.
- Verified: full build green (bank still 1,228), 0 broken absolute AND relative links across all 160 hub pages, quarto chrome gone, nav block + home card render.
- Private mirror `claude-cert-laverde97-cert-hub` created (upstream copies of main + gh-pages). Its `sync-upstream.yml` is staged locally but not pushed — current gh token lacks the `workflow` scope (needs `gh auth refresh-s -s workflow`).
- Park list updated by sweep: dangeabunea (GPL), dwarakaprasad + dnettleship (no license, unreviewed), Magrathea (third-party commercial funnel content), gcjk768 (no study content).

## 2026-12-01 — Practice Engine review mode (PR)

- After exam-mode scoring, the question view no longer looks "still in the quiz": results button **"Review mistakes (N)"** enters an explicit **Review mode** (HUD badge, frozen timer, Reveal/Finish buttons replaced by **Next wrong** — cycles through *every* wrong/skipped item, wrapping — and **Back to results**; option clicks are inert).
- Question matrix now flags outcomes after scoring in both modes: green = correct, red = wrong, amber = skipped (counts as wrong), with matching legend.
- Gotcha fixed along the way: `start()` already had a legacy `state.done = {}` field (truthy from session start); the new flag was named `state.finished` to avoid collision — a same-name clash silently blocked all option clicks during development.
- Verified end-to-end on a local build (puppeteer): results → review → wrong-matrix counts → 4× Next-wrong cycle → timer frozen → back to results, 0 JS errors.

## 2026-12-01 — Practice Engine is primary (PR)

- **Deprecated `/practice.html`** (legacy page + `practice.js` deleted; the URL is now a meta-refresh redirect to the engine for old bookmarks). Nav shows a single **"Practice engine"** entry; the "(beta)" badge is gone everywhere.
- Engine intro rewritten (no link to the retired page); home page links (noscript sample, cert table "Questions") point at `/practice-engine.html`.
- "Cheat sheets & study" tab: dropped the 5 Amey cheat-sheet links (those pages are already listed inside each exam's own nav group — no need to duplicate). Tab now = evggzzz guide + hamzafarooq ×5 + pjsofts CCDV-P cheatsheet.

## 2026-12-01 — "Cheat sheets & study" nav tab + upstream refresh (PR)

- **New single nav tab under Resources** aggregating all free skim material: evggzzz CCAO-F 7-domain guide, hamzafarooq CCAR-F per-domain cheat sheets ×5, Amey's 5 per-exam cheat sheets, pjsofts CCDV-P cheat sheet. No paywalled/external content — every item is a converted repo page.
- **New sources wired** (pages only, no bank change): `evggzzz/ccao-f-guide` (CC BY 4.0 → `/evg/`, `evg_groups()`) and `hamzafarooq/claude-certified-architect` (MIT → `/hamza/`, `hamza_groups()`, labels parsed from H1). Private mirrors `claude-cert-evggzzz-ccao-f-guide` (upstream default branch is `master`) and `claude-cert-hamza-architect-cheats` with daily sync.
- Upstream pulls: Amey +5 commits, vkorost +3 (incl. revision for the CCDV-F exam guide effective 7 Dec 2026) — flows to production automatically on next build; no code change needed.

## 2026-11-30 — bank 690 → 1,228: Architect deep-dive (PR)

- **New source wired: utkarsh1agarwal/claude-architect-exam-guide** (MIT) — 9 original mock exams parsed by `ut_items()`: 6×60 CCAR-F + 3×70 CCAR-P. Pairs `exam-N-questions.md` with `exam-N-answers.md` (scenario/Q-number join, *(Dn)* domain tags, multi-answer "select two" support). Bank now: CCAR-F 110 → **438**, CCAR-P 110 → **320**; build reports 1,228 unique, 0 cross-source duplicates. Mirror `claude-cert-utkarsh-architect-guide` (private, daily sync) upgraded from review-holding to wired.
- Re-landed the gwythyr credit refinement orphaned by PR #3's merge timing: footers now read "© Amey Thakur, pjsofts, raybeecham, preporato & utkarsh1agarwal (MIT) · CCDV-F set © Matthew Purcell, used with attribution" (no per-question suffix).
- Engine verified against local build: 1,228-Q pill, multi-select grading, 0 JS errors.

## 2026-11-30 — bank 567 → 690 + Amey's CCDV-P track (PR)

- **Amey upstream update (Nov 29)** added the full `developer-professional` track: guide/cheat-sheet/notes/practice-questions + 3 mock exams + 70 bank Qs. Our dynamic scan folded it in automatically — the Developer – Professional nav tab is now Amey's dropdown (old pjsofts shortcut self-disables); pjsofts stays wired as `/ccdvp/`. Bank `question-bank.json` 320 → 390 with no code change.
- **New source wired: gwythyr/ccdv-practice-exam** — 53 domain-weighted CCDV-F questions (45 single + 8 multi, by Matthew Purcell; no LICENSE → credited, private use). `build.sh` clones `_gw`; `bank_extra()` parses `questions.js`. New private mirror `claude-cert-gwythyr-ccdv-practice` (daily sync).
- Bank per exam now: CCAO-F 166, CCDV-F 163, CCDV-P 141, CCAR-F 110, CCAR-P 110 = **690 unique** (build dedupe: 0 cross-source duplicates). Practice-page copy + footers updated to credit all five sources.
- Reviewed but not wired: `EnkrateiaLucca/claude-dev-cert-prep` (13 Qs), `nanp/claude-certification-mock-exams` (HTML only), kuljotSB/mrKindly (no structured items). Still queued for review: OlivierAlter (77 CCAR-F), utkarsh1agarwal (570 CCAR-F/P).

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

## 2026-12-08 - Engine mode (beta) in the practice engine
- New start-screen option: Engine mode (beta) - same question bank, exam-style scoring, but every question is wrapped in a roleplay scenario (persona + toolkit + situation) rendered as a panel above the question, mirroring the case-style format of the live Associate Foundations exam.
- Case pool lives in practice_engine.js (CASES): associate-foundations has 2 cases per official domain matched via q.domain regex with a generic fallback; one persona per other exam. All cases are original content authored for this site.
- Scoring, matrix, review mode untouched (engine mode is exam mode + framing). Puppeteer-verified: badge, case matching, full session, results, review.
