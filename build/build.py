#!/usr/bin/env python3
"""Build the Stitch-shell static site from two upstream content sources.

  site-src/  Amey Thakur CLAUDE-CERTIFICATIONS (via .github/pages/assemble.sh)
  _ray/      raybeecham associate-foundations course (cloned by the CI build)

Writes _site/. Frontend: Stitch dark design (home_body.html + site-assets/).
shortcut: Ray Beeecham's prompts/, tools/, scripts/, data/ folders are not
published (links to them fall back to GitHub); add them as pages on request.
"""
import os, re, shutil, collections
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(ROOT, ".."))
SRC = os.path.normpath(os.path.join(REPO, "_amey", "site-src"))
RAY = os.path.normpath(os.path.join(REPO, "_ray"))
PAU = os.path.normpath(os.path.join(REPO, "_pau"))
VK = os.path.normpath(os.path.join(REPO, "vendor", "vkorost"))  # frozen archive, not a clone
CCPREP = os.path.normpath(os.path.join(REPO, "_cc"))
BRZ = os.path.normpath(os.path.join(REPO, "_brz"))
PRE = os.path.normpath(os.path.join(REPO, "_pre"))
CCDVP = os.path.normpath(os.path.join(REPO, "_ccdvp"))
GW = os.path.normpath(os.path.join(REPO, "_gw"))
UT = os.path.normpath(os.path.join(REPO, "_ut"))
EVG = os.path.normpath(os.path.join(REPO, "_evg"))
HAMZA = os.path.normpath(os.path.join(REPO, "_hamza"))
HUB = os.path.normpath(os.path.join(REPO, "_hub"))
ELUF = os.path.normpath(os.path.join(REPO, "_eluf"))   # EnkrateiaLucca CCAR-F course
ELUP = os.path.normpath(os.path.join(REPO, "_elup"))   # EnkrateiaLucca CCAR-P course
OUT = os.path.normpath(os.path.join(REPO, "_site"))
RAY_GITHUB = "https://github.com/raybeecham/claude-certified-associate-foundations/blob/main/"
PAU_GITHUB = "https://github.com/paullarionov/claude-certified-architect/blob/main/"
VK_GITHUB = "https://github.com/vkorost/claude-certified-developer-guide/tree/0ece959/"  # archived commit
PRE_GITHUB = "https://github.com/preporato/claude-certification-guide/blob/main/"
CCDVP_GITHUB = "https://github.com/pjsofts/claude-certified-developer-guide/blob/main/"
CCPREP_GITHUB = "https://github.com/CorporateChittyChat/claude-certification-prep/blob/main/"
EVG_GITHUB = "https://github.com/evggzzz/ccao-f-guide/blob/main/"
HAMZA_GITHUB = "https://github.com/hamzafarooq/claude-certified-architect/blob/main/"
UT_GITHUB = "https://github.com/utkarsh1agarwal/claude-architect-exam-guide/blob/main/"
HUB_GITHUB = "https://github.com/Laverde97/claude-certification-hub/blob/gh-pages/"
ELUF_GITHUB = "https://github.com/EnkrateiaLucca/claude-architect-foundations-cert/blob/main/"
ELUP_GITHUB = "https://github.com/EnkrateiaLucca/claude-architect-pro-cert/blob/main/"

EXAMS = [
    ("associate-foundations", "Associate \u2013 Foundations"),
    ("developer-foundations", "Developer \u2013 Foundations"),
    ("developer-professional", "Developer \u2013 Professional"),
    ("architect-foundations", "Architect \u2013 Foundations"),
    ("architect-professional", "Architect \u2013 Professional"),
]
EXAM_CATEGORIES = ["Associate", "Developer", "Developer", "Architect", "Architect"]
EXAM_PAGES = [
    ("README", "Study guide"), ("cheat-sheet", "Cheat sheet"),
    ("notes", "Study notes"), ("practice-questions", "Practice questions"),
    ("mock-exam-1", "Mock exam 1"), ("mock-exam-2", "Mock exam 2"),
    ("mock-exam-3", "Mock exam 3"),
]
GUIDE_ORDER = ["README", "is-it-worth-it", "compared", "learning-paths", "courses",
               "course-notes", "study-strategy", "resources", "videos", "tracker",
               "quiz", "prompts", "practice", "registration", "policies", "faq",
               "confusions", "glossary", "program-changes", "official-sources",
               "flashcards", "share", "maintenance"]
GUIDE_TITLES = {"README": "Program guide overview"}

PAGE_JS = {
    "guide/quiz.html": ["quiz.js"],
    "guide/flashcards.html": ["flashcards.js"],
    "guide/tracker.html": ["tracker.js"],
}

ADM_TITLES = {"note": "Note", "abstract": "Summary", "info": "Info", "tip": "Tip",
              "success": "Answer and rationale", "question": "Question",
              "warning": "Warning", "failure": "Caution", "danger": "Danger",
              "bug": "Bug", "example": "Example", "quote": "Quote"}

MD = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists", "def_list"],
                       extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}})

def render_blocks(lines):
    out, buf, i, n = [], [], 0, len(lines)
    while i < n:
        line = lines[i]
        m = re.match(r"^(?:\?{3}|!{3})(\+)?\s+(?:(\w+)\s+)?(?:\"([^\"]*)\")?\s*$", line)
        if m:
            out.append(MD.reset().convert("\n".join(buf))); buf = []
            closed, kind, title = m.group(1) is None, m.group(2) or "note", m.group(3)
            body, j = [], i + 1
            while j < n:
                if lines[j].startswith("    "):
                    body.append(lines[j][4:]); j += 1
                elif not lines[j].strip():
                    body.append(""); j += 1
                else:
                    break
            while body and not body[-1].strip():
                body.pop()
            inner = render_blocks(body)
            label = title or ADM_TITLES.get(kind, kind.capitalize())
            if closed:
                out.append('<details class="adm adm-%s"><summary>%s</summary><div class="adm-body">%s</div></details>'
                           % (kind, label, inner))
            else:
                out.append('<div class="adm adm-%s static"><div class="adm-title">%s</div><div class="adm-body">%s</div></div>'
                           % (kind, label, inner))
            i = j
        else:
            buf.append(line); i += 1
    out.append(MD.reset().convert("\n".join(buf)))
    return "\n".join(out)

KNOWN_EXT = (".html", ".pdf", ".png", ".svg", ".jpg", ".jpeg", ".json", ".tsv",
             ".txt", ".js", ".css", ".xml", ".webp", ".gif")

def fix_links(html):
    def repl(m):
        path, anchor = m.group(1), m.group(2) or ""
        if re.match(r"^(https?:|mailto:|tel:|#|/site-assets|/stylesheets|/javascripts)", path):
            return m.group(0)
        if path.endswith(".md"):
            path = path[:-3] + ".html"
        path = re.sub(r"README$", "index", path)
        if not path.endswith(KNOWN_EXT):
            path = path.rstrip("/") + ".html"
        path = path.replace("README.html", "index.html")
        return 'href="%s%s"' % (path, anchor)
    return re.sub(r'href="([^"]+?)(#[^"]*)?"', repl, html)

FRONTM = re.compile(r"\A---\n(.*?)\n---\n", re.S)

def read_md(path):
    text = open(path, encoding="utf-8").read()
    title = None
    m = FRONTM.match(text)
    if m:
        t = re.search(r'^title:\s*"([^"]+)"', m.group(1), re.M)
        if t:
            title = t.group(1).strip()
        text = text[m.end():]
    html = fix_links(render_blocks(text.splitlines()))
    # companion-PDF links are dropped site-wide (asset is not shipped)
    html = re.sub(r'<a[^>]*href="[^"]*companion[^"]*\.pdf"[^>]*>(.*?)</a>', r'\1', html, flags=re.S)
    html = re.sub(r'<a class="headerlink"[^>]*>.*?</a>', "", html, flags=re.S)
    if not title:
        t = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
        title = re.sub(r"<[^>]+>", "", t.group(1)).strip() if t else os.path.basename(path)
    toc = re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', html, re.S)
    toc = [(int(l), i, re.sub(r"<[^>]+>", "", t).strip()) for l, i, t in toc]
    return title, html, toc

def prettify(stem):
    s = re.sub(r"^\d+[a-z]?[-_]\s*", "", stem)
    return s.replace("-", " ").strip().title()

# ---------------------------------------------------------------- ray content

