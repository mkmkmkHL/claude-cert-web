#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
.venv/bin/pip install -q markdown pygments
git clone --depth 1 https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS.git _amey
(cd _amey && bash .github/pages/assemble.sh)
git clone --depth 1 https://github.com/raybeecham/claude-certified-associate-foundations.git _ray
git clone --depth 1 https://github.com/paullarionov/claude-certified-architect.git _pau
.venv/bin/python build/build.py
