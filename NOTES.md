# Maintenance notes

Picks up a cold reader (human or agent): how the site is built, what each certification has, and what is
known to break. Public-facing copy lives in [README.md](README.md); shipped history in
[CHANGELOG.md](CHANGELOG.md); Vercel history in [DEPLOYS.md](DEPLOYS.md); UI tokens in
[build/DESIGN.md](build/DESIGN.md). **This file is the only place maintenance facts go** — when you add a
source, a bank, or a gotcha, edit the certification section here, nowhere else.

Numbers below are from the 2026-12-28 build: 589 pages, 1,908 unique questions, 15 sources. Regenerated
facts (`{{QS}}`, `{{SRC}}`, `{{QSC}}`) come from `build.py`, so stale counts cannot ship.

## How the repo maps to the site

| Thing | Where |
|---|---|
| Frontend + pipeline | `mkmkmkHL/claude-cert-web`, branch `main`, public. No content pages are committed here (one approved exception, below). |
| Build | `vercel.json` → `bash build/build.sh` (venv + `git clone` each upstream + Amey's `assemble.sh` + `build/build.py`) → `_site/`. Vercel caps an inline `buildCommand` at 256 chars, so it stays a script. |
| Deploy | Vercel project `claude-cert-mk` (team `mkmkmk3`), production = `main`. Push → live in ~1 min. Deployment URLs rotate per build; the project URL is stable. |
| Refresh | Push to `main`, plus nightly `.github/workflows/daily-rebuild.yml` (06:30 UTC) firing the Vercel deploy hook (secret `VERCEL_DEPLOY_HOOK`). Without it content freezes until the next push. |
| Deploy log | `.github/workflows/deploy-log.yml` mirrors deployments into `DEPLOYS.md` and refreshes the README snapshot between `<!-- deploys:begin/end -->` (secret `DEPLOYLOG`). The webhook misses often — recover with `gh workflow run daily-rebuild.yml -R mkmkmkHL/claude-cert-web --ref main`. |
| Private mirrors | `mkmkmkHL/claude-cert-*`, each with `sync-upstream.yml` (~05:17 UTC). Backup/notes workspace only — the build clones the **public** upstreams, because Vercel cannot clone private repos anonymously. |
| Superseded | `mkmkmkHL/claude-cert-website` — older copy of the pipeline, delete when nothing points at it. |

## How the site is organised

Every upstream is one row in the `SOURCES` registry in `build/build.py`: nav header, breadcrumb, GitHub link,
path prefix, landing page, page groups, plus the two fields navigation is built from — `by` (the author, used
in labels) and `kind` (what the material is). A page group carries the certification it belongs to (`sec`)
and may override its source's `kind`.

**The sidebar goes certification → kind, never certification → author.** One fold per kind a certification
actually has:

| Kind | What goes in it |
|---|---|
| `Practice` | the engine, mock exams, practice-question sets, the practical-test simulator |
| `Course` | an ordered curriculum (Ray Beecham's modules, pjsofts' domain notes) |
| `Guides` | long-form reading (preporato, CorporateChittyChat, evggzzz, paullarionov, Amey's notes) |
| `Cheat sheets` | one- and two-pagers |
| `Lesson library` | a large per-domain lesson set (Laverde97 hub) |
| `Archived` | frozen material that is no longer updated (vkorost) |

Rules the renderer applies, so nothing is wired per page:

- Row labels read **what · who** (`Exam guide · preporato`). When one source fills a whole fold, the author
  moves up into the fold label instead (`Course · Ray Beecham`). `WHAT` names the coarse per-certification
  groups so they stop repeating the certification name, and a page split off a bigger group takes its own
  title (Ray's docs folder contributes its cheat sheet to `Cheat sheets`).
- `PRACTICE_URL` / `CHEATS_URL` list the exceptions per source; everything else keeps its source's `kind`.
- If a fold holds a single group, its pages show directly under the fold — no empty extra level.
- The engine gets its own **always-visible row under Home**, never inside a fold: it is what readers come
  for, and a collapsed fold hid it (that is how a shipped change once removed the site's main action). From a
  certification's pages the row links `/practice-engine.html?exam=<certification>`, so it opens the deck you
  were reading; an unknown value falls back to the default deck. `site_checks.py` asserts it stays visible.
- Open folds are remembered in localStorage `cc-nav-open`. The fold containing the current page is marked
  (`.nav-cur`) and always open, ignoring the stored preference. Folds are keyboard-operable.
- The build asserts every group has a `sec` and every source has `by`/`kind`: a missing tag would drop
  material from the nav in silence.

The badge next to each certification (`{{QSC:<certification>}}`) and the count in its material index are the
same generated number, filled across every page at the end of the build.

**Each certification's landing page** carries "All study material for this certification" — every upstream
that feeds it, page counts, live question count. That page is the inventory and the credit surface, so it is
grouped by source on purpose: the sidebar is for moving around, the index is for crediting people.

Adding a source = clone line in `build.sh` + an `xxx_groups()` returning
`[{label, prefix, pages: [(url, label, path)], sec}]` + one `SOURCES` row with `by` and `kind`. Nothing else:
the nav, the landing-page index and the counts all follow from that row. Upstream pages appear on their own
(`build.py` scans Amey's directories dynamically), and links to files we do not ship are externalised to
GitHub. Sources that feed several certifications (Amey, preporato, CorporateChittyChat) are tagged per
directory, so one author appears under each certification they cover.

---

# Associate – Foundations (CCAO-F)

236 questions · 202 pages · the only certification the Exam Engine rewrites.

| Source | Site path | What it gives |
|---|---|---|
| `Amey-Thakur/CLAUDE-CERTIFICATIONS` | `/`, `/guide/`, exam pages | Base site. Its repo is its own website; we mirror it inside our shell and never fork or vendor it. 510 questions across five exams from the root `question-bank.json` (preferred over the stale `site-src/assets/` copy). |
| `raybeecham/claude-certified-associate-foundations` | `/ray-beecham/` (178 pages, 13 groups) | Full course: modules, practice exams, patterns, case studies. `data/questions.json` → 56 scenario questions in the bank via `bank_extra()`. |
| `evggzzz/ccao-f-guide` (CC BY 4.0) | `/evg/` | 7-domain study guide, `guide.md` only; `.ja` translations skipped. |
| `preporato/claude-certification-guide` | `/preporato/ccao-f/` | Exam guide + `practice-questions.md` into the bank. |
| `CorporateChittyChat/claude-certification-prep` (CC BY-NC-SA 4.0) | `/certprep/ccao-f/` | Guide pages only, current for the Dec 2026 blueprint. |

**Practice engine.** Modes are Answer / Exam / **Exam Engine (beta)** — internal `answer|exam|engine`. Engine
mode is restricted to Associate–Foundations (PR #17): it re-presents a bank item as a persona-driven
scenario (`CASES` in `build/practice_engine.js`) and greys out options the scenario rules out.

- **All 236 Associate items are flavoured** (since 2026-12-28). The last 50 were paullarionov's: each now
  carries one persona rewrite, picked from the 13 in `CASES` by whose working life fits the item, and 8 of
  them also reword the options that named the source's setting (an item about restricted collections
  became restricted client folders, so option A had to follow). Keyed by stem hash, so no `h` stamp is
  needed; `h` stays required only for id-keyed entries.
- `selfcase` still earns its place: it is what an **unflavoured** Associate item falls back to (source stem
  under a **Scenario from the source** pill, no persona block, so one card never carries two "you are"
  stories), and it is what a second-person source gets on the Practice page. Nothing in the Associate deck
  uses the fallback today; keep it anyway, because the next upstream bank lands unflavoured.
- `site_checks.py` prints `associate items without it: N` after every build. That number is the flavouring
  to-do list, and a content gap never blocks a deploy.
- **Every id-keyed flavouring entry carries `h:`**, the stem hash it was written against. `variantsFor()`
  drops an entry whose `h` no longer matches, so a reworded question falls back instead of being shown next
  to a scenario that describes something else. `site_checks.py` fails the build on an `h` mismatch, on a
  flavouring key that matches no question, and on an entry with no stamp; it prints the `h` value to re-stamp.
- ray and preporato bank items carry **no ids**, so their engine variants address them by stem hash
  (`hashKey`: djb2, seed 5381, 32-bit mask, base36, first 120 normalised characters). The Python checker's
  `hash_key` must mirror that exactly.
- `build/practice_engine.js` must stay **pure ASCII** — non-ASCII only as `\uXXXX` escapes.

**Amey churn is the main risk here.** He rewrites question text constantly (136 items reworded in one week)
and, worse, **reuses item ids**: on 2026-12-22 six `mock*-N` ids held different questions, because he had
moved the old items to new `practice-N` ids and backfilled the mocks. Id-keyed flavouring then silently
attaches to the wrong question - which is what `h` exists to stop. After any Amey bank change: rebuild, read
the flavouring line in `site_checks.py`, then for each stale id find where the old text went (match the
normalised stem against the new bank), move the entry there, and write fresh flavouring for whatever now
sits under the old id. `practice-5`'s wrong answer key is corrected in `build.py`.

Check it with `node pptr/flavour_test.js` (lookup + guard logic against the built bank) and
`node pptr/engine_walk.js` (walks a live 80-question engine session in a browser).

---

# Developer – Foundations (CCDV-F)

421 questions · 42 pages · the source-licence minefield.

| Source | Site path | What it gives |
|---|---|---|
| `Amey-Thakur/CLAUDE-CERTIFICATIONS` | exam pages | 3 mock exams + guide pages. |
| `vendor/vkorost/` (**vendored, frozen**) | `/vkorost/` 28 chapters | The CCDV-F book. Upstream went private and relicensed to All rights reserved on 2026-12-14, so this is the last CC BY-NC-SA state (upstream commit `0ece959`): not cloned, never updated, banner on every page, Sources card says "Archived snapshot · not updated". Owner decision: keep it listed, free knowledge for all, with the risk knowingly accepted. Removal steps: `vendor/vkorost/PROVENANCE.md`. This is the **only** vendored content in the repo. |
| `gwythyr/ccdv-practice-exam` (**no license**) | bank only | 53 domain-weighted questions written by Matthew Purcell. Attribution only; takedown honoured on request. |
| `Breeganzo/CCDV-F-Preparation` (MIT) | bank only | 180 original questions (8 blueprint domains + supplement, 171 single + 9 multi) with per-distractor notes. `brz_items()` parses stem/options/correct by **index**; its blueprint weights are pre-Dec-2026 and are deliberately unused. |
| `preporato/claude-certification-guide` | `/preporato/ccdv-f/` | Guide + practice questions. |
| `CorporateChittyChat/claude-certification-prep` | `/certprep/ccdv-f/` | Guide pages only, Dec 2026 blueprint. |

Reviewed and declined: `kuljotSB/Claude-Certified-Developer-CCDV-F` (stale labs), `panaversity/learn-mcp`
(no license), `AndyMDH/claude_developer_foundations` (superseded by Breeganzo + CorporateChittyChat),
`EnkrateiaLucca/claude-dev-cert-prep` (hosts an O'Reilly deck → third-party copyright),
`AntonioMiglio/claude-certifications-study-guides-2026` (PDF-only, needs a different pipeline).

---

# Developer – Professional (CCDV-P)

225 questions · 32 pages · newest track, effective Nov 2026.

| Source | Site path | What it gives |
|---|---|---|
| `Amey-Thakur/CLAUDE-CERTIFICATIONS` | exam pages | Added the track 2026-11-29: README, cheat-sheet, notes, practice questions, 3 mocks, 70 bank questions. Pages appear automatically from the dynamic scan. |
| `pjsofts/claude-certified-developer-guide` | `/ccdvp/` | Overview, study plan, cheat sheet, 8 domain notes. `exam/questions.json` → 41 questions (33 single + 8 multi, flagged `multi`) into `question-bank-ccdvp.json`. |
| `preporato/claude-certification-guide` | `/preporato/ccdv-p/` | Guide + practice questions. |
| `CorporateChittyChat/claude-certification-prep` | `/certprep/ccdv-p/` | Guide pages only. |

Multi-select is graded exact-set in the engine. `/practice.html` is a redirect stub (deprecated 2026-12-01,
kept for old bookmarks) — the engine is the only practice page.

---

# Architect – Foundations (CCAR-F)

573 questions · 237 pages · the deepest lesson library, and the widest license spread.

| Source | Site path | What it gives |
|---|---|---|
| `Amey-Thakur/CLAUDE-CERTIFICATIONS` | exam pages | 3 mock exams + guide pages. |
| `paullarionov/claude-certified-architect` (**CC BY-NC 4.0** since 2026-12-27; unlicensed before) | `/paullarionov/` + 260 bank Qs | One long guide + TOC (`guide_en.md`, `README.md`); translations skipped (his simulator ships 60 items inline, not 64). Also a self-contained **practical exam simulator** (`practical_test_en.html`), copied through as an app and linked from the nav, not converted. `pau_items()` harvests his five `exams/<track>/questions.en.json` banks; attribution only, see Parked. |
| `EnkrateiaLucca/claude-architect-foundations-cert` (**no license**) | `/elu/foundations/` (7 pages) + 60 bank Qs | Full CCAR-F course: `lessons/00-exam-blueprint.md` then one lesson per domain and exam strategy; `questions/questions.json` is 60 scenario items with `why` plus a `wrong` note per distractor. `elu_items()` keeps his stem as written - his `scenario` field is a topic label, not case text - and `elu_domains()` takes domain names from his own blueprint table. Attribution only, takedown honoured. His `exercises/`, `.apkg`, PDFs and generated HTML are not shipped. |
| `Laverde97/claude-certification-hub` (**no license**) | `/hub/` 160 pages | CCAR-F lesson library, attribution only. Must be consumed as the built `gh-pages` branch: the source `.qmd` files pull 400+ code includes from a `_generated/` tree that is never committed, so only rendered pages are complete. `read_hub()` lifts `<main class="content">`, strips quarto chrome, rewrites links under `/hub/`. Upstream regenerates gh-pages, so the nightly picks their changes up. |
| `hamzafarooq/claude-certified-architect` (MIT) | `/hamza/` | 5 per-domain cheat sheets (`cheat-sheet/domain1-5.md`), labels from H1. |
| `utkarsh1agarwal/claude-architect-exam-guide` (MIT) | `/utkarsh/foundations/` (11 pages) + bank | 9 mock exams, 570 original scenario questions with rationales, parsed by `ut_items()`; 6 land on this exam, 3 on Architect–Professional. His CCAR-F prep guide (about-the-exam, study plan, domain pages, cheat sheets) publishes as `/utkarsh/foundations/`, rank-sorted. |
| `preporato/claude-certification-guide` | `/preporato/cca-f/` | Directory is named `cca-f`; owner confirmed it maps to Architect–Foundations. |
| `CorporateChittyChat/claude-certification-prep` | `/certprep/ccar-f/` | Guide pages only. |

Held for owner review, not wired: `OlivierAlter/Claude-Certified-Architect-Foundations-...` (77 scenario
questions, single markdown, **no license**); mirror `claude-cert-olivieralter-architect-foundations` keeps it.

---

# Architect – Professional (CCAR-P)

453 questions · 44 pages · two full courses now cover this tier: utkarsh1agarwal's prep guide and EnkrateiaLucca's lessons.

| Source | Site path | What it gives |
|---|---|---|
| `Amey-Thakur/CLAUDE-CERTIFICATIONS` | exam pages | 3 mock exams + guide pages. |
| `EnkrateiaLucca/claude-architect-pro-cert` (**no license**) | `/elu/professional/` (9 pages) + 60 bank Qs | The CCAR-P twin of the Foundations course: 8 domain lessons, blueprint, exam strategy, and 60 items of which 5 are two-answer with five options - the only multi-answer Architect items we serve that are not Amey's. His blueprint table has no `D3` row, so `elu_domains()` falls back to the `**Exam domain:** D3` header in `lessons/03-integration.md`. |
| `utkarsh1agarwal/claude-architect-exam-guide` (MIT) | `/utkarsh/professional/` (12 pages) + bank | 3 of his 9 mock exams, plus his CCAR-P prep guide: 7 domain deep dives, study plan, cheat sheet. Published by `ut_guide_groups()`; his cheat-sheet pages route to the Cheat sheets fold. |
| `preporato/claude-certification-guide` | `/preporato/ccar-p/` | Guide + practice questions. |
| `CorporateChittyChat/claude-certification-prep` | `/certprep/ccar-p/` | Guide pages only. |

Unreviewed candidates for this exam and its neighbours: `dangeabunea`, `dwarakaprasad`, `dnettleship`.
Flavouring this exam would need its own persona bank — parked until the Associate engine proves itself.

---

# Cross-cutting

## Question bank

One merged bank, rebuilt from the fresh clones every build, so it is never behind upstream:
`question-bank.json` (Amey, copied as-is) + `question-bank-ccdvp.json` + `question-bank-extra.json`
(converted by `build.py`). 1,528 unique: CCAO-F 186 · CCDV-F 371 · CCDV-P 175 · CCAR-F 453 · CCAR-P 343.

`build.py` dedupes everything against the Amey bank first (`_normq`/`dedup_list`: case- and
punctuation-insensitive stem match, first source wins) and logs
`question bank: N unique … dropped`. Current drop is 0 — if it stops being 0 after you add a source, that
source duplicates something. Options are shuffled per session, so the same item never reads the same twice.

**Rule: anything that changes published questions ships as a pull request the owner reviews and merges by
hand.** Docs, infra and workflow fixes push straight to `main`. Quality gates before proposing a source:
exam-domain aligned, rationale per question, plausible distractors, no exam dumps (paraphrased community
items only), no duplicate-of-duplicate padding.

## Licensing and takedowns

- Every build re-clones; nothing is vendored except the approved frozen `vendor/vkorost/` archive.
- Three sources have no license (`gwythyr`, `Laverde97` hub, `EnkrateiaLucca` courses): attribution only,
  the owner accepted the risk with
  the site public, honour any removal request the same day.
- `CorporateChittyChat` is CC BY-NC-SA 4.0 — non-commercial, share-alike; the site is non-commercial and
  credits them on the Sources page. Guide pages only, never their question files, to avoid duplicates.
- The exam itself is under NDA: exam *formats* may be described, actual exam questions never. Engine
  content stays original.
- Takedown for a vendored source: follow its `PROVENANCE.md` (delete the tree, drop the `SOURCES` row and
  `vk_groups()` call, remove the clone exception, rebuild).

## Editing recipes

- **Add a source**: clone line in `build.sh` → `xxx_groups()` → one `SOURCES` row. Prefer copying the
  paullarionov section (simplest: N md → N html). Mirror it privately with `sync-upstream.yml` if you want
  a backup. Add its row to the certification section above.
- **Flavour new Associate questions** (the usual refresh chore): rebuild, read `associate items without it: N`
  from `site_checks.py`, then for each one add `"<item id>": { <persona>: "<stem>", <persona2>: { s: "...",
  o: { "<letter>": "<that option in the persona's voice>" } } }` to `VARIANTS`. Pick personas whose `when`
  regex matches the item's domain, keep the correct option correct, stay ASCII, and stamp the entry with
  `h: "<stem hash>"` (the value `site_checks.py` prints). Two personas per item is the house style: it is
  what stops the same scenario repeating inside one session.
- **Styling**: `build/site.css` (shell, prose, nav) + `build/home_body.html` and `build/tw.js` (home page),
  tokens kept in sync with `build/DESIGN.md`.
- **Content**: never edit upstream files here — this repo only converts. Fork and mirror if an edit is
  unavoidable.

## Verifying a change

```bash
bash build/build.sh                                  # full pipeline (~1 min)
python3 build/build.py && python3 -m http.server -d _site   # fast loop after one full run
```

Then confirm, in this order:

1. Build line reports the expected `question bank: N unique … 0 duplicate(s) dropped` and page count.
2. `python3 build/checks/site_checks.py` — one command over `_site/`: no unfilled build placeholders; each
   certification's sidebar links only its own material and reaches every page of it; folds are kinds and no
   label repeats; the landing-page count and the sidebar badge both equal the assembled bank's count for that
   certification; no broken internal links; nothing orphaned (`practice.html` is the one intentional
   exception); and every exam-engine flavouring still belongs to its question (see the Associate section).
   Its `ALLOWED` map restates source → certification on its own, so a mistagged `sec` in
   `build.py` fails here instead of shipping.

   Two more guards went in on 2026-12-28, after both failure modes actually happened. **A stale `_site`
   fails**: the oldest page in `_site` may not predate the newest file in `build/`. Until then the checks
   had validated a five-day-old build, because the local mirror’s `bash` call died on a Windows path and
   nothing noticed. The checker’s own mtime is deliberately not a build input, so editing a check never
   makes a good build look stale. **`build/practice_engine.js` is parsed** with `node --check` when node is
   on PATH: the flavouring checks read `VARIANTS` with a regex, so a missing comma between two entries
   passes every one of them and takes the whole Exam Engine down in the browser. That is exactly what
   happened once, and only the headless walk caught it.
3. Engine smoke: load `practice-engine.html` headless, answer 50 questions across all three modes, expect
   zero console errors. `node pptr/flavour_test.js` and `node pptr/engine_walk.js` (local scratch, need a
   browser) do the flavouring half: the first runs the real lookup over the whole bank, the second walks a
   live 80-question Exam Engine session and fails if any question shows its raw stem, loses its scenario, or
   logs a console error.
4. Sidebar behaviour is JS, so the build cannot prove it: headless click a fold, reload to see `cc-nav-open`
   honoured, check `?exam=` opens the right deck, and check the drawer on a narrow viewport.

## Gotchas learned the hard way

- `build.sh` runs `set -euo pipefail`: if **any** upstream clone disappears or goes private, the whole
  deploy fails. 12 clones now. That is the single biggest availability risk on this site.
- Vercel `buildCommand` over 256 chars fails at config time, not build time.
- Building from a repo Vercel's GitHub app cannot read → deployment marked Ready with **no output** (site
  404s silently). `vercel project inspect --json` → check `link.repo`; recover with `vercel rollback <url>`.
- Private repos cannot be cloned in a Vercel build without a token.
- Corporate pip needs `--trusted-host pypi.org --trusted-host files.pythonhosted.org` (Vercel does not).
- `/guide/` widgets load JS same-origin — do not break that mount when renaming. They also depend on
  mkdocs-material `--md-*` variables, mapped to our tokens in `site.css`; if a widget goes unstyled after an
  upstream change, look for new `--md-*` usages.
- Do not reintroduce mkdocs/mkdocs-material into the build — `markdown` + `pygments` only.
- Stale pinned aliases `claude-cert-mk.vercel.app` / `claude-cert-mkm.vercel.app` must be removed by hand in
  the Vercel dashboard (the CLI refuses).

## Working on Windows (this machine)

- `git pull --rebase --autostash` before pushing to `main`; workflow commits end with `[skip ci]`.
- Never `Set-Content -Encoding UTF8` — it corrupts files. Write with Python
  (`open(p, "w", encoding="utf-8", newline="")`), and read into a variable before writing the same path.
- `gh --jq` arguments get split by PowerShell: pipe the JSON to Python instead. `gh pr edit` fails on the
  Projects-classic GraphQL error — use `gh api -X PATCH repos/.../pulls/N --input -`.
- `Out-File` mangles binary streams; use `git worktree add` to extract an old revision.
- `git checkout <branch> -- .` destroys uncommitted work — re-check status after branch switches.
- Commit identity must be `mkmkmkHL` / `278340182+mkmkmkHL@users.noreply.github.com`.

## Parked

- Domain-weighted exam draws (the exam reports per-domain scores; draws are uniform).
- Flavoured scenario banks for the four non-Associate certifications.
- **`paullarionov/claude-certified-architect` ships five question banks, harvested 2026-12-22**:
  `exams/{ccao-f,ccdv-f,ccdv-p,ccar-f,ccar-p}/questions.en.json`, 260 items (60 on Architect–Foundations,
  50 each elsewhere): scenario, options, answer, explanation and a `sources`/`verified_on`/`volatile`
  provenance trail, weighted to the 2026-12-07 blueprints. The repo had **no LICENSE file** when we
  started serving it; upstream added **CC BY-NC 4.0** on 2026-12-27, which covers redistribution for a
  non-commercial site. The owner had accepted attribution-only serving on 2026-12-22, before any
  licence existed, so a takedown request is still honoured immediately. His item
  ids are reused across banks, so `pau_items()` drops them and extras are addressed by stem hash like
  ray and preporato. `scenario` + `question` are joined into one stem and the item is marked `selfcase`.
- `preporato` also publishes `practice/*.json` (150 items). Checked 2026-12-22: 29-30 of the 30 per track are
  the same questions `practice-questions.md` already feeds the bank, so the JSON is a nicer parser and no
  extra questions. Not worth touching.
- `Laverde97` gh-pages holds only `en/certifications/ccar-f` (checked 2026-12-22): there is no second lesson
  library there to harvest, the other 300+ files are quarto assets and translated copies.
- Upstream issue for the `practice-5` answer fix, instead of patching it in `build.py`.
- `paullarionov` simulator is copied through as a raw app; converting it to our shell would make it match.
- The headless checks (engine sweep, sidebar click-through, screenshots) stay in local scratch scripts: they
  need a browser and a port. `build/checks/site_checks.py` is the part that belongs in the repo.
- `lsszz2100/Claude-architect-Certification` is a real 91-chapter book, and Korean: `README.en.md` says so
  ("the book is written in Korean... this README is the English introduction"). It covers CCAR-F only
  (`pages/*.md` has zero hits for the other four exams), so on an English-only site it is 91 pages nobody
  reads. If a `/ko` track is ever wanted, this is the source - take chapters 01-16 and 17-22 and `26_practice_questions.md`,
  skip `23_sample_q1_4.md`, which is Korean renderings of the sample items Anthropic publishes itself.
- `RitOnchain/awesome-claude-certifications` is English, covers all five exams, and polices its own integrity
  (`myths-and-scams.md`: "every practice question in this document was written for this guide from the public
  exam objectives"). Harvested in the wave after this one: `exam-rules.md` and the reference pages first, then
  its questions. Held back there: its Professional-tier distractors degrade (`CCAR-P`: 58% of options are four
  words or fewer - the same reason `srinipusuluri` was rejected), `free-courses.md` is a 38-row catalog that
  will rot, and every page footer carries a sponsor banner and a follow-X CTA to strip.