def ray_groups():
    if not os.path.isdir(RAY):
        return []
    groups = []

    def page(rel):  # rel path with .md from repo root
        url = "ray-beecham/" + rel.replace(os.sep, "/")
        url = re.sub(r"README\.md$", "index.md", url)
        return url[:-3] + ".html"

    def add(label, prefix, items):
        pages = [(page(r), prettify(os.path.splitext(os.path.basename(r))[0]), os.path.join(RAY, r))
                 for r in items if os.path.exists(os.path.join(RAY, r))]
        if pages:
            groups.append({"label": label, "prefix": "ray-beecham/" + prefix, "pages": pages})

    docs_order = ["index.md", "certification-overview.md", "study-plan.md", "exam-strategy.md",
                  "master-cheat-sheet.md", "glossary.md", "official-resources.md",
                  "progress-tracker.md", "question-writing-guide.md"]
    extra = sorted("docs/" + f for f in os.listdir(os.path.join(RAY, "docs"))
                   if f.endswith(".md") and "docs/" + f not in docs_order)
    add("Start here & strategy", "docs/", ["docs/" + f for f in docs_order] + extra)

    mdir = os.path.join(RAY, "modules")
    if os.path.isdir(mdir):
        for mname in sorted(os.listdir(mdir)):
            mpath = os.path.join(mdir, mname)
            if not os.path.isdir(mpath):
                continue
            files = [os.path.join("modules", mname, "README.md")]
            ldir = os.path.join(mpath, "lessons")
            if os.path.isdir(ldir):
                files += [os.path.join("modules", mname, "lessons", f)
                          for f in sorted(os.listdir(ldir)) if f.endswith(".md")]
            for f in ("notes.md", "quiz.md", "flashcards.md", "lab.md"):
                if os.path.exists(os.path.join(mpath, f)):
                    files.append(os.path.join("modules", mname, f))
            mm = re.match(r"(\d+)-(.*)", mname)
            label = ("M%s \u00b7 %s" % (mm.group(1), prettify(mm.group(2)))) if mm else prettify(mname)
            add(label, "modules/" + mname + "/", files)

    for prefix, label in [("practice-exams", "Practice exams"),
                          ("patterns", "Patterns"),
                          ("case-studies", "Case studies"),
                          ("ai-systems-engineering", "AI systems engineering")]:
        base = os.path.join(RAY, prefix)
        if not os.path.isdir(base):
            continue
        files = []
        for dp, _, fs in os.walk(base):
            for f in sorted(fs):
                if f.endswith(".md"):
                    files.append(os.path.relpath(os.path.join(dp, f), RAY))
        files.sort(key=lambda p: (os.path.dirname(p) != prefix, os.path.basename(p) != "README.md", p))
        add(label, prefix + "/", files)
    return groups

def pau_groups():
    if not os.path.isdir(PAU):
        return []
    files, labels = [], [("Architect guide (EN) \u2014 full study guide", "guide_en.md"),
                         ("About this guide", "README.md")]
    for label, fn in labels:
        if os.path.exists(os.path.join(PAU, fn)):
            url = "paullarionov/" + ("index.html" if fn == "README.md" else fn[:-3] + ".html")
            files.append((url, label, os.path.join(PAU, fn)))
    if not files:
        return []
    return [{"label": "Architect guide", "prefix": "paullarionov/", "pages": files,
             "coarse": True, "what": "Architect guide"}]

def externalize(html, page_outrel, included, github=RAY_GITHUB, prefix="ray-beecham/"):
    base = os.path.dirname(page_outrel)
    def repl(m):
        url, anchor = m.group(1), m.group(2) or ""
        if url.startswith(("http", "mailto:", "tel:", "#", "/", "data:")):
            return m.group(0)
        target = os.path.normpath(os.path.join(base, url)).replace("\\", "/").lstrip("/")
        if target in included:
            return m.group(0)
        src = re.sub(r"\.html$", ".md", url).replace("index.md", "README.md")
        srcpath = re.sub("^" + re.escape(prefix), "",
                         os.path.normpath(os.path.join(base, src)).replace("\\", "/"))
        return 'href="%s%s%s"' % (github, srcpath, anchor)
    return re.sub(r'href="([^"#]+)(#[^"]*)?"', repl, html)

# ---------------------------------------------------------------- nav + shell

def scan_pages(sec_dir, preferred):
    """All .md in a site-src section dir: preferred order first, new upstream pages appended."""
    d = os.path.join(SRC, sec_dir)
    if not os.path.isdir(d):
        return []
    files = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md"))
    order = [f for f in preferred if f in files]
    order += [f for f in files if f not in order]
    return order

def read_hub(path):
    # Laverde97 hub: extract the built Quarto page (gh-pages branch) into our shell.
    raw = open(path, encoding="utf-8").read()
    m = re.search(r'<div class="quarto-title"[^>]*>(.*?)</div>', raw, re.S)
    title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else os.path.basename(path)
    mm = re.search(r'<main class="content"[^>]*>(.*?)</main>', raw, re.S)
    body = mm.group(1) if mm else raw
    body = re.sub(r'<header id="title-block-header".*?</header>', "", body, flags=re.S)
    body = re.sub(r"<(script|style)\b.*?</\1>", "", body, flags=re.S)
    body = re.sub(r'<a[^>]*quarto-back-to-top[^>]*>.*?</a>', "", body, flags=re.S)
    body = body.replace('href="/', 'href="/hub/')
    toc = re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', body, re.S)
    return title, body, toc

def hub_groups():
    base = os.path.join(HUB, "en", "certifications", "ccar-f")
    if not os.path.isdir(base):
        return []
    groups = []
    for dd in sorted(os.listdir(os.path.join(base, "domains"))):
        dpath = os.path.join(base, "domains", dd)
        if not os.path.isdir(dpath):
            continue
        num, _, rest = dd.partition("-")
        pages = []
        dindex = os.path.join(dpath, "index.html")
        if os.path.exists(dindex):
            pages.append(("hub/en/certifications/ccar-f/domains/%s/index.html" % dd,
                          "D%s \u00b7 Domain overview" % num.lstrip("0"), dindex))
        for t in sorted(os.listdir(dpath)):
            tpath = os.path.join(dpath, t)
            if not os.path.isdir(tpath):
                continue
            tm = re.match(r"ts-(\d+)-(\d+)-(.*)", t)
            tno = "%s.%s" % (tm.group(1), tm.group(2)) if tm else ""
            for f in sorted(os.listdir(tpath)):
                if not f.endswith(".html"):
                    continue
                stem = f[:-5]
                label = "%s \u00b7 %s" % (tno, "Unit overview" if stem == "index"
                                         else prettify(re.sub(r"^\d+-", "", stem)))
                pages.append(("hub/en/certifications/ccar-f/domains/%s/%s/%s.html" % (dd, t, stem),
                              label, os.path.join(tpath, f)))
        if pages:
            groups.append({"label": "D%s \u00b7 %s" % (num.lstrip("0"), prettify(rest)),
                           "prefix": "hub/en/certifications/ccar-f/domains/" + dd + "/",
                           "pages": pages})
    return groups

def evg_groups():
    if not os.path.exists(os.path.join(EVG, "guide.md")):
        return []
    return [{"label": "7-domain guide", "prefix": "evg/", "coarse": True,
             "pages": [("evg/index.html", "7-domain guide (EN)", os.path.join(EVG, "guide.md"))]}]

def hamza_groups():
    d = os.path.join(HAMZA, "cheat-sheet")
    if not os.path.isdir(d):
        return []
    pages = []
    for f in sorted(os.listdir(d)):
        if not f.startswith("domain") or not f.endswith(".md"):
            continue
        head = open(os.path.join(d, f), encoding="utf-8", errors="replace").readline().strip()
        m = re.match(r"#\s*(Domain \d+)\s*[-\u2013\u2014]\s*([^:\u2013\u2014]+?)\s*:", head)
        label = "%s \u00b7 %s" % (m.group(1), m.group(2)) if m else prettify(f[:-3])
        pages.append(("hamza/%s.html" % f[:-3], label, os.path.join(d, f)))
    return [{"label": "Domain cheats", "prefix": "hamza/", "pages": pages, "coarse": True}]

CCPREP_TRACKS = [("ccao-f", "Associate \u00b7 prep", "associate-foundations"),
                 ("ccdv-f", "Developer Foundations \u00b7 prep", "developer-foundations"),
                 ("ccdv-p", "Developer Professional \u00b7 prep", "developer-professional"),
                 ("ccar-f", "Architect Foundations \u00b7 prep", "architect-foundations"),
                 ("ccar-p", "Architect Professional \u00b7 prep", "architect-professional")]

def ccprep_groups():
    """CorporateChittyChat/claude-certification-prep (CC BY-NC-SA 4.0): per-track md guides + mocks."""
    if not os.path.isdir(CCPREP):
        return []
    groups = []
    for d, label, sec in CCPREP_TRACKS:
        dd = os.path.join(CCPREP, d)
        if not os.path.isdir(dd):
            continue
        pages = []
        for root, dirs, files in os.walk(dd):
            dirs.sort()
            for fn in sorted(files):
                if not fn.endswith(".md"):
                    continue
                rel = os.path.relpath(os.path.join(root, fn), dd).replace("\\", "/")[:-3]
                stem = rel.split("/")[-1]
                title = "About" if stem == "README" else re.sub(r"^\d+-", "", stem).replace("-", " ").title()
                pages.append(("certprep/%s/%s.html" % (d, "index" if rel == "README" else rel),
                              title, os.path.join(root, fn)))
        if pages:
            groups.append({"label": label, "prefix": "certprep/" + d + "/", "pages": pages,
                           "sec": sec, "coarse": True})
    return groups

def brz_items():
    """CCDV-F bank: Breeganzo/CCDV-F-Preparation (MIT), data/questions-*.js."""
    if not os.path.isdir(BRZ):
        return []
    import ast as _ast, re as _re
    letters = "ABCDEFG"
    out = []
    datad = os.path.join(BRZ, "data")
    for fn in sorted(os.listdir(datad)):
        if not (fn.startswith("questions-") and fn.endswith(".js")):
            continue
        txt = open(os.path.join(datad, fn), encoding="utf-8").read()
        dm = _re.search(r"Domain \d+ - ([^\n*-]+)", txt)
        dom = dm.group(1).strip() if dm else "Blueprint supplement"
        for blk in txt.split('{ id:"')[1:]:
            def g(pat):
                m = _re.search(pat, blk, _re.S)
                return _ast.literal_eval('"' + m.group(1) + '"') if m else ""
            stem = g(r'stem:\s*"((?:[^"\\]|\\.)*)"')
            om = _re.search(r"opts:\s*\[(.*?)\]", blk, _re.S)
            cm = _re.search(r"correct:\s*\[([\d,\s]+)\]", blk)
            if not stem or not om or not cm:
                continue
            opts = [_ast.literal_eval('"' + o + '"')
                    for o in _re.findall(r'"((?:[^"\\]|\\.)*)"', om.group(1), _re.S)]
            idx = [int(i) for i in cm.group(1).split(",") if i.strip()]
            if not idx or min(idx) < 0 or max(idx) >= len(opts):
                continue
            doc = g(r'doc:\{t:"(?:[^"\\]|\\.)*",\s*u:"((?:[^"\\]|\\.)*)"')
            why = g(r'why:\s*"((?:[^"\\]|\\.)*)"')
            out.append({"exam": "developer-foundations", "question": stem,
                        "options": {letters[i]: o for i, o in enumerate(opts)},
                        "answer": letters[idx[0]], "answers": [letters[i] for i in idx],
                        "multi": len(idx) > 1,
                        "rationale": (why + (" (reference: " + doc + ")" if doc else "")).strip(),
                        "domain": dom})
    return out

