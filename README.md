# claude-cert-web

Private all-in-1 study site for Anthropic Claude certifications. This repo is an **overlay**: it mirrors Amey Thakur's certification site (his repo is his website), wraps it in a custom Stitch-designed shell, and compiles extra course add-ons on top. Nothing is vendored — every build re-clones the public upstreams, so their updates flow in automatically (push or nightly rebuild).

## Content sources (cloned at build time)

| Site path | Source | Track |
|---|---|---|
| `/` + `/guide/…` + exam pages | [Amey-Thakur/CLAUDE-CERTIFICATIONS](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS) (base site) | all |
| `/ray-beecham/` | [raybeecham/claude-certified-associate-foundations](https://github.com/raybeecham/claude-certified-associate-foundations) | Associate – Foundations |
| `/vkorost/` | [vkorost/claude-certified-developer-guide](https://github.com/vkorost/claude-certified-developer-guide) (23-chapter CCDV-F book) | Developer – Foundations |
| `/ccdvp/` | [pjsofts/claude-certified-developer-guide](https://github.com/pjsofts/claude-certified-developer-guide) (8-domain CCDV-P notes + 41-question bank) | Developer – Professional |
| `/paullarionov/` | [paullarionov/claude-certified-architect](https://github.com/paullarionov/claude-certified-architect) | Architect – Foundations |
| `/preporato/` | [preporato/claude-certification-guide](https://github.com/preporato/claude-certification-guide) (per-exam guide + practice) | all four exams |

Note: there are now **five** certifications: Associate–F, Developer–F, Developer–P (CCDV-P, effective Nov 2026), Architect–F, Architect–P. Amey has not added a `developer-professional` section yet — the Developer – Professional tab currently points at the pjsofts guide (`/ccdvp/`); his updates will fold in automatically once he adds it (page lists are scanned).

## Private mirrors (GitHub mkmkmkHL, daily `sync-upstream` workflow)

`claude-cert-ameythakur-certifications`, `claude-cert-raybeecham-associate-foundations`, `claude-cert-vkorost-developer-guide`, `claude-cert-paullarionov-architect-foundations`, `claude-cert-preporato-certification-guide`, `claude-cert-jakekelley-developer-materials`, `claude-cert-mrkindly-developer`. Backups/notes workspace only — the site build clones the PUBLIC upstreams.

## How it works

- `build/build.sh` — venv, clone upstreams (`_amey/_ray/_vk/_pau/_pre`), run Amey's `assemble.sh`, run `build/build.py`.
- `build/build.py` — converts every .md to HTML in the shared shell (`build.py` SHELL), builds nav/sidebar (collapsible sections), home page from `build/home_body.html`. Exam/guide page lists are scanned dynamically: new upstream pages appear with no code change.
- Theming: design tokens as CSS variables in `build/site.css` (`:root` light, `html[data-theme=dark]` warm charcoal); toggle button in the top bar; `build/tw.js` maps Tailwind colors to the tokens. Design spec: `build/DESIGN.md`.
- `vercel.json` — `bash build/build.sh`, output `_site/`.

## Deploy

Vercel project `claude-cert-mk` ← git integration on this repo, production = `main`. Push to main → live. Nightly `.github/workflows/daily-rebuild.yml` fires the Vercel deploy hook (secret `VERCEL_DEPLOY_HOOK`) to refresh upstream content.

**Agents: read `CONTEXT.md` first — full workflow, gotchas and recipes.**
