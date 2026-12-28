# -*- coding: utf-8 -*-
"""Check the built site: python3 build/checks/site_checks.py  (after build/build.py)

Run this after every change to the build. It checks the OUTPUT, not the generator, so the
ALLOWED map below is deliberately a second, independent statement of which source belongs to which
certification: a group mis-tagged in build.py's SOURCES registry fails here.
"""
import collections
import json
import os
import re
import sys

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "_site")

CERTS = ["associate-foundations", "developer-foundations", "developer-professional",
         "architect-foundations", "architect-professional"]
# What may appear in each certification's sidebar. Prefixes are site paths without the leading slash.
ALLOWED = {
    "associate-foundations": ["ray-beecham/", "preporato/ccao-f/", "certprep/ccao-f/", "evg/",
                              "associate-foundations/"],
    "developer-foundations": ["preporato/ccdv-f/", "certprep/ccdv-f/", "vkorost/",
                              "developer-foundations/"],
    "developer-professional": ["ccdvp/", "certprep/ccdv-p/", "developer-professional/"],
    "architect-foundations": ["paullarionov/", "hub/", "hamza/", "preporato/cca-f/", "certprep/ccar-f/",
                              "utkarsh/foundations/", "elu/foundations/", "architect-foundations/"],
    "architect-professional": ["preporato/ccar-p/", "certprep/ccar-p/", "utkarsh/professional/",
                               "elu/professional/", "architect-professional/"],
}
KIND_LABELS = {"Practice", "Course", "Guides", "Cheat sheets", "Lesson library", "Archived"}
SRC_PREFIXES = ("ray-beecham/", "preporato/", "certprep/", "vkorost/", "ccdvp/", "paullarionov/",
                "hub/", "hamza/", "evg/", "utkarsh/", "elu/")
MAX_FOLDS_PER_CERT = 6      # Practice, Course, Guides, Cheat sheets, Lesson library, Archived
MAX_ROWS_PER_CERT = 45      # certification row + folds + the rows inside them (pages are one click down)


def hash_key(text):
    """Mirrors hashKey() in build/practice_engine.js: first 120 normalised chars, djb2, base 36."""
    t = re.sub(r"\s+", " ", str(text)).strip()[:120]
    h = 5381
    for ch in t:
        h = ((h << 5) + h + ord(ch)) & 0xFFFFFFFF
    out = ""
    if not h:
        return "s0"
    while h:
        h, r = divmod(h, 36)
        out = "0123456789abcdefghijklmnopqrstuvwxyz"[r] + out
    return "s" + out


fails = []
pages = {}
for root, _, files in os.walk(SITE):
    for fn in files:
        if fn.endswith(".html"):
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, SITE).replace("\\", "/")
            pages[rel] = open(full, encoding="utf-8", errors="ignore").read()
if not pages:
    sys.exit("nothing built in %s - run build/build.py first" % SITE)


def nav_of(html):
    m = re.search(r'<nav id="nav"[^>]*>(.*?)</nav>', html, re.S)
    return m.group(1) if m else ""


def cert_regions(nav):
    """Split the sidebar at each certification row; the Resources block is dropped."""
    parts = re.split(r'(?=<div class="nav-a nav-row nav-top)', nav)
    out = {}
    for part in parts[1:]:
        m = re.match(r'<div class="nav-a nav-row nav-top[^>]*><a class="nav-a-lbl" href="/([\w-]+)/index\.html"',
                     part)
        if m and m.group(1) in CERTS:
            out[m.group(1)] = part.split('<div class="nav-sec">Resources')[0]
    return out


def links_in(html):
    out = set()
    for h in re.findall(r'href="(/[^"#]+?)(?:#[^"]*)?"', html):
        u = h.split("?")[0].lstrip("/")
        if u.endswith("/"):
            u += "index.html"
        if not os.path.splitext(u)[1] and u + ".html" in pages:
            u += ".html"
        out.add(u)
    return out


# 1. placeholders were all filled (question counts come from the assembled bank). Pages may legitimately
#    contain {{ ... }} in example content, so only the build's own tokens are checked.
TOKENS = re.compile(r"\{\{QS\}\}|\{\{SRC\}\}|\{\{QSC:[\w-]+\}\}")
for rel, html in pages.items():
    if TOKENS.search(html):
        fails.append("unfilled build placeholder in %s: %s" % (rel, TOKENS.findall(html)[:3]))
        break