def vk_groups():
    if not os.path.isdir(VK):
        return []
    d = os.path.join(VK, "book", "chapters")
    if not os.path.isdir(d):
        return []
    files = sorted(f for f in os.listdir(d) if f.endswith(".md"))
    pages = [("vkorost/" + f[:-3] + ".html", prettify(f[:-3]), os.path.join(d, f)) for f in files]
    return [{"label": "CCDV-F: the decisions the exam tests", "prefix": "vkorost/", "pages": pages}]

def pre_groups():
    if not os.path.isdir(PRE):
        return []
    specs = [("ccao-f", "Associate Foundations", "associate-foundations"),
             ("ccdv-f", "Developer Foundations", "developer-foundations"),
             ("cca-f", "Architect Foundations", "architect-foundations"),
             ("ccar-p", "Architect Professional", "architect-professional")]
    names = {"README": "About", "guide": "Study guide", "practice-questions": "Practice questions"}
    groups = []
    for d, label, sec in specs:
        dd = os.path.join(PRE, d)
        if not os.path.isdir(dd):
            continue
        pages = []
        for fn in sorted(os.listdir(dd)):
            if not fn.endswith(".md"):
                continue
            stem = fn[:-3]
            pages.append(("preporato/%s/%s.html" % (d, "index" if stem == "README" else stem),
                          names.get(stem, prettify(stem)), os.path.join(dd, fn)))
        if pages:
            groups.append({"label": label, "prefix": "preporato/" + d + "/", "pages": pages,
                           "sec": sec, "coarse": True})
    return groups

def nav_dropdown(items, url, label, pages, active, raw=None):
    items.append('<div class="nav-a nav-row nav-top%s">'
                 '<a class="nav-a-lbl" href="%s"><span>%s</span></a>'
                 '<button class="nav-x" aria-expanded="%s" title="Expand or collapse">'
                 '<span class="material-symbols-outlined text-[16px]">expand_more</span></button></div>'
                 % (" nav-active" if active else "", url, label, "true" if active else "false"))
    items.append('<div class="nav-sub%s">' % (" open" if active else "")
                 + (raw if raw is not None else "".join('<a href="%s">%s</a>' % (u, lbl) for u, lbl in pages))
                 + "</div>")

def _normq(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())

def dedup_list(items, seen):
    keep = []
    for q in items:
        k = _normq(q["question"])
        if k in seen:
            continue
        seen.add(k)
        keep.append(q)
    return keep

def bank_extra():
    """Extra practice-bank questions: raybeecham module bank (JSON) + preporato practice questions (md)."""
    import json as _json, re as _re
    out = []
    rayjp = os.path.join(RAY, "data", "questions.json")
    if os.path.exists(rayjp):
        mods = {}
        for mname in sorted(os.listdir(os.path.join(RAY, "modules"))):
            mm = _re.match(r"(\d+)-(.+)", mname)
            if mm:
                mods[int(mm.group(1))] = "M%s \u00b7 %s" % (mm.group(1), prettify(mm.group(2)))
        for q in _json.load(open(rayjp, encoding="utf-8")):
            out.append({"exam": "associate-foundations", "question": q["scenario"],
                        "options": q["options"], "answer": q["answer"],
                        "rationale": q.get("rationale", ""),
                        "domain": mods.get(q.get("domain"), "General")})
    prem = {"ccao-f": "associate-foundations", "ccdv-f": "developer-foundations",
            "ccdv-p": "developer-professional", "cca-f": "architect-foundations",
            "ccar-p": "architect-professional"}
    for d, exam in prem.items():
        fp = os.path.join(PRE, d, "practice-questions.md")
        if not os.path.exists(fp):
            continue
        txt = open(fp, encoding="utf-8").read().replace("\r\n", "\n")
        for bq in _re.finditer(r"### Question \d+\s*\n(.*?)(?=\n### |\n## |\Z)", txt, _re.S):
            blk = bq.group(1)
            opts = dict(_re.findall(r"^- \*\*([A-E])\.\*\*\s*(.*)$", blk, _re.M))
            ans = _re.search(r"<summary>Answer</summary>\s*\n\n?(.*)", blk, _re.S)
            if not opts or not ans:
                continue
            body = ans.group(1).split("</details>")[0].strip()
            mb = _re.match(r"\*\*([^*]+?)\.?\*\*", body)
            letters = _re.findall(r"\b[A-E]\b", mb.group(1)) if mb else []
            if not letters or not set(letters) <= set(opts):
                continue
            dm = _re.search(r"\n?\*([^*\n]+)\*\n", blk)
            qtext = _re.sub(r"^\*[^*\n]+\*\s*\n+", "", blk.split("\n- **A.**")[0]).strip()
            out.append({"exam": exam, "question": qtext, "options": opts,
                        "answer": letters[0], "answers": letters, "multi": len(letters) > 1,
                        "rationale": _re.sub(r"^\*\*[^*]+\.\*\*\s*", "", body).replace("\n", " ").strip(),
                        "domain": dm.group(1) if dm else "General"})
    gwp = os.path.join(GW, "questions.js")
    if os.path.exists(gwp):
        import ast as _ast
        x = open(gwp, encoding="utf-8", errors="replace").read()
        gwdom = dict((i, n) for i, n in _re.findall(r"\{ id: (\d+), name: \"([^\"]+)\"", x))
        letters = "ABCDEFG"
        def _jsstr(p, blk):
            m = _re.search(p + r':\s*"((?:[^"\\]|\\.)*)"', blk, _re.S)
            return _ast.literal_eval('"' + m.group(1) + '"') if m else ""
        for blk in _re.split(r"\n  \{", x)[1:]:
            q = _jsstr("question", blk)
            om = _re.search(r"options:\s*\[(.*?)\]", blk, _re.S)
            cor = _re.search(r"correct:\s*\[([\d,\s]+)\]", blk)
            if not q or not om or not cor:
                continue
            opts = [_ast.literal_eval('"' + o + '"') for o in _re.findall(r'"((?:[^"\\]|\\.)*)"', om.group(1), _re.S)]
            idx = [int(i) for i in cor.group(1).split(",") if i.strip()]
            if not idx or max(idx) >= len(opts):
                continue
            out.append({"exam": "developer-foundations", "question": q,
                        "options": {letters[i]: o for i, o in enumerate(opts)},
                        "answer": letters[idx[0]], "answers": [letters[i] for i in idx],
                        "multi": len(idx) > 1, "rationale": _jsstr("rationale", blk),
                        "domain": gwdom.get((_re.search(r"domain: (\d+)", blk) or ["", ""])[1], "General")})
    out += ut_items()
    out += brz_items()
    out += pau_items()
    out += elu_items()
    return out

def ut_items():
    """utkarsh1agarwal architect mock exams (MIT): 6x60 CCAR-F + 3x70 CCAR-P, questions/answers md pairs."""
    out = []
    for ddir, exam in ((os.path.join(UT, "mock-exam"), "architect-foundations"),
                       (os.path.join(UT, "professional", "mock-exam"), "architect-professional")):
        if not os.path.isdir(ddir):
            continue
        import glob as _glob
        for qp in sorted(_glob.glob(os.path.join(ddir, "exam-*-questions.md"))):
            ap = qp.replace("-questions.md", "-answers.md")
            if not os.path.exists(ap):
                continue
            def rd(p):
                raw = open(p, "rb").read()
                try:
                    t = raw.decode("utf-8")
                except UnicodeDecodeError:
                    t = raw.decode("cp1252")
                return t.replace("\r\n", "\n").replace("\ufffd", "\u2014")
            qt, at = rd(qp), rd(ap)
            hdr = next((l for l in at.split("\n")[:10] if "Domain tags" in l), "")
            dmap = dict((t, n.strip()) for t, n in re.findall(r"\*\*(D\d)\*\*\s*([A-Za-z][A-Za-z ,&]+?)\s*(?=[—*]|\n|$)", hdr))
            qs, scen, lines, i = {}, "General", qt.split("\n"), 0
            while i < len(lines):
                m = re.match(r"## (?!How|Scoring|Answer)(.*)", lines[i])
                if m:
                    scen = m.group(1).strip()
                m = re.match(r"\*\*(?:Q)?(\d+)[.\s(]", lines[i])
                if m:
                    n = int(m.group(1))
                    text = re.sub(r"^\*\*(?:Q)?\d+\.?\s*(\([^)]*\))?\s*\*\*\s*", "", lines[i]).strip()
                    i += 1
                    opts = {}
                    while i < len(lines):
                        om = re.match(r"- ([A-Z])\) (.*)", lines[i])
                        if om:
                            opts[om.group(1)] = om.group(2).strip()
                        elif opts and lines[i].strip() == "":
                            break
                        elif not opts:
                            text += " " + lines[i].strip()
                        else:
                            break
                        i += 1
                    qs[(scen, n)] = (text, opts)
                    continue
                i += 1
            ans, scen = {}, "General"
            for line in at.split("\n"):
                m = re.match(r"## (?!How|Scoring|Answer)(.*)", line)
                if m:
                    scen = m.group(1).strip()
                    continue
                m = re.match(r"\*\*(?:Q)?(\d+)\.?\s*Answer:\s*([^*]+)\*\*(?:\s*\*\((D\d)\)\*)?(?:\s*[—–-]+\s*(.*))?", line)
                if m:
                    ans[(scen, int(m.group(1)))] = (re.findall(r"[A-E]", m.group(2).replace("and", "")),
                                                    (m.group(4) or "").strip().replace(" ? ", " \u2014 "),
                                                    dmap.get(m.group(3), "General"))
            for key, (text, opts) in qs.items():
                if key not in ans or not text or len(opts) < 3 or len(text) < 20:
                    continue
                letters, rat, dom = ans[key]
                if not letters or len(rat) < 10 or not set(letters) <= set(opts):
                    continue
                if dom == "General":
                    d0 = re.sub(r"^(Scenario \d+|Part \d+): ", "", key[0])
                    d0 = re.sub(r" \(Items? .*\)$", "", d0)
                    d0 = re.sub(r"Questions? \d+.*$", "", d0).strip()
                    dom = d0 if len(d0) > 3 and not d0[0].isdigit() else "Core topics"
                out.append({"exam": exam, "question": text, "options": opts,
                            "answer": letters[0], "answers": letters, "multi": len(letters) > 1,
                            "rationale": rat, "domain": dom})
    return out

