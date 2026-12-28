#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
.venv/bin/pip install -q markdown pygments
git clone --depth 1 https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS.git _amey
(cd _amey && bash .github/pages/assemble.sh)
git clone --depth 1 https://github.com/raybeecham/claude-certified-associate-foundations.git _ray
git clone --depth 1 https://github.com/paullarionov/claude-certified-architect.git _pau
# vkorost guide NOT cloned: relicensed to All rights reserved (2026-12); the last CC BY-NC-SA chapters are vendored under vendor/vkorost/ and are not updated
git clone --depth 1 https://github.com/preporato/claude-certification-guide.git _pre
git clone --depth 1 https://github.com/pjsofts/claude-certified-developer-guide.git _ccdvp
git clone --depth 1 https://github.com/gwythyr/ccdv-practice-exam.git _gw
git clone --depth 1 https://github.com/utkarsh1agarwal/claude-architect-exam-guide.git _ut
git clone --depth 1 https://github.com/EnkrateiaLucca/claude-architect-foundations-cert.git _eluf
git clone --depth 1 https://github.com/EnkrateiaLucca/claude-architect-pro-cert.git _elup
git clone --depth 1 https://github.com/evggzzz/ccao-f-guide.git _evg
git clone --depth 1 https://github.com/CorporateChittyChat/claude-certification-prep.git _cc
git clone --depth 1 https://github.com/Breeganzo/CCDV-F-Preparation.git _brz
git clone --depth 1 https://github.com/hamzafarooq/claude-certified-architect.git _hamza
git clone --depth 1 --branch gh-pages https://github.com/Laverde97/claude-certification-hub.git _hub
.venv/bin/python build/build.py