# 2. each certification's sidebar: only its own material, every page of it reachable, kinds only
nav = nav_of(pages["index.html"])
regions = cert_regions(nav)
for cert in CERTS:
    if cert not in regions:
        fails.append("no sidebar block for %s" % cert)
        continue
    region = regions[cert]
    hrefs = {u for u in links_in(region) if u.startswith(SRC_PREFIXES) or u.startswith(cert + "/")}
    foreign = sorted(u for u in hrefs if not any(u.startswith(a) for a in ALLOWED[cert]))
    if foreign:
        fails.append("%s sidebar links other certifications' material: %s" % (cert, foreign[:4]))
    folds = re.findall(r'<div class="nav-a nav-row nav-fold[^"]*"[^>]*><span>([^<]+)</span>', region)
    if len(folds) > MAX_FOLDS_PER_CERT:
        fails.append("%s has %d folds (max %d): %s" % (cert, len(folds), MAX_FOLDS_PER_CERT, folds))
    unknown = [f.split(" \u00b7 ")[0] for f in folds if f.split(" \u00b7 ")[0] not in KIND_LABELS]
    if unknown:
        fails.append("%s has folds outside the kind vocabulary: %s" % (cert, unknown))
    if len(set(folds)) != len(folds):
        fails.append("%s repeats a fold label: %s" % (cert, folds))
    rows = region.count('class="nav-a nav-row') + region.count('<a class="nav-a" href')
    if rows > MAX_ROWS_PER_CERT:
        fails.append("%s shows %d rows (max %d) - grouping is drifting back to per-source" % (cert, rows,
                                                                                               MAX_ROWS_PER_CERT))
    want = {f for f in pages
            if any(f.startswith(a) for a in ALLOWED[cert]) and f != cert + "/index.html"}
    missing = sorted(w for w in want if w not in hrefs)
    if missing:
        fails.append("%s sidebar cannot reach %d page(s), e.g. %s" % (cert, len(missing), missing[:3]))
    print("%-24s %d folds (%d rows, %d pages linked)" % (cert, len(folds), rows, len(hrefs)))

# 3. rows are grouped by kind, not by author: no fold may be named after a source
for src in ("preporato", "CorporateChittyChat", "paullarionov", "pjsofts", "Laverde97", "hamzafarooq",
            "evggzzz", "vkorost", "Ray Beecham"):
    for cert, region in regions.items():
        for fold in re.findall(r'nav-fold[^"]*"[^>]*><span>([^<]+)</span>', region):
            head = fold.split(" \u00b7 ")[0]
            if src == head:
                fails.append("%s fold in %s is named after the author, not the kind" % (src, cert))

# 3b. the practice engine is the site's main action: it must be one click deep, never inside a fold
eng, first_fold = nav.find('href="/practice-engine.html'), nav.find("nav-fold")
if eng < 0 or first_fold < eng:
    fails.append("the practice engine row is missing or buried behind a fold; it stays visible under Home")

# 4. per-certification question counts on the landing pages match the bank
bank, items = collections.Counter(), []
for fn in ("question-bank.json", "question-bank-ccdvp.json", "question-bank-extra.json"):
    fp = os.path.join(SITE, "assets", fn)
    if os.path.exists(fp):
        data = json.load(open(fp, encoding="utf-8"))
        items += data["questions"] if isinstance(data, dict) else data
bank.update(q["exam"] for q in items)
for cert in CERTS:
    body = pages.get(cert + "/index.html", "")
    m = re.search(r"([\d,]+) practice questions are in the", body)
    if not m:
        fails.append("%s landing page states no question count" % cert)
    elif int(m.group(1).replace(",", "")) != bank[cert]:
        fails.append("%s landing page says %s, bank has %d" % (cert, m.group(1), bank[cert]))
    badge = re.search(r'href="/%s/index\.html"><span>[^<]+</span></a><span class="nav-n"[^>]*>([\d,]*)<' % cert,
                      nav_of(body))
    if not badge or int((badge.group(1) or "0").replace(",", "")) != bank[cert]:
        fails.append("%s sidebar badge does not show %d questions" % (cert, bank[cert]))

# 5. no dead internal links, and nothing orphaned (a page nobody links to is unreachable in practice)
linked = set()
for rel, html in pages.items():
    for u in links_in(html):
        linked.add(u)
dead = sorted({u for rel, html in pages.items() for u in links_in(html)
               if u not in pages and not os.path.exists(os.path.join(SITE, u))})
if dead:
    fails.append("broken internal links: %s" % dead[:8])