def pau_items():
    """paullarionov exam banks, exams/<track>/questions.en.json. Upstream has **no license**: served with
    attribution and takedown on request, like gwythyr and the Laverde97 library. His items are two-part
    (scenario + stem), so they are joined; his per-option notes become the rationale, which is what makes a
    two-line stem answerable. Item ids are deliberately dropped - upstream reuses them, and the engine
    addresses these by stem hash."""
    import json as _json
    tracks = [("ccao-f", "associate-foundations"), ("ccdv-f", "developer-foundations"),
              ("ccdv-p", "developer-professional"), ("ccar-f", "architect-foundations"),
              ("ccar-p", "architect-professional")]
    out = []
    for d, exam in tracks:
        fp = os.path.join(PAU, "exams", d, "questions.en.json")
        if not os.path.exists(fp):
            continue
        j = _json.load(open(fp, encoding="utf-8"))
        dom = {x.get("id"): x.get("name") for x in j.get("blueprint", {}).get("domains", [])}
        for q in j.get("questions", []):
            opts, expl = q.get("options") or {}, q.get("explanations") or {}
            ans = q.get("answer")
            letters = ans if isinstance(ans, list) else ([ans] if ans else [])
            letters = [c for c in letters if c in opts]
            stem = " ".join(x.strip() for x in (q.get("scenario", ""), q.get("question", "")) if x and x.strip())
            if not stem or len(opts) < 2 or not letters:
                continue
            out.append({"exam": exam, "question": stem, "options": opts, "selfcase": True,
                        "answer": letters[0], "answers": letters, "multi": len(letters) > 1,
                        "rationale": " \u00b7 ".join("%s: %s" % (k, expl[k]) for k in sorted(expl)
                                                     if expl.get(k)),
                        "domain": dom.get(q.get("domain"), "General")})
    return out


def elu_domains(dd):
    """D1..D7 to domain name, read out of the course's own blueprint table (| D1 | Name | 27% | 16 | ...).
    Falls back to the bare code if that table ever moves, so a label is never invented."""
    fp = os.path.join(dd, "lessons", "00-exam-blueprint.md")
    map = {}
    if os.path.exists(fp):
        for code, name in re.findall(r"^\|\s*(D\d)\s*\|\s*([^|]+?)\s*\|",
                                     open(fp, encoding="utf-8").read(), re.M):
            map[code] = name
    lessons = os.path.join(dd, "lessons")
    for fn in sorted(os.listdir(lessons)) if os.path.isdir(lessons) else []:
        if not fn.endswith(".md"):
            continue
        head = open(os.path.join(lessons, fn), encoding="utf-8").read(700)
        t = re.search(r"^# (?:Lesson \d+: )?(.+)$", head, re.M)
        for code in re.findall(r"\*\*Exam domain:\*\* (D\d)", head):
            if code not in map and t:
                map[code] = t.group(1).strip()
    return map


def elu_items():
    """EnkrateiaLucca's two Architect courses: questions/questions.json, 60 original scenario items each,
    one answer per item except his select:2 pairs, with a per-distractor note in "wrong". Upstream has
    **no license**: attribution only, removal on request, like gwythyr and Laverde97. His "scenario" field
    is a topic label rather than case text, so the stem is kept exactly as written."""
    import json as _json
    out = []
    for dd, exam in ((ELUF, "architect-foundations"), (ELUP, "architect-professional")):
        fp = os.path.join(dd, "questions", "questions.json")
        if not os.path.exists(fp):
            continue
        dom = elu_domains(dd)
        for q in _json.load(open(fp, encoding="utf-8")):
            opts, wrong = q.get("options") or {}, q.get("wrong") or {}
            ans = q.get("answer")
            letters = ans if isinstance(ans, list) else ([ans] if ans else [])
            letters = [c for c in letters if c in opts]
            stem = (q.get("stem") or "").strip()
            if not stem or len(opts) < 2 or not letters:
                continue
            notes = " ".join("%s: %s" % (k, wrong[k]) for k in sorted(wrong) if wrong.get(k))
            out.append({"exam": exam, "question": stem, "options": opts,
                        "answer": letters[0], "answers": letters, "multi": len(letters) > 1,
                        "rationale": " ".join(x for x in ((q.get("why") or "").strip(), notes) if x),
                        "domain": dom.get(q.get("domain"), q.get("domain") or "General")})
    return out


def elu_guide_groups():
    """The lessons that go with those banks: blueprint first, domain lessons in order, exam strategy last -
    his file numbering already gives that order."""
    groups = []
    for dd, key, sec in ((ELUF, "foundations", "architect-foundations"),
                         (ELUP, "professional", "architect-professional")):
        lessons = os.path.join(dd, "lessons")
        if not os.path.isdir(lessons):
            continue
        pages = [("elu/%s/%s.html" % (key, f[:-3]), prettify(f[:-3]), os.path.join(lessons, f))
                 for f in sorted(os.listdir(lessons)) if f.endswith(".md")]
        if pages:
            groups.append({"label": "Architect course \u00b7 EnkrateiaLucca", "prefix": "elu/" + key + "/",
                           "pages": pages, "sec": sec, "coarse": True})
    return groups


def ut_guide_groups():
    """utkarsh1agarwal study guides (MIT): study-guide/ is Architect-Foundations, professional/study-guide/
    is Architect-Professional. Only the mock exams were harvested before; the guides were sitting unused."""
    titles = {"about-the-exam": "About the exam", "study-plan": "Study plan", "faq": "FAQ",
              "resources": "Resources", "scenarios": "Scenarios overview"}
    order = {"about-the-exam": 0, "study-plan": 1}
    groups = []
    for d, key, label, sec in (("study-guide", "foundations", "Foundations study guide", "architect-foundations"),
                               ("professional/study-guide", "professional", "Professional study guide",
                                "architect-professional")):
        dd = os.path.join(UT, *d.split("/"))
        if not os.path.isdir(dd):
            continue
        names = [f[:-3] for f in os.listdir(dd) if f.endswith(".md")]
        def rank(stem):
            m = re.match(r"domain-(\d+)", stem)
            return (order.get(stem, 2 if m else 3), int(m.group(1)) if m else 0, stem)
        pages = []
        for stem in sorted(names, key=rank):
            if stem == "cheat-sheet":
                pages.append(("utkarsh/%s/cheat-sheet.html" % key, "Cheat sheet",
                              os.path.join(dd, stem + ".md")))
                continue
            pages.append(("utkarsh/%s/%s.html" % (key, stem), titles.get(stem, prettify(stem)),
                          os.path.join(dd, stem + ".md")))
        if pages:
            groups.append({"label": label, "prefix": "utkarsh/" + key + "/", "pages": pages,
                           "sec": sec, "coarse": True})
    return groups


def ccdvp_groups():
    if not os.path.isdir(CCDVP):
        return []
    groups = []
    top = [("ccdvp/%s.html" % ("index" if fn == "README.md" else fn[:-3].lower()), label,
            os.path.join(CCDVP, fn))
           for fn, label in [("README.md", "Overview & hands-on guide"), ("STUDY-PLAN.md", "Study plan"),
                             ("CHEATSHEET.md", "Cheat sheet")]
           if os.path.exists(os.path.join(CCDVP, fn))]
    if top:
        groups.append({"label": "CCDV-P overview", "prefix": "ccdvp/index", "pages": top,
                       "coarse": True, "what": "Overview & study plan"})
    ddir = os.path.join(CCDVP, "domains")
    if os.path.isdir(ddir):
        for d in sorted(os.listdir(ddir)):
            src = os.path.join(ddir, d, "README.md")
            if os.path.isdir(os.path.join(ddir, d)) and os.path.exists(src):
                groups.append({"label": prettify(d), "prefix": "ccdvp/" + d + "/", "kind": "course",
                               "pages": [("ccdvp/%s/index.html" % d, prettify(d), src)]})
    return groups

