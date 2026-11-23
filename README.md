# claude-cert-website

Static study site frontend (Stitch design) that compiles content from three upstream repos at build time:

| Path | Source |
|---|---|
| / (Amey guides) | https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS via .github/pages/assemble.sh |
| /ray-beecham/ | https://github.com/raybeecham/claude-certified-associate-foundations |
| /paullarionov/ | https://github.com/paullarionov/claude-certified-architect (EN guide) |

Build: bash build/build.sh (venv -> clone sources -> assemble -> python build/build.py -> _site/)
Deploy: Vercel project claude-cert-mk (git integration, production = main).


Deployed by Vercel git integration (branch main); daily rebuild hook at 06:30 UTC.