# practice.html is a redirect stub kept for old bookmarks: nothing links to it on purpose
UNLINKED_OK = {"practice.html"}
orphans = sorted(f for f in pages if f not in linked and f not in UNLINKED_OK)
if orphans:
    fails.append("no page links to: %s" % orphans[:8])

# 6. exam-engine flavouring still describes the question it is attached to. Upstream reuses item ids
#    for different questions and rewords stems, which silently detaches hand-written flavouring; the
#    engine drops a flavouring whose h no longer matches, and these fails catch it at the build.
ENGINE_JS = os.path.join(SITE, "site-assets", "practice_engine.js")
if os.path.exists(ENGINE_JS):
    src = open(ENGINE_JS, encoding="utf-8", errors="ignore").read()
    block = src[src.index("var VARIANTS"):] if "var VARIANTS" in src else ""
    entries = {}
    lines = block.split("\n")
    for i, line in enumerate(lines):
        m = re.match(r'    "([^"]+)": \{', line)
        if not m:
            continue
        hm = re.search(r'\bh: "([^"]+)"', line + (lines[i + 1] if i + 1 < len(lines) else ""))
        entries[m.group(1)] = hm.group(1) if hm else None
    by_id = {q["id"]: q for q in items if q.get("id")}
    by_hash = {hash_key(q["question"]): q for q in items}
    orphan = [k for k in entries if k not in by_id and k not in by_hash]
    if orphan:
        fails.append("engine flavouring keyed to no question in the bank: %s" % orphan[:6])
    stale = [k for k, h in entries.items() if h and k in by_id and h != hash_key(by_id[k]["question"])]
    if stale:
        for k in stale[:6]:
            print("  stale flavouring: %s  h wants %s  | %s"
                  % (k, hash_key(by_id[k]["question"]), by_id[k]["question"][:64]))
        fails.append("%d engine flavouring entit%s written for a different question (h mismatch)"
                     % (len(stale), "y" if len(stale) == 1 else "ies"))
    plain = [k for k, h in entries.items() if h is None and k in by_id]
    if plain:
        fails.append("%d flavouring entr%s without an h stamp: %s"
                     % (len(plain), "y" if len(plain) == 1 else "ies", plain[:6]))
    naked = sum(1 for q in items if q["exam"] == "associate-foundations"
                and (q.get("id") not in entries and hash_key(q["question"]) not in entries))
    print("engine flavouring: %d entries, %d orphan, %d stale; associate items without it: %d"
          % (len(entries), len(orphan), len(stale), naked))

print("bank per certification:", {c: bank[c] for c in CERTS}, "| total", sum(bank.values()),
      "| pages", len(pages))
# --------------------------------------------------------------------------- build freshness
# Every check above reads _site, so a stale artifact passes all of them: this script once
# validated a build that never ran. Fail when the site is older than the scripts that make it.
BUILD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# A build input is anything in build/ that ends up in the output. Not this file: editing a check
# should never make a good build look stale.
newest_src = max(os.path.getmtime(os.path.join(BUILD_DIR, f)) for f in os.listdir(BUILD_DIR)
                   if f.endswith((".py", ".html", ".js", ".sh", ".md")))
if not os.path.isdir(SITE):
    fails.append("_site is missing - run build/build.py before the checks")
else:
    oldest_page = min(os.path.getmtime(os.path.join(r, f))
                      for r, _, fl in os.walk(SITE) for f in fl if f.endswith(".html"))
    if oldest_page < newest_src:
        fails.append("_site is stale: its oldest page predates the newest file in build/ "
                     "- re-run build/build.sh (or build/build.py) before trusting these checks")

# --------------------------------------------------------------------------- engine syntax
# The flavouring checks below read VARIANTS with a regex, so a missing comma between two entries
# passes them and takes the whole Exam Engine down in the browser. Parse the file if node is here.
ENGINE = os.path.join(BUILD_DIR, "practice_engine.js")


def check_engine_syntax():
    import shutil
    import subprocess
    node = shutil.which("node")
    if not node:
        print("  (node not on PATH: engine syntax not checked)")
        return
    try:
        subprocess.run([node, "--check", ENGINE], check=True, capture_output=True)
    except subprocess.CalledProcessError as exc:
        fails.append("build/practice_engine.js does not parse: %s"
                     % exc.stderr.decode("utf-8", "replace").strip().splitlines()[:3])


check_engine_syntax()

print("FAILURES:", len(fails))
for f in fails[:15]:
    print("  -", f)
sys.exit(1 if fails else 0)