# A certification's sidebar is grouped by what the material IS, not by who wrote it: readers look for
# "the practice exams", not for "preporato". Authorship survives as a label, and the Sources page and
# each certification's material index stay the credit surface.
KINDS = ["practice", "course", "guides", "cheats", "library", "archived"]
KIND_LABEL = {"practice": "Practice", "course": "Course", "guides": "Guides",
              "cheats": "Cheat sheets", "library": "Lesson library", "archived": "Archived"}
# What a coarse per-certification group is, once the certification name (already the header above it)
# is not repeated: "Exam guide", not "Architect Foundations".
WHAT = {"amey": "Study guide", "ray-beecham": "Course", "evg": "7-domain guide", "pre": "Exam guide",
        "ccprep": "Prep guide", "vk": "CCDV-F book", "ccdvp": "Domain notes", "pau": "Architect guide",
        "hub": "Lesson library", "hamza": "Domain cheats", "ut": "Study guide",
        "eluf": "Course lessons", "elup": "Course lessons"}
# Some sources publish no per-page upstream link, so the pages carry their own attribution line. He
# ships no LICENSE file: the line names the author, links the repo, and says removal is on request.
NOTE_ELU = (
    '<p class="font-body-sm text-body-sm text-on-surface-variant" style="margin-top:2.5rem;'
    'border-top:1px solid rgba(128,128,128,.25);padding-top:1rem">'
    'Lessons and questions by <a href="https://github.com/EnkrateiaLucca/%s" rel="noopener"'
    ' target="_blank">EnkrateiaLucca</a>, from his %s course. Upstream ships no LICENSE file, so'
    ' this is served with attribution only and removed on request.</p>')

WHAT_KIND = {"practice": "Practice questions", "cheats": "Cheat sheet"}
# Pages that are practice or a cheat sheet rather than reading, by source and url. Anything a source
# does not list here keeps the kind on its SOURCES row.
PRACTICE_URL = {"amey": r"practice-questions|mock-exam", "ray-beecham": r"^ray-beecham/practice-exams/",
                "pre": r"practice-questions", "ccprep": r"/practice/|mock-exam",
                "pau": r"practical_test", "ccdvp": r"/exam/"}
CHEATS_URL = {"amey": r"cheat-sheet", "ccdvp": r"cheatsheet", "ray-beecham": r"master-cheat-sheet",
              "ut": r"utkarsh/.*/cheat-sheet"}


def page_kind(key, url, default):
    for table, kind in ((PRACTICE_URL, "practice"), (CHEATS_URL, "cheats")):
        if re.search(table.get(key) or "(?!)", url):
            return kind
    return default


def group_what(src, g, kind):
    if g.get("what"):
        return g["what"]
    if g.get("coarse"):
        return WHAT_KIND.get(kind, WHAT.get(src["key"], KIND_LABEL[kind]))
    return g["label"]


def cert_buckets(sec, own, sources):
    """Everything for one certification, bucketed: [(kind, [(what, author, pages)])] in KINDS order."""
    out = {}
    for url, label in own:
        if url == "/%s/index.html" % sec:  # the certification's own row already links here
            continue
        out.setdefault(page_kind("amey", url, "guides"), []).append((label, "Amey", [(url, label)]))
    for src in sources:
        for g in src["groups"]:
            if g.get("sec") != sec:
                continue
            split = {}
            for url, label, _ in g["pages"]:
                split.setdefault(page_kind(src["key"], url, g.get("kind", src["kind"])), []).append((url, label))
            for kind, pages in split.items():
                what = pages[0][1] if len(pages) == 1 < len(g["pages"]) else group_what(src, g, kind)
                out.setdefault(kind, []).append((what, src["by"], pages))
        for url, label in src.get("extra", []):  # a copied-through app belongs where that source's pages do
            if not any(g.get("sec") == sec for g in src["groups"]):
                continue
            out.setdefault(page_kind(src["key"], url, "practice"), []).append((label, src["by"], [("/" + url.lstrip("/"), label)]))
    return [(k, out[k]) for k in KINDS if k in out]


def rel(url):
    return url.lstrip("/")


def cert_nav_block(items, sec, title, own, sources, current_url, current_sec):
    """One certification's whole sidebar tree: certification row, then its kind folds."""
    cur = current_sec == sec
    items.append('<div class="nav-a nav-row nav-top%s">'
                 '<a class="nav-a-lbl" href="/%s/index.html"><span>%s</span></a>'
                 '<span class="nav-n" title="practice questions in this certification">{{QSC:%s}}</span>'
                 '<button class="nav-x" aria-expanded="%s" title="Expand or collapse">'
                 '<span class="material-symbols-outlined text-[16px]">expand_more</span></button></div>'
                 % (" nav-active" if cur else "", sec, title, sec, "true" if cur else "false"))
    body = []
    for kind, rows in cert_buckets(sec, own, sources):
        nav_kind(body, sec, kind, rows, current_url)
    items.append('<div class="nav-sect%s">' % (" open" if cur else "") + "".join(body) + "</div>")


def nav_kind(items, sec, kind, rows, current_url):
    """One fold (Practice / Course / Guides / ...) holding every source's material of that kind."""
    authors = sorted({a for _, a, _ in rows if a})
    label = KIND_LABEL[kind] + (" \u00b7 " + authors[0] if len(authors) == 1 else "")
    here = any(current_url.startswith(rel(u)) for _, _, ps in rows for u, _ in ps)
    items.append('<div class="nav-a nav-row nav-fold%s%s" data-k="%s/%s" role="button" tabindex="0"'
                 ' aria-expanded="%s"><span>%s</span>'
                 '<span class="material-symbols-outlined text-[16px] nav-chev">expand_more</span></div>'
                 % (" open" if here else "", " nav-cur" if here else "", sec, kind,
                    "true" if here else "false", label))
    if len(rows) == 1:  # one group in this kind: show its pages, no pointless extra level
        items.append('<div class="nav-sub%s">' % (" open" if here else "")
                     + "".join('<a href="/%s">%s</a>' % (rel(u), l) for u, l in rows[0][2]) + "</div>")
        return
    items.append('<div class="nav-sect%s">' % (" open" if here else ""))
    for what, author, pages in rows:
        name = what + (" \u00b7 " + author if len(authors) > 1 and author else "")
        if len(pages) == 1:
            items.append('<a class="nav-a" href="/%s"><span>%s</span></a>' % (rel(pages[0][0]), name))
            continue
        act = any(current_url.startswith(rel(u)) for u, _ in pages)
        items.append('<div class="nav-a nav-row%s"><a class="nav-a-lbl" href="/%s"><span>%s</span></a>'
                     '<button class="nav-x" aria-expanded="%s" title="Expand or collapse">'
                     '<span class="material-symbols-outlined text-[16px]">expand_more</span></button></div>'
                     % (" nav-active" if act else "", rel(pages[0][0]), name, "true" if act else "false"))
        items.append('<div class="nav-sub%s">' % (" open" if act else "")
                     + "".join('<a href="/%s">%s</a>' % (rel(u), l) for u, l in pages) + "</div>")
    items.append("</div>")


def cert_material_html(sec, title, sources):
    """Index of every upstream's material for one certification, appended to that certification's own page."""
    rows = []
    for src in sources:
        gs = [g for g in src["groups"] if g.get("sec") == sec]
        if not gs:
            continue
        n = sum(len(g["pages"]) for g in gs)
        parts = ", ".join('<a href="/%s">%s</a>' % (g["pages"][0][0], g["label"]) for g in gs)
        parts += "".join(', <a href="/%s">%s</a>' % (u, lbl) for u, lbl in src.get("extra", []))
        rows.append("<li><strong>%s</strong> \u2014 %d page%s (%s)</li>" % (src["nav"], n, "" if n == 1 else "s", parts))
    return ('<h2 id="all-study-material">All study material for this certification</h2>\n'
            '<p>{{QSC:' + sec + '}} practice questions are in the <a href="/practice-engine.html">practice engine</a>, '
            'mixed from every source and re-shuffled each session. Everything written for %s lives here; the '
            'sidebar above lists the same material.</p>\n<ul>\n%s\n</ul>\n'
            % (title, "\n".join(rows)))


def cert_of(current_url, sources):
    """The certification a page belongs to: its own certification directory, else the group holding it.
    (current_sec is the *section* - "ccdvp", "guide" - which is not the same thing.)"""
    if not current_url:
        return None
    for sec, _title in EXAMS:
        if current_url.startswith(sec + "/"):
            return sec
    for src in sources:
        for g in src["groups"]:
            if current_url.startswith(g["prefix"]):
                return g.get("sec")
    return None


def nav_html(current_sec, current_url="", exam_pages=None, guide_order=None, sources=()):
    items = ['<a class="nav-a%s" href="/index.html"><span>Home</span></a>'
             % (" nav-active" if current_sec is None else "")]
    # The engine is the thing readers come for, so it stays visible without opening anything. From a
    # certification's pages it opens that certification's deck.
    exam = cert_of(current_url, sources)
    items.append('<a class="nav-a%s" href="/practice-engine.html%s"><span>Practice engine</span></a>'
                 % (" nav-active" if current_sec == "engine" else "",
                    "?exam=" + exam if exam else ""))
    for idx, (sec, st) in enumerate(EXAMS):
        if idx == 0 or EXAM_CATEGORIES[idx] != EXAM_CATEGORIES[idx - 1]:
            items.append('<div class="nav-sec">%s</div>' % EXAM_CATEGORIES[idx])
        own = [("/%s/%s.html" % (sec, "index" if f == "README" else f),
                dict(EXAM_PAGES).get(f, prettify(f)))
               for f in (exam_pages or {}).get(sec, [])]
        cert_nav_block(items, sec, st, own, sources, current_url, current_sec)
    items.append('<div class="nav-sec">Resources</div>')
    cur = current_sec == "guide"
    nav_dropdown(items, "/guide/index.html", "Program guide",
                 [("/guide/%s.html" % ("index" if f == "README" else f),
                   GUIDE_TITLES.get(f, f.replace("-", " ").title()))
                  for f in (guide_order or GUIDE_ORDER)], cur)
    items.append('<a class="nav-a%s" href="/certificates/index.html"><span>Certificates</span></a>'
                 % (" nav-active" if current_sec == "certificates" else ""))
    items.append('<a class="nav-a" href="/index.html#sources"><span>Sources &amp; references</span></a>')
    return "\n".join(items)

SHELL = """<!DOCTYPE html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<script>try{document.documentElement.dataset.theme=localStorage.getItem("cc-theme")||"light"}catch(e){document.documentElement.dataset.theme="light"}</script>
<title>%(title)s \u00b7 Claude Certifications</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" rel="stylesheet">
<script src="https://cdn.tailwindcss.com"></script>
<script src="/site-assets/tw.js"></script>
<link rel="stylesheet" href="/stylesheets/extra.css">
<link rel="stylesheet" href="/site-assets/site.css">
<link rel="icon" type="image/svg+xml" href="/site-assets/favicon.svg">
</head><body class="bg-surface font-body-md text-body-md text-on-surface antialiased overflow-x-hidden">
<aside id="left-sidebar" class="left-sidebar"><div class="px-6 mb-6 flex items-center gap-3">
<div class="w-7 h-7 rounded-lg bg-primary-container flex items-center justify-center"><span class="material-symbols-outlined text-on-primary-container text-[18px]">verified</span></div>
<span class="font-headline-sm text-headline-sm text-on-surface tracking-tight">Claude Certs</span></div>
<nav id="nav" class="flex-1 px-4 space-y-1 overflow-y-auto">%(nav)s</nav></aside>
<div id="content-wrapper" class="content-wrapper wide"><header class="top-header">
<div class="flex items-center gap-3">
<button id="toggle-left" class="hbtn" title="Toggle sidebar"><span class="material-symbols-outlined text-[20px]">menu</span></button>
<span class="font-headline-sm text-headline-sm text-on-surface">Claude Certifications</span>
<span class="font-label-sm text-label-sm px-2 py-0.5 rounded bg-surface-interactive text-text-secondary">Docs</span></div>
<div class="flex items-center gap-3">
<div class="relative hidden md:flex items-center bg-surface-interactive rounded-lg px-3 py-1.5 w-56">
<span class="material-symbols-outlined text-text-secondary text-[18px] mr-2">search</span>
<input id="nav-search" class="bg-transparent font-body-sm text-body-sm text-on-surface placeholder-text-secondary focus:outline-none w-full" placeholder="Filter pages" type="text"></div>
<button id="theme-toggle" class="hbtn" title="Toggle dark / light theme" aria-label="Toggle dark or light theme"><span class="material-symbols-outlined text-[18px]">dark_mode</span></button>
<button id="toggle-toc" class="hbtn"><span class="material-symbols-outlined text-[18px] text-primary">toc</span><span class="hidden sm:inline">Contents</span></button>
<a class="hbtn" href="https://github.com/mkmkmkHL/claude-cert-web" rel="noopener" target="_blank"><span class="material-symbols-outlined text-[18px]">code</span><span class="hidden sm:inline">GitHub</span></a></div></header>
<main class="pt-16 min-h-screen" id="main-content"><div class="%(maincls)s">
%(crumb)s<article class="prose">%(body)s</article></div>
%(prevnext)s</main></div>
<aside id="toc-drawer" class="toc-drawer"><div class="flex items-center justify-between mb-4 pb-3 border-b border-border-warm/30">
<span class="font-label-sm text-label-sm uppercase font-semibold text-text-primary tracking-wider">On this page</span>
<button id="close-toc" class="p-1 rounded-lg text-text-secondary hover:text-on-surface"><span class="material-symbols-outlined text-[18px]">close</span></button></div>
<ul class="space-y-2 font-body-sm text-body-sm">%(toc)s</ul></aside>
<script>
(function(){
 var sb=document.getElementById('left-sidebar'),cw=document.getElementById('content-wrapper'),
     tg=document.getElementById('toggle-left'),open=window.innerWidth>=1024;
 function apply(){sb.classList.toggle('sb-hidden',!open);cw.classList.toggle('wide',open);}
 tg.onclick=function(){open=!open;apply();};apply();
 sb.addEventListener('click',function(e){  // mobile: tapping a nav link navigates, then closes the drawer
   if(window.innerWidth<1024&&e.target.closest('a')){open=false;apply();}});
 document.addEventListener('click',function(e){  // mobile: tapping outside the drawer closes it
   if(open&&window.innerWidth<1024&&!e.target.closest('#left-sidebar')&&!e.target.closest('#toggle-left')){open=false;apply();}});
 var dr=document.getElementById('toc-drawer'),tt=document.getElementById('toggle-toc'),
     ct=document.getElementById('close-toc');
 tt.onclick=function(){dr.classList.toggle('open');};if(ct)ct.onclick=function(){dr.classList.remove('open');};
 var q=document.getElementById('nav-search');
 if(q)q.oninput=function(){var v=q.value.toLowerCase();
   document.querySelectorAll('#nav .nav-sub, #nav .nav-sect').forEach(function(s){
     if(v){if(s.dataset.was===undefined)s.dataset.was=s.classList.contains('open')?'1':'0';s.classList.add('open');}
     else{if(s.dataset.was==='0')s.classList.remove('open');delete s.dataset.was;}});
   document.querySelectorAll('#nav a').forEach(function(a){
     a.style.display=a.textContent.toLowerCase().indexOf(v)<0?'none':'';});};
 var th=document.getElementById('theme-toggle');
 document.querySelectorAll('.nav-x').forEach(function(b){
   b.onclick=function(){var sub=b.parentNode.nextElementSibling;
     var open=sub.classList.toggle('open');
     b.setAttribute('aria-expanded',open);};});
 var navKey='cc-nav-open',navPref={};try{navPref=JSON.parse(localStorage.getItem(navKey))||{};}catch(e){}
 document.querySelectorAll('#nav .nav-fold').forEach(function(h){var sub=h.nextElementSibling,k=h.dataset.k;
   function set(on){h.classList.toggle('open',on);h.setAttribute('aria-expanded',on);
     if(sub)sub.classList.toggle('open',on);}
   if(navPref[k]!==undefined&&!h.classList.contains('nav-cur'))set(navPref[k]=='1');  // where you are stays open
   h.onclick=function(){var on=!h.classList.contains('open');set(on);navPref[k]=on?'1':'0';
     try{localStorage.setItem(navKey,JSON.stringify(navPref));}catch(e){}};
   h.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();h.click();}};});
 function paint(t){if(th)th.querySelector('span').textContent=t==='dark'?'light_mode':'dark_mode';}
 paint(document.documentElement.dataset.theme);
 if(th)th.onclick=function(){
   var t=document.documentElement.dataset.theme==='dark'?'light':'dark';
   document.documentElement.dataset.theme=t;paint(t);
   try{localStorage.setItem('cc-theme',t);}catch(e){}};
})();
</script></body></html>"""

def crumb(sect, sect_url, title):
    parts = ['<a href="/index.html">Home</a>', '<span class="text-text-secondary">/</span>',
             '<a href="%s">%s</a>' % (sect_url, sect), '<span class="text-text-secondary">/</span>',
             '<span class="text-on-surface">%s</span>' % title]
    return '<nav class="crumb">' + " ".join(parts) + "</nav>"

def toc_html(toc):
    return "".join('<li><a class="toc-%d" href="#%s">%s</a></li>' % (l, i, t) for l, i, t in toc)

def prevnext_html(idx, titles):
    def side(i, txt, cls):
        if 0 <= i < len(titles):
            return '<a class="pn-link %s" href="/%s">%s</a>' % (cls, titles[i][1], txt % titles[i][0])
        return "<span></span>"
    return ('<footer class="pn">%s<div class="pn-mid">Unofficial study hub \u00b7 content \u00a9 its authors (see Sources)</div>%s</footer>'
            % (side(idx - 1, "\u2190 %s", "pn-prev"), side(idx + 1, "%s \u2192", "pn-next")))

def main():
    # ---- collect page list: (src_abs, outrel, sect, sect_url, ray_group_or_none)
    pages = []
    exam_pages = {sec: scan_pages(sec, [f for f, _ in EXAM_PAGES]) for sec, _ in EXAMS}
    guide_order = scan_pages("guide", GUIDE_ORDER)
    for sec, st in EXAMS:
        for f in exam_pages[sec]:
            src = os.path.join(SRC, sec, f + ".md")
            pages.append((src, "%s/%s.html" % (sec, "index" if f == "README" else f),
                          st, "/%s/index.html" % sec, sec, None, None))
    for f in guide_order:
        src = os.path.join(SRC, "guide", f + ".md")
        pages.append((src, "guide/%s.html" % ("index" if f == "README" else f),
                      "Program guide", "/guide/index.html", "guide", None, None))
    pages.append((os.path.join(SRC, "certificates", "README.md"), "certificates/index.html",
                  "Resources", "/certificates/index.html", "certificates", None, None))

    ray = ray_groups()
    pau = pau_groups()
    vk = vk_groups()  # vendored frozen archive (see vendor/vkorost/PROVENANCE.md)
    ccprep = ccprep_groups()
    pre = pre_groups()
    ccdvp = ccdvp_groups()
    evg = evg_groups()
    hamza = hamza_groups()
    hub = hub_groups()
    utguides = ut_guide_groups()
    elug = elu_guide_groups()
    def tag(groups, sec):
        for g in groups:
            g.setdefault("sec", sec)
        return groups

    # One row per upstream: nav header, breadcrumb, upstream link, path prefix, landing page, page groups.
    # A group carries the certification it belongs to ("sec"); the nav and each certification's index page
    # are both generated from this list, so nothing has to be wired by hand again.
    SOURCES = [
        {"key": "ray-beecham", "by": "Ray Beecham", "kind": "course", "nav": "Course \u00b7 Ray Beecham", "crumb": "Ray Beecham course",
         "gh": RAY_GITHUB, "prefix": "ray-beecham/", "landing": "/ray-beecham/docs/index.html",
         "groups": tag(ray, "associate-foundations")},
        {"key": "evg", "by": "evggzzz", "kind": "guides", "nav": "Study guide \u00b7 evggzzz", "crumb": "CCAO-F study guide \u00b7 evggzzz",
         "gh": EVG_GITHUB, "prefix": "evg/", "landing": "/evg/index.html",
         "groups": tag(evg, "associate-foundations")},
        {"key": "pre", "by": "preporato", "kind": "guides", "nav": "Exam guides \u00b7 preporato", "crumb": "Exam guides \u00b7 preporato",
         "gh": PRE_GITHUB, "prefix": "preporato/", "landing": "/preporato/ccao-f/index.html",
         "groups": pre},
        {"key": "ccprep", "by": "CorporateChittyChat", "kind": "guides", "nav": "Cert prep \u00b7 CorporateChittyChat", "crumb": "Cert prep \u00b7 CorporateChittyChat",
         "gh": CCPREP_GITHUB, "prefix": "certprep/", "landing": "/certprep/ccdv-f/index.html",
         "groups": ccprep},
        {"key": "vk", "by": "vkorost", "kind": "archived", "nav": "Practitioner guide \u00b7 vkorost (archived)", "crumb": "vkorost guide (archived)",
         "gh": VK_GITHUB, "prefix": "vkorost/", "landing": "/vkorost/00-preface.html",
         "groups": tag(vk, "developer-foundations")},
        {"key": "ccdvp", "by": "pjsofts", "kind": "guides", "nav": "Guide, domain notes & cheat sheet \u00b7 pjsofts",
         "crumb": "pjsofts CCDV-P guide", "gh": CCDVP_GITHUB, "prefix": "ccdvp/", "landing": "/ccdvp/index.html",
         "groups": tag(ccdvp, "developer-professional")},
        {"key": "pau", "by": "paullarionov", "kind": "guides", "nav": "Guide \u00b7 paullarionov", "crumb": "paullarionov architect guide",
         "gh": PAU_GITHUB, "prefix": "paullarionov/", "landing": "/paullarionov/index.html",
         "groups": tag(pau, "architect-foundations"),
         # upstream ships this one as a finished interactive HTML app; copied through, linked from the nav
         "extra": ([("paullarionov/practical_test_en.html", "Practical exam simulator")]
                   if os.path.exists(os.path.join(PAU, "practical_test_en.html")) else [])},
        {"key": "hub", "by": "Laverde97", "kind": "library", "nav": "Lesson library \u00b7 Laverde97 (attribution)", "crumb": "Laverde97 lesson library",
         "gh": HUB_GITHUB, "prefix": "hub/",
         "landing": "/hub/en/certifications/ccar-f/domains/01-agentic-architecture/index.html",
         "groups": tag(hub, "architect-foundations")},
        {"key": "hamza", "by": "hamzafarooq", "kind": "cheats", "nav": "Domain cheats \u00b7 hamzafarooq", "crumb": "hamzafarooq domain cheats",
         "gh": HAMZA_GITHUB, "prefix": "hamza/", "landing": "/hamza/domain1.html",
         "groups": tag(hamza, "architect-foundations")},
        {"key": "ut", "by": "utkarsh1agarwal", "kind": "guides", "nav": "Study guides \u00b7 utkarsh1agarwal", "crumb": "utkarsh1agarwal study guides",
         "gh": UT_GITHUB, "prefix": "utkarsh/", "landing": "/utkarsh/foundations/about-the-exam.html",
         "groups": utguides},
        {"key": "eluf", "by": "EnkrateiaLucca", "kind": "guides",
         "nav": "Course \u00b7 EnkrateiaLucca (Architect F)", "crumb": "EnkrateiaLucca CCAR-F course",
         "gh": ELUF_GITHUB, "prefix": "elu/foundations/", "landing": "/elu/foundations/00-exam-blueprint.html",
         "note": NOTE_ELU % ("claude-architect-foundations-cert", "Architect \u2013 Foundations"),
         "groups": [g for g in elug if g["sec"] == "architect-foundations"]},
        {"key": "elup", "by": "EnkrateiaLucca", "kind": "guides",
         "nav": "Course \u00b7 EnkrateiaLucca (Architect P)", "crumb": "EnkrateiaLucca CCAR-P course",
         "gh": ELUP_GITHUB, "prefix": "elu/professional/", "landing": "/elu/professional/00-exam-blueprint.html",
         "note": NOTE_ELU % ("claude-architect-pro-cert", "Architect \u2013 Professional"),
         "groups": [g for g in elug if g["sec"] == "architect-professional"]},
    ]
    src_specs = [(s["groups"], s["gh"], s["prefix"], s["crumb"], s["landing"], s["key"]) for s in SOURCES]
    for src in SOURCES:
        assert src.get("kind") in KINDS and src.get("by"), "source row without kind/by: %s" % src["key"]
        for g in src["groups"]:
            assert g.get("sec"), "source group without a certification: %s" % g["label"]
            assert g.get("kind", src["kind"]) in KINDS, "source group with an unknown kind: %s" % g["label"]
    prefix_of = {}
    NOTE_OF = {s["prefix"]: s.get("note") for s in SOURCES}
    for groups, gh, prefix, sect, sect_url, sec in src_specs:
        prefix_of[sec] = prefix
        for g in groups:
            for url, label, src in g["pages"]:
                pages.append((src, url, sect, sect_url, sec, g, gh))

    CERT_INDEX = {("%s/index.html" % sec): name for sec, name in EXAMS}

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    included = {p[1] for p in pages}

    built = []
    for src, outrel, sect, sect_url, sec, grp, gh in pages:
        title, html, toc = read_hub(src) if sec == "hub" else read_md(src)
        if outrel in CERT_INDEX:
            html += cert_material_html(outrel[:-len("/index.html")], CERT_INDEX[outrel], SOURCES)
        if sec == "vk":  # vendored archive: readers must know this is a frozen snapshot, not the live guide
            html = ('<div style="border-left:3px solid #f0a202;background:rgba(240,162,2,.09);'
                    'padding:10px 14px;margin:0 0 20px;border-radius:6px">Archived snapshot of the last '
                    'openly licensed version of this guide (CC BY-NC-SA 4.0, upstream commit <code>0ece959</code>). '
                    'The author has since withdrawn the licence, so these chapters are frozen and no longer updated.</div>' + html)
        if grp:
            html = externalize(html, outrel, included, gh, prefix_of[sec])
        note = NOTE_OF.get((grp or {}).get("prefix"))
        if note:
            html += note
        if outrel in CERT_INDEX:
            toc = list(toc) + [(2, "all-study-material", "All study material")]
        built.append((sect, sect_url, sec, title, html, toc, outrel))

    titles = [(b[3], b[6]) for b in built]
    for idx, (sect, sect_url, sec, title, html, toc, outrel) in enumerate(built):
        js = "".join('<script src="/javascripts/%s"></script>' % j for j in PAGE_JS.get(outrel, []))
        out = SHELL % dict(title=title,
                           nav=nav_html(sec, outrel, exam_pages, guide_order, SOURCES),
                           crumb=crumb(sect, sect_url, title),
                           body=html, toc=toc_html(toc), maincls="page-wrap",
                           prevnext=prevnext_html(idx, titles) + js)
        dest = os.path.join(OUT, outrel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(out)

    body = open(os.path.join(ROOT, "home_body.html"), encoding="utf-8").read()
    body = re.sub(r'src="https://lh3\.googleusercontent[^"]+"', 'src="/assets/roadmap.png"', body)
    body = fix_links(body)
    h2s = re.findall(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S)
    toc = [(2, i, re.sub(r"<[^>]+>", "", t).strip()) for i, t in h2s]
    out = SHELL % dict(title="Claude Certifications", nav=nav_html(None, "", exam_pages, guide_order, SOURCES), crumb="",
                       body=body, toc=toc_html(toc), maincls="home-wrap",
                       prevnext='<footer class="pn"><span></span><div class="pn-mid">Unofficial study hub \u00b7 content \u00a9 its authors (see Sources)</div><a class="pn-link pn-next" href="/guide/index.html">Program guide \u2192</a></footer><script src="/javascripts/home.js"></script>')
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(out)

    open(os.path.join(OUT, "practice.html"), "w", encoding="utf-8").write(
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        '<link rel="icon" type="image/svg+xml" href="/site-assets/favicon.svg">'
        '<meta http-equiv="refresh" content="0; url=/practice-engine.html">'
        '<script>location.replace("/practice-engine.html")</script></head>'
        '<body>Practice tests moved to the <a href="/practice-engine.html">practice engine</a>.</body></html>')

    eng_body = ('<div id="engine-intro" class="flex flex-col gap-2 mb-6">'
                '<div class="inline-flex items-center gap-2 px-2.5 py-0.5 rounded-full bg-surface-container font-label-sm text-label-sm text-text-secondary w-fit mb-1">'
                '<span class="w-1.5 h-1.5 rounded-full bg-tertiary"></span>EXAM SIMULATION WORKSPACE</div>'
                '<h1 class="font-headline-lg text-headline-lg text-text-primary tracking-tight">Practice Engine</h1>'
                '<p class="font-body-md text-body-md text-text-secondary max-w-2xl">The full community question bank '
                '(unique across sources, deduped at build, multi-select included) in a proctored-exam '
                'workspace: track pills, live timer, flag-for-review, question matrix navigator, and an explanation '
                'panel. Practice mode marks instantly; test mode reveals answers only on demand or at the end; the Exam Engine (beta) wraps every question in a roleplay scenario.</p></div>'
                '<div id="engine-app"><noscript>The practice engine needs JavaScript.</noscript></div>')
    out = SHELL % dict(title="Practice Engine",
                       nav=nav_html("engine", "", exam_pages, guide_order, SOURCES),
                       crumb=crumb("Resources", "/guide/index.html", "Practice Engine"),
                       body=eng_body, toc="", maincls="home-wrap",
                       prevnext='<footer class="pn"><a class="pn-link pn-prev" href="/guide/quiz.html">\u2190 Command-line practice engine</a>'
                                '<div class="pn-mid">Community question bank \u00a9 Amey Thakur, pjsofts, raybeecham, preporato, utkarsh1agarwal &amp; Breeganzo (MIT) \u00b7 CCDV-F set \u00a9 Matthew Purcell \u00b7 five-exam set \u00a9 paullarionov \u00b7 Architect courses \u00a9 EnkrateiaLucca \u00b7 all used with attribution, removed on request</div><span></span></footer>'
                                '<script src="/site-assets/practice_engine.js"></script>')
    open(os.path.join(OUT, "practice-engine.html"), "w", encoding="utf-8").write(out)

    for d in ("assets", "javascripts"):
        shutil.copytree(os.path.join(SRC, d), os.path.join(OUT, d))
    pdf = os.path.join(OUT, "assets", "claude-certifications-companion.pdf")
    if os.path.exists(pdf):
        os.remove(pdf)
    import json as _json
    bjp = os.path.join(OUT, "assets", "question-bank.json")
    rootjp = os.path.normpath(os.path.join(SRC, os.pardir, "question-bank.json"))
    if os.path.exists(rootjp):  # upstream keeps the site-src copy stale; root file is the source of truth
        _a = _json.load(open(rootjp, encoding="utf-8"))
        _s = _json.load(open(bjp, encoding="utf-8")) if os.path.exists(bjp) else None
        if _s is None or len(_a.get("questions", [])) > len(_s.get("questions", [])):
            open(bjp, "w", encoding="utf-8").write(_json.dumps(_a))
    if os.path.exists(bjp):  # upstream data bug: answer key A contradicts its own rationale; correct answer is B
        bank = _json.load(open(bjp, encoding="utf-8"))
        for q in bank["questions"]:
            if q.get("id") == "associate-foundations-practice-5" and q.get("answer") == "A":
                q["answer"] = "B"
                if "answers" in q:
                    q["answers"] = ["B"]
        open(bjp, "w", encoding="utf-8").write(_json.dumps(bank))
    seenq = set()
    if os.path.exists(bjp):
        seenq = {_normq(q["question"]) for q in _json.load(open(bjp, encoding="utf-8"))["questions"]}
    n_amey = len(seenq)
    conv0, ccdvp = 0, []
    qjp = os.path.join(CCDVP, "exam", "questions.json")
    if os.path.exists(qjp):
        qs = _json.load(open(qjp, encoding="utf-8"))
        conv0 = [{"exam": "developer-professional", "question": q["stem"], "options": q["options"],
                  "answer": q["answer"][0], "answers": q["answer"], "multi": len(q["answer"]) > 1,
                  "rationale": q.get("explanation", ""),
                  "domain": "Domain %s" % q["domain"]}
                 for q in qs if q.get("answer")]
        # multi items also carry single "answer" (first letter) - practice.js filters them out, engine uses "answers"
    ccdvp = dedup_list(conv0, seenq)
    extra0 = bank_extra()
    extra = dedup_list(extra0, seenq)
    print("question bank: %d unique (amey %d + ccdvp %d/%d + extra %d/%d; %d duplicate(s) dropped)"
          % (n_amey + len(ccdvp) + len(extra), n_amey, len(ccdvp), len(conv0), len(extra), len(extra0),
             len(conv0) + len(extra0) - len(ccdvp) - len(extra)))
    total_q = format(n_amey + len(ccdvp) + len(extra), ",")
    # one community source per upstream the build pulls, plus the vendored vkorost archive
    n_src = sum(1 for l in open(os.path.join(ROOT, "build.sh"), encoding="utf-8") if l.startswith("git clone")) + 1
    ip = os.path.join(OUT, "index.html")  # home page is written before the bank exists; fill {{QS}} now
    _home = open(ip, encoding="utf-8").read()
    open(ip, "w", encoding="utf-8").write(_home.replace("{{QS}}", total_q).replace("{{SRC}}", str(n_src)))
    hjs = os.path.join(OUT, "javascripts", "home.js")
    if os.path.exists(hjs):  # upstream widget: point its CTA at our engine, refresh stale count
        h = open(hjs, encoding="utf-8").read()
        h = h.replace('more.href = "guide/quiz.html"', 'more.href = "https://claude-cert-888.vercel.app/practice-engine.html"')
        h = re.sub(r"\d[\d,]* questions across the five certifications",
                   "{:,} questions across the five certifications".format(n_amey + len(ccdvp) + len(extra)), h)
        open(hjs, "w", encoding="utf-8").write(h)

    if ccdvp:
        bank = {"exams": {"developer-professional": {"title": "Claude Certified Developer \u2013 Professional",
                                                     "count": len(ccdvp)}},
                "questions": ccdvp}
        with open(os.path.join(OUT, "assets", "question-bank-ccdvp.json"), "w", encoding="utf-8") as f:
            _json.dump(bank, f, ensure_ascii=False)
    with open(os.path.join(OUT, "assets", "question-bank-extra.json"), "w", encoding="utf-8") as f:
        _json.dump({"exams": {}, "questions": extra}, f, ensure_ascii=False)
    os.makedirs(os.path.join(OUT, "stylesheets"), exist_ok=True)
    shutil.copy(os.path.join(SRC, "stylesheets", "extra.css"), os.path.join(OUT, "stylesheets", "extra.css"))
    os.makedirs(os.path.join(OUT, "site-assets"), exist_ok=True)
    for fn in ("site.css", "tw.js", "practice_engine.js", "favicon.svg"):
        shutil.copy(os.path.join(ROOT, fn), os.path.join(OUT, "site-assets", fn))
    for sec in [s for s, _ in EXAMS] + ["guide", "certificates"]:
        sdir, odir = os.path.join(SRC, sec), os.path.join(OUT, sec)
        if not os.path.isdir(sdir):
            continue
        for fn in os.listdir(sdir):
            src = os.path.join(sdir, fn)
            if os.path.isdir(src):
                shutil.copytree(src, os.path.join(odir, fn), dirs_exist_ok=True)
            elif not fn.endswith(".md"):
                shutil.copy(src, os.path.join(odir, fn))
    if os.path.isdir(RAY):  # non-md assets from the ray course tree
        for dp, _, fs in os.walk(RAY):
            if ".git" in dp:
                continue
            for fn in fs:
                if fn.endswith(".md"):
                    continue
                rel = os.path.relpath(os.path.join(dp, fn), RAY).replace(os.sep, "/")
                if not rel.startswith(("docs/", "modules/", "practice-exams/", "patterns/",
                                       "case-studies/", "ai-systems-engineering/")):
                    continue
                dst = os.path.join(OUT, "ray-beecham", *rel.split("/"))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy(os.path.join(dp, fn), dst)
    if os.path.isdir(PAU):
        for fn in os.listdir(PAU):
            fp = os.path.join(PAU, fn)
            if os.path.isfile(fp) and not fn.endswith('.md') and not fn.startswith('.'):
                if re.match(r"practical_test_(?!en\b)", fn):
                    continue  # we ship English content only, as for every other source
                shutil.copy(fp, os.path.join(OUT, 'paullarionov', fn))
    per_cert = collections.Counter(q["exam"] for q in
                                   _json.load(open(bjp, encoding="utf-8"))["questions"])
    for _p in (os.path.join(OUT, "assets", "question-bank-ccdvp.json"),
               os.path.join(OUT, "assets", "question-bank-extra.json")):
        if os.path.exists(_p):
            per_cert.update(q["exam"] for q in _json.load(open(_p, encoding="utf-8"))["questions"])
    counts = {("{{QSC:%s}}" % sec): format(per_cert.get(sec, 0), ",") for sec in dict(EXAMS)}
    for dp, _, fs in os.walk(OUT):  # sidebar count on every page, material index on the landing page
        for fn in fs:
            if not fn.endswith(".html"):
                continue
            fp = os.path.join(dp, fn)
            _t = open(fp, encoding="utf-8").read()
            if "{{QSC:" in _t:
                for tok, val in counts.items():
                    _t = _t.replace(tok, val)
                assert "{{QSC" not in _t, "unfilled question count in %s" % fp
                open(fp, "w", encoding="utf-8").write(_t)

    print("built %d pages -> %s (ray groups: %d)" % (len(built) + 1, OUT, len(ray)))

if __name__ == "__main__":
    main()
