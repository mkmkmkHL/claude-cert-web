/* Practice engine (Stitch workspace design): track pills, HUD, question matrix,
   answer mode = instant marking + explanation panel, exam mode = answers at the end.
   Mounts on #engine-app; bank = Amey + pjsofts merged. */
(function () {
  var mount = document.getElementById("engine-app");
  if (!mount) return;
  var BANK = null, state = null;
  var L = ["A", "B", "C", "D", "E", "F"];
  var CODE = { "associate-foundations": "CCAO-F", "developer-foundations": "CCDV-F",
               "developer-professional": "CCDV-P", "architect-foundations": "CCAR-F",
               "architect-professional": "CCAR-P" };
  var ORDER = ["associate-foundations", "developer-foundations", "developer-professional",
               "architect-foundations", "architect-professional"];

  var CASES = {
    "associate-foundations": [
      { when: /prompt|task execution/i, id: "maya", who: "You are Maya, an insurance claims processor who has just been given Claude to draft claim-status emails.", kit: "Your toolkit: Claude chat in the browser, your company email template library, and a manager who checks every word.", where: "Week one of the pilot. Your team lead asked you to make the claim-status emails faster without changing their legal wording." },
      { when: /prompt|task execution/i, id: "diego", who: "You are Diego, a high-school history teacher preparing weekly document-based questions.", kit: "Your toolkit: Claude, Google Docs, and a class roster you must never paste into any tool.", where: "The exam board flagged last week's materials for unclear sourcing. This week every generated item must be checkable." },
      { when: /output|valid|quality/i, id: "lena", who: "You are Lena, a paralegal reviewing contracts.", kit: "Your toolkit: Claude, a clause checklist spreadsheet, and a firm policy that AI drafts are never filed unreviewed.", where: "A partner asked for a first-pass summary of forty lease clauses by Friday. Speed is tempting; mistakes are not." },
      { when: /output|valid|quality/i, id: "omar", who: "You are Omar, a content QA reviewer for an online retailer.", kit: "Your toolkit: Claude, the product-catalog export, and a style guide with a strict claims policy.", where: "Claude rewrote two hundred product descriptions. Marketing wants them live tomorrow; QA signs off first." },
      { when: /product|model|capability|selection/i, id: "priya", who: "You are Priya, an IT coordinator choosing an AI setup for a 30-person accounting firm.", kit: "Your toolkit: laptops, a shared Excel workbook, and a security review that has veto power.", where: "The firm wants AI help with client summaries, but client ledgers never leave the tenant boundary." },
      { when: /product|model|capability|selection/i, id: "sam", who: "You are Sam, a freelance consultant helping a dental clinic go digital.", kit: "Your toolkit: your own Claude subscription, the clinic's aging Windows PCs, and a very small budget.", where: "The clinic asked whether \\u201cthe cheapest AI\\u201d can do everything the vendor demo showed. You have to answer honestly." },
      { when: /workflow|integration/i, id: "chen", who: "You are Chen, a customer-support team lead of eight agents.", kit: "Your toolkit: a ticketing system with CSV export, shared Claude access, and an SLA dashboard.", where: "Half your agents paste tickets into chat manually. You must design a repeatable workflow before volume doubles." },
      { when: /workflow|integration/i, id: "aisha", who: "You are Aisha, an operations analyst at a logistics company.", kit: "Your toolkit: spreadsheets, a shared drive of SOPs, and Claude for drafting the weekly exception report.", where: "The report exists in three people's heads. You are documenting the workflow so Claude can run it without them." },
            { id: "nadia", when: /governance|risk|responsible/i, who: "You are Nadia, an operations lead at a medical clinic whose privacy officer reads everything.", kit: "Your toolkit: Claude chat, redacted reports, and a written rule list about what may leave the building.", where: "The annual data-handling audit was announced this morning." },
      { id: "karim", when: /configuration|knowledge|troubleshooting|optimization/i, who: "You are Karim, knowledge-base keeper for a 40-person support team.", kit: "Your toolkit: a shared Project, the product handbook, and a Slack channel full of workarounds nobody wrote down.", where: "Answers started drifting after last week\u2019s document migration." },
{ id: "alex", who: "You are Alex, a project coordinator at a mid-size marketing agency, newly designated as your team's Claude champion.", kit: "Your toolkit: Claude chat, shared drives, and colleagues who ask you everything.", where: "Today is an audit of how you actually work with Claude across one of your recurring tasks." },
      { id: "fatima", who: "You are Fatima, an HR generalist who became the office\u2019s Claude point person by accident.", kit: "Your toolkit: Claude chat, a folder of templates, and a strict rule that no candidate data is ever pasted anywhere.", where: "Three hiring managers want job descriptions today, and IT is auditing tool usage next week." }
    ],
    "developer-foundations": [
      { who: "You are Jon, a backend developer adding Claude to an internal inventory service.", kit: "Your toolkit: Python, FastAPI, a Postgres DB, and a staging environment that breaks on Fridays.", where: "Your tech lead asked for a tool-using agent prototype behind an existing REST endpoint." },
      { who: "You are Tom, a help-desk developer automating ticket triage at a software company.", kit: "Your toolkit: JavaScript, an internal REST API, webhooks, and a Claude API key you are not supposed to hard-code.", where: "Your first automation goes to production on a Friday afternoon. Your manager is watching." },
      { who: "You are Mei, a mobile developer adding a chat assistant to a field-service app.", kit: "Your toolkit: Swift, a GraphQL backend, on-device caching, and technicians who work in dead zones.", where: "The assistant must still behave sensibly when the network drops mid-answer." }
    ],
    "developer-professional": [
      { who: "You are Rae, a senior platform engineer owning the Claude rollout for a fintech's internal tools.", kit: "Your toolkit: Kubernetes, feature flags, OpenTelemetry traces, and a compliance reviewer on every change.", where: "The agent fleet is live; this quarter's mandate is reliability, guardrails, and keeping the cost curve flat." },
      { who: "You are Ben, an SRE on call for a customer-facing RAG service.", kit: "Your toolkit: Prometheus dashboards, blue-green deploys, an on-call channel full of angry pings.", where: "Latency doubled after the last model swap and the incident channel will not stop." },
      { who: "You are Sara, an ML engineer evaluating a legal-tech product\u2019s model swaps.", kit: "Your toolkit: an eval harness, a golden dataset of 500 annotated answers, and a cost dashboard.", where: "The new model promises +5% accuracy. You have to prove it before anyone flips the switch." }
    ],
    "architect-foundations": [
      { who: "You are Dana, a solutions architect designing an agentic support assistant for an e-commerce client.", kit: "Your toolkit: Claude API, MCP servers for orders and refunds, Claude Code, and a client CTO who wants determinism.", where: "The design review is this afternoon. Every decision must trace to the client's requirements." },
      { who: "You are Ravi, a pre-sales engineer building a demo for a logistics customer.", kit: "Your toolkit: the Claude API, a toy order-management MCP server, and a slide deck due Thursday.", where: "The customer CIO said \u201cno smoke and mirrors\u201d \u2014 every demo claim must actually run." },
      { who: "You are Hana, a data architect designing a warehouse analytics assistant.", kit: "Your toolkit: the warehouse, a semantic layer, and Claude Code for drafting queries.", where: "Three departments define \u201cactive customer\u201d differently. The assistant must say when it does not know." }
    ],
    "architect-professional": [
      { who: "You are Ines, a principal architect accountable for a production multi-agent platform at a healthcare vendor.", kit: "Your toolkit: model gateways, eval harnesses, audit logs, and a regulator who reads your threat model.", where: "Q1 launch: scale the pilot to five hospitals without breaking governance or budgets." },
      { who: "You are Marco, an enterprise architect rolling Claude Code out to 400 bank developers.", kit: "Your toolkit: SSO policy, sandboxed runners, audit-retention rules, and a security board with veto power.", where: "Broad access is conditional on passing the security review you are writing this week." },
      { who: "You are Yuki, a principal architect running the post-mortem of a bad agent release.", kit: "Your toolkit: trace logs, an evaluation baseline, and a change-advisory board that meets at noon.", where: "The fleet is still live in production while you hunt the regression." }
    ]
  };
  function pickCase(slug, domain, avoid) {
    var pool = CASES[slug] || CASES["associate-foundations"];
    var m = pool.filter(function (c) { return c.when && domain && c.when.test(domain); });
    if (!m.length) m = pool.filter(function (c) { return !c.when; });
    if (!m.length) m = pool;
    var c = m[Math.floor(Math.random() * m.length)];
    if (m.length > 1 && c === avoid) c = m[(m.indexOf(c) + 1) % m.length];
    return c;
  }

  var VARIANTS = {
    "associate-foundations-practice-1": {
      lena: "Claude summarizes a lease clause in the Halston property contract for you and states that the termination clause requires 60 days\\u2019 notice, citing section 14.2. The partner wants the clause summary by noon. What should you do first?",
      omar: "You are Omar. Claude summarizes a supplier warranty for a product page and states that claims require 60 days\\u2019 written notice, citing section 14.2. You are about to send the summary to marketing for publication. What should you do first?"
    },
    "associate-foundations-practice-2": {
      sam: "You are Sam. For a dental-clinic pitch, Claude drafts a one-page competitive analysis presenting market share figures for three competing products, with no sources. The figures look plausible. What is the appropriate handling?",
      omar: "You are Omar. Claude drafts category claims for a product comparison page and presents market share figures for three competitors without sources. The figures look plausible. What is the appropriate handling?"
    },
    "associate-foundations-practice-3": {
      maya: "Your manager asks you (Maya) for a quarterly claims report built from meeting notes, a spreadsheet summary, and last quarter\\u2019s report. Claude\\u2019s first attempt misses the required structure and tone. What is the most effective next step?",
      diego: "You are Diego, chair of your department. You need Claude to produce a quarterly department report from meeting notes, a spreadsheet summary, and last quarter\\u2019s report. The first attempt misses the required structure and tone. What is the most effective next step?"
    },
    "associate-foundations-practice-4": {
      chen: "You are Chen. A teammate on your support floor prompts Claude to \\u201canalyze our customer feedback and fix the problems.\\u201d The output is generic. Which revision best applies task decomposition?",
      aisha: "You are Aisha. A colleague\\u2019s prompt asks Claude to \\u201canalyze our customer feedback and fix the problems.\\u201d The output is generic. Which revision best applies task decomposition?"
    },
    "associate-foundations-practice-5": {
      priya: "You are Priya. The accounting firm drafts hundreds of short, routine client replies daily, and cost and speed matter more than nuance; occasionally a complex escalation needs careful reasoning. What is the sound model strategy?",
      sam: "You are Sam, advising small clinics. Your service drafts hundreds of short, routine appointment replies daily, and cost and speed matter more than nuance; occasionally a complex escalation needs careful reasoning. What is the sound model strategy?"
    },
    "associate-foundations-practice-6": {
      priya: "You are Priya. The firm\\u2019s monthly close involves collecting figures, drafting a variance commentary, and formatting a partner pack. You want Claude to help durably, not just once. What is the strongest approach?",
      sam: "You are Sam. A client clinic\\u2019s monthly close involves collecting figures, drafting a variance commentary, and formatting a board pack. You want Claude to help durably, not just once. What is the strongest approach?"
    },
    "associate-foundations-practice-7": {
      chen: "A department head asks you (Chen) whether Claude could \\u201chandle our customer onboarding.\\u201d What is the right first move?",
      priya: "The managing partner asks you (Priya) whether Claude could \\u201chandle our client onboarding.\\u201d What is the right first move?"
    },
    "associate-foundations-practice-8": {
      karim: "You are Karim. Your team\\u2019s Project answers policy questions from an uploaded handbook. HR publishes a new handbook version. What must happen for the Project to stay trustworthy?",
      aisha: "You are Aisha. Your operations team\\u2019s Project answers procedure questions from an uploaded handbook. HR publishes a new handbook version. What must happen for the Project to stay trustworthy?"
    },
    "associate-foundations-practice-9": {
      nadia: "You are Nadia. The clinic wants Claude to analyze churn patterns in an export that includes customer names, emails, and account numbers. Company policy forbids sharing personal data with external tools. What is the correct action?",
      lena: "You are Lena. Your firm wants Claude to analyze churn patterns in an export that includes customer names, emails, and account numbers. The engagement letter forbids sharing personal data with external tools. What is the correct action?"
    },
    "associate-foundations-practice-10": {
      karim: "You are Karim. A prompt that worked well for weeks now produces off-target answers after your team added many new documents to the Project. What is the best first diagnostic?",
      chen: "You are Chen. A support prompt that worked well for weeks now produces off-target answers after your team added many new documents to the Project. What is the best first diagnostic?"
    },
    "associate-foundations-practice-11": {
      omar: "You are Omar. Claude produces a supplier comparison table where one row is marked \\u201cdata unavailable\\u201d and the rest are filled in. A colleague asks you to delete the empty row so the table looks complete. What is the right response?",
      lena: "You are Lena. Claude produces a clause comparison table across leases where one row is marked \\u201cdata unavailable\\u201d and the rest are filled in. A colleague asks you to delete the empty row so the table looks complete. What is the right response?"
    },
    "associate-foundations-practice-12": {
      maya: "You are Maya. Two runs of the same prompt give different figures for the same metric in your claims report. Which conclusion is supported?",
      omar: "You are Omar. Two runs of the same prompt give different figures for the same quality metric. Which conclusion is supported?"
    },
    "associate-foundations-practice-16": {
      chen: "You are Chen. Your team wants Claude to draft weekly customer health summaries from support tickets, CRM notes, and usage data. Which design detail matters most for the output to stay useful over months?",
      aisha: "You are Aisha. Operations wants Claude to draft weekly customer health summaries from support tickets, CRM notes, and usage data. Which design detail matters most for the output to stay useful over months?"
    },
    "associate-foundations-practice-17": {
      priya: "You are Priya, running the firm\\u2019s monthly reporting. Which task in the process is the weakest candidate for delegation to Claude?",
      nadia: "You are Nadia, running the clinic\\u2019s monthly reporting. Which task in the process is the weakest candidate for delegation to Claude?"
    },
    "associate-foundations-practice-20": {
      nadia: "You are Nadia. A colleague proposes pasting a customer list into a prompt to draft personalised outreach. What is the correct handling?",
      chen: "You are Chen. A colleague proposes pasting a customer list into a prompt to draft personalised outreach. What is the correct handling?"
    }
  };

  function h(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function icon(name, size) {
    var s = h("span", "material-symbols-outlined text-[" + (size || 16) + "px]", name);
    return s;
  }
  function btn(cls, label, fn, ic) {
    var b = h("button", cls);
    b.type = "button";
    if (ic) b.appendChild(icon(ic));
    b.appendChild(document.createTextNode(label));
    b.addEventListener("click", fn);
    return b;
  }
  function shuffle(a) {
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }
  function key(a) { return a ? a.slice().sort().join(",") : ""; }
  function isRight(it) { return it.given !== null && key(it.given) === key(it.answer); }
  function fmt(s) {
    var m = Math.floor(s / 60), ss = s % 60;
    return (m < 10 ? "0" : "") + m + ":" + (ss < 10 ? "0" : "") + ss;
  }
  function counts(slug) {
    return slug === "all" ? BANK.questions.length
      : BANK.questions.filter(function (q) { return q.exam === slug; }).length;
  }

  function start(slug, count, mode, scen) {
    var pool = slug === "all" ? BANK.questions.slice()
      : BANK.questions.filter(function (q) { return q.exam === slug; });
    var picked = shuffle(pool).slice(0, Math.min(count, pool.length));
    state = { slug: slug, mode: mode, scen: !!scen, started: Date.now(), index: 0,
              flags: {}, done: {},
              questions: picked.map(function (q) {
                var ans = q.answers || [q.answer];
                var pairs = shuffle(Object.keys(q.options).sort().map(function (k) {
                  return { text: q.options[k], correct: ans.indexOf(k) >= 0 };
                }));
                var correct = [];
                pairs.forEach(function (p, i) { if (p.correct) correct.push(i); });
                return { q: q, pairs: pairs, answer: correct, multi: correct.length > 1, given: null, sel: [], cs: null };
              }) };
    var prev = null;
    state.questions.forEach(function (it) {
      if (scen) { it.cs = pickCase(slug, it.q.domain, prev); prev = it.cs; }
    });
    render();
  }

  function pill(label, badge, active, fn) {
    var p = btn(active ? "px-3.5 py-1.5 rounded font-label-md text-label-md bg-primary-container text-on-primary-container shadow-sm flex items-center gap-2"
                       : "px-3.5 py-1.5 rounded font-label-md text-label-md bg-surface-container text-text-secondary hover:text-on-surface hover:bg-surface-interactive transition-all",
                "", fn);
    p.appendChild(h("span", "", label));
    p.appendChild(h("span", "font-label-sm text-label-sm px-1.5 py-0.5 rounded " +
                    (active ? "bg-black/10 text-on-primary-container font-semibold" : "bg-surface-container-high text-text-secondary"), badge));
    return p;
  }

  function renderStart() {
    intro(true);
    mount.innerHTML = "";
    var pills = h("div", "flex flex-col sm:flex-row sm:flex-wrap items-stretch sm:items-center gap-2");
    pills.appendChild(pill("All Tracks", BANK.questions.length + " Qs", state === null && selSlug === "all", function () { selSlug = "all"; renderStart(); }));
    ORDER.forEach(function (slug) {
      if (!BANK.exams[slug]) return;
      pills.appendChild(pill(BANK.exams[slug].title.replace("Claude Certified ", ""), CODE[slug], selSlug === slug, function () { selSlug = slug; renderStart(); }));
    });
    var scroller = h("div", "rounded-xl bg-surface-elevated p-4 shadow-md space-y-4");
    scroller.appendChild(pills);

    var row = h("div", "flex flex-wrap items-end gap-6");
    var cnt = h("div", "space-y-1");
    cnt.appendChild(h("div", "font-label-sm text-label-sm uppercase text-text-secondary", "Questions"));
    var count = document.createElement("select");
    count.className = "bg-surface-interactive text-text-primary font-label-md text-label-md rounded px-3 py-2 border border-border-warm";
    [10, 15, 25, 50, 80].forEach(function (n) {
      var o = h("option", null, String(n)); o.value = n; if (n === 15) o.selected = true; count.appendChild(o);
    });
    cnt.appendChild(count);
    var modeBox = h("div", "space-y-1");
    modeBox.appendChild(h("div", "font-label-sm text-label-sm uppercase text-text-secondary", "Mode"));
    [["answer", "Answer mode \u2014 instant marking + explanation"],
     
      ["exam", "Exam mode \u2014 scored at the end"],
      ["engine", "Engine mode (beta) \u2014 same bank, each question wrapped in a roleplay scenario"]].forEach(function (m, i) {
      var l = h("label", "flex items-center gap-2 font-body-sm text-body-sm text-on-surface cursor-pointer block");
      var r = document.createElement("input");
      r.type = "radio"; r.name = "engine-mode"; r.value = m[0]; r.className = "accent-primary-container";
      if (i === 0) r.checked = true;
      l.appendChild(r); l.appendChild(document.createTextNode(m[1]));
      modeBox.appendChild(l);
    });
    row.appendChild(cnt); row.appendChild(modeBox);
    row.appendChild(btn("px-5 py-2.5 rounded bg-primary-container text-on-primary-container font-semibold hover:opacity-95 transition-opacity flex items-center gap-2",
      "Start session", function () {
        var mv = modeBox.querySelector("input:checked").value; start(selSlug, parseInt(count.value, 10), mv === "engine" ? "exam" : mv, mv === "engine");
      }, "play_arrow"));
    scroller.appendChild(row);
    scroller.appendChild(h("p", "font-body-sm text-body-sm text-text-secondary",
      "Shuffled questions and options \u00b7 original community items (Amey Thakur, pjsofts, raybeecham, preporato, utkarsh1agarwal; CCDV-F set by Matthew Purcell), not live exam content \u00b7 passing standard 80%."));
    mount.appendChild(scroller);
  }
  var selSlug = "developer-foundations";

  function intro(show) {
    var n = document.getElementById("engine-intro");
    if (n) n.style.display = show ? "" : "none";
  }

  function renderResults() {
    intro(false);
    if (state.tick) clearInterval(state.tick);
    state.finished = true;
    state.secs = Math.floor((Date.now() - state.started) / 1000);
    var right = 0, byD = {};
    state.questions.forEach(function (it) {
      var ok = isRight(it);
      if (ok) right++;
      var key = (CODE[it.q.exam] || "") + " \u00b7 " + it.q.domain;
      var d = byD[key] || (byD[key] = { got: 0, asked: 0 });
      d.asked++; if (ok) d.got++;
    });
    var total = state.questions.length, pct = Math.round(100 * right / total);
    var secs = Math.floor((Date.now() - state.started) / 1000);

    mount.innerHTML = "";
    var wrap = h("div", "grid grid-cols-1 lg:grid-cols-12 gap-6 items-start");
    var left = h("div", "lg:col-span-8 space-y-6");
    var card = h("div", "rounded-xl bg-surface-elevated p-6 shadow-md space-y-5");
    card.appendChild(h("h2", "font-headline-md text-headline-md text-text-primary",
      right + " of " + total + " correct \u2014 " + pct + "%"));
    card.appendChild(h("p", "font-body-sm text-body-sm text-text-secondary",
      "Time " + fmt(secs) + " \u00b7 " + (pct >= 80
        ? "Above the 80% passing standard \u2014 exam-ready for this mix."
        : "Below the 80% passing standard \u2014 work the weakest domains below.")));
    var table = h("table", "w-full text-left font-body-sm text-body-sm");
    var head = h("tr", "text-text-secondary font-label-sm text-label-sm uppercase");
    head.appendChild(h("th", "py-2 pr-4", "Domain"));
    head.appendChild(h("th", "py-2", "Score"));
    table.appendChild(head);
    Object.keys(byD).sort(function (a, b) { return byD[a].got / byD[a].asked - byD[b].got / byD[b].asked; })
      .forEach(function (d) {
        var tr = h("tr", "border-t border-border-warm");
        tr.appendChild(h("td", "py-2 pr-4 text-on-surface", d));
        tr.appendChild(h("td", "py-2 text-text-primary font-semibold", byD[d].got + "/" + byD[d].asked));
        table.appendChild(tr);
      });
    card.appendChild(table);
    card.appendChild(h("p", "font-label-sm text-label-sm text-text-secondary",
      "Click any question in the matrix to review it with the answer and explanation."));
    left.appendChild(card);
    var controls = h("div", "flex gap-3");
    controls.appendChild(btn("px-4 py-2 rounded bg-primary-container text-on-primary-container font-semibold hover:opacity-95 flex items-center gap-1.5",
      "New session", function () { state = null; renderStart(); }, "restart_alt"));
    var wrongN = state.questions.filter(function (it) { return !isRight(it); }).length;
    if (wrongN) controls.appendChild(btn("px-4 py-2 rounded bg-surface-interactive hover:bg-surface-bright text-text-primary flex items-center gap-1.5",
      "Review mistakes (" + wrongN + ")", function () {
        state.review = true;
        state.index = state.questions.findIndex(function (it) { return !isRight(it); });
        render();
      }, "rule"));
    left.appendChild(controls);
    wrap.appendChild(left);
    wrap.appendChild(matrix());
    mount.appendChild(wrap);
  }

  function matrix() {
    var box = h("div", "lg:col-span-4 space-y-3 rounded-xl bg-surface-elevated p-3 shadow-md");
    var headRow = h("div", "flex items-center justify-between pb-1.5 border-b border-border-warm");
    var t = h("div", "");
    t.appendChild(h("h2", "font-label-lg text-label-lg text-text-primary font-semibold", "Question Matrix"));
    t.appendChild(h("p", "font-label-sm text-label-sm text-text-secondary", state.questions.length + " items"));
    headRow.appendChild(t);
    box.appendChild(headRow);
    var legend = h("div", "flex items-center gap-3 text-text-secondary text-[10px] font-label-sm");
    var graded = state.mode === "answer" || state.finished;
    [["bg-tertiary", "Correct"], ["bg-error", "Wrong"]].concat(state.finished ? [["bg-error/40", "Skipped"]] : [])
      .concat([["bg-primary-container", "Flagged"], ["bg-surface-container-high", "Pending"]])
      .slice(graded ? 0 : 2).forEach(function (e) {
      var k = h("span", "flex items-center gap-1");
      k.appendChild(h("span", "w-2 h-2 rounded " + e[0]));
      k.appendChild(h("span", "", e[1]));
      legend.appendChild(k);
    });
    box.appendChild(legend);
    var grid = h("div", "grid grid-cols-12 gap-1 pt-0.5 max-h-56 overflow-y-auto");
    state.questions.forEach(function (it, i) {
      var answered = it.given !== null;
      var correct = answered && isRight(it);
      var cls = "h-7 rounded text-[10px] leading-none font-semibold transition-colors relative";
      if (i === state.index) cls += " bg-primary-container text-on-primary-container ring-2 ring-primary";
      else if (graded && answered) cls += correct ? " bg-tertiary-container/30 text-tertiary hover:bg-tertiary-container/50"
                                                  : " bg-error/30 text-[#FFB4AB] hover:bg-error/50";
      else if (state.finished) cls += " bg-error/15 text-[#FFB4AB]/80 hover:bg-error/30";
      else if (answered) cls += " bg-tertiary-container/30 text-tertiary hover:bg-tertiary-container/50";
      else cls += " bg-surface-container text-text-secondary hover:bg-surface-interactive";
      if (state.flags[i] && i !== state.index) cls += " bg-primary-container/30 text-primary";
      var b = btn(cls, ("0" + (i + 1)).slice(-2), function () { state.index = i; render(); });
      if (state.flags[i]) {
        var dot = h("span", "absolute top-0.5 right-0.5 w-1.5 h-1.5 rounded-full bg-primary-container");
        b.appendChild(dot);
      }
      grid.appendChild(b);
    });
    box.appendChild(grid);
    return box;
  }

  function domainCard() {
    var box = h("div", "rounded-xl bg-surface-elevated p-4 shadow-md space-y-3");
    var head = h("div", "flex items-center justify-between");
    head.appendChild(h("span", "font-headline-sm text-body-md text-text-primary", "Domain Readiness"));
    var doms = {}, rightAll = 0, answeredAll = 0;
    state.questions.forEach(function (it) {
      var d = doms[it.q.domain] || (doms[it.q.domain] = { total: 0, right: 0, answered: 0 });
      d.total++;
      if (it.given !== null) { d.answered++; answeredAll++; if (isRight(it)) { d.right++; rightAll++; } }
    });
    var est = answeredAll ? Math.round(100 * rightAll / answeredAll) : null;
    head.appendChild(h("span", "font-label-sm text-label-sm " + (est === null ? "text-text-secondary" : "text-tertiary"),
      state.mode === "exam" ? (answeredAll ? "answered only" : "unanswered") :
      (est === null ? "answer to estimate" : "Session est. " + est + "%")));
    box.appendChild(head);
    var cur = state.questions[state.index].q.domain;
    var list = h("div", "space-y-2.5 font-label-sm text-label-sm");
    Object.keys(doms).forEach(function (name) {
      var d = doms[name];
      var isCur = name === cur;
      var pct = d.answered ? Math.round(100 * d.right / d.answered) : null;
      var row = h("div", "");
      var lab = h("div", "flex justify-between text-text-secondary mb-1");
      lab.appendChild(h("span", "", name));
      var right = state.mode === "answer"
        ? (d.answered ? (isCur ? "Current (" + pct + "%)" : pct + "%") : (isCur ? "Current" : "Pending"))
        : (isCur ? "Current \u00b7 " + d.answered + "/" + d.total : d.answered + "/" + d.total);
      lab.appendChild(h("span", (isCur ? "text-primary-container font-semibold" : "text-text-primary"), right));
      row.appendChild(lab);
      var track = h("div", "w-full h-1 bg-surface-container rounded-full overflow-hidden");
      var w = state.mode === "answer" ? (pct || 0) : Math.round(100 * d.answered / d.total);
      if (w > 0) {
        var fill = h("div", "h-full rounded-full " + (isCur ? "bg-primary-container" : "bg-tertiary"));
        fill.style.width = w + "%";
        track.appendChild(fill);
      }
      row.appendChild(track);
      list.appendChild(row);
    });
    box.appendChild(list);
    return box;
  }

  function render() {
    intro(false);
    if (state.review === undefined) state.review = false;
    var item = state.questions[state.index];
    var done = !!state.finished;
    if (done) state.review = true;
    var shownAnswer = state.mode === "answer" || state.review || done;
    var secs = state.secs !== undefined ? state.secs : Math.floor((Date.now() - state.started) / 1000);
    var answeredN = state.questions.filter(function (q) { return q.given !== null; }).length;
    var flaggedN = Object.keys(state.flags).length;
    var isLast = state.index === state.questions.length - 1;

    mount.innerHTML = "";
    var wrap = h("div", "grid grid-cols-1 lg:grid-cols-12 gap-6 items-start");
    var left = h("div", "lg:col-span-8 space-y-4");

    // HUD
    // one-line HUD: keeps question + options + buttons in view without scrolling
    var hud = h("div", "rounded-xl bg-surface-container-low px-4 py-2.5 flex flex-wrap items-center justify-between gap-3 shadow-sm");
    var idblock = h("div", "flex items-center gap-2.5");
    idblock.appendChild(h("div", "w-8 h-8 rounded bg-surface-container flex items-center justify-center text-primary font-label-md text-label-md font-bold", String(state.index + 1)));
    var line1 = h("div", "flex items-center gap-2");
    line1.appendChild(h("span", "font-headline-sm text-headline-sm text-text-primary",
      "Question " + (state.index + 1) + " / " + state.questions.length));
    line1.appendChild(h("span", "px-2 py-0.5 rounded font-label-sm text-label-sm " +
      (done ? "bg-primary-container/15 text-primary" : "bg-surface-container text-text-secondary"),
      done ? "Review mode" : state.scen ? "Engine mode" : state.mode === "answer" ? "Answer mode" : "Exam mode"));
    var pbar = h("div", "hidden md:flex items-center gap-2 w-44");
    var bar = h("div", "flex-1 h-1 rounded-full bg-surface-container-high overflow-hidden");
    var fill = h("div", "h-full bg-primary-container rounded-full transition-all duration-300");
    fill.style.width = Math.round(100 * answeredN / state.questions.length) + "%";
    bar.appendChild(fill);
    pbar.appendChild(bar);
    pbar.appendChild(h("span", "font-label-sm text-label-sm text-text-secondary", answeredN + "/" + state.questions.length));
    line1.appendChild(pbar);
    idblock.appendChild(line1);
    hud.appendChild(idblock);
    var hudRight = h("div", "flex items-center gap-2");
    hudRight.appendChild(h("span", "flex items-center gap-2 px-3 py-1.5 rounded bg-surface-container text-primary font-label-md text-label-md", ""));
    hudRight.lastChild.appendChild(icon("flag"));
    hudRight.lastChild.appendChild(h("span", "", flaggedN + " flagged"));
    var timer = h("span", "flex items-center gap-2 px-3.5 py-1.5 rounded bg-surface-interactive text-text-primary font-label-lg text-label-lg", "");
    timer.appendChild(icon("timer"));
    var tspan = h("span", "font-semibold tracking-wider", fmt(secs));
    timer.appendChild(tspan);
    hudRight.appendChild(timer);
    hud.appendChild(hudRight);
    left.appendChild(hud);

    // question card
    var card = h("div", "rounded-xl bg-surface-elevated p-5 shadow-md flex flex-col gap-4 relative overflow-hidden");
    card.appendChild(h("div", "absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-primary-container via-tertiary to-transparent opacity-40"));
    var tagRow = h("div", "flex items-center justify-between gap-3 flex-wrap");
    tagRow.appendChild(h("span", "font-label-sm text-label-sm px-2.5 py-1 rounded bg-surface-interactive text-text-secondary tracking-wider uppercase",
      item.q.domain));
    var stem = (item.cs && VARIANTS[item.q.id] && VARIANTS[item.q.id][item.cs.id]) || null;
    if (item.multi) tagRow.insertBefore(h("span", "font-label-sm text-label-sm px-2.5 py-1 rounded bg-primary-container/15 text-primary tracking-wider uppercase",
      "Multi-select \u00b7 all that apply"), tagRow.lastChild);
    if (stem) tagRow.insertBefore(h("span", "font-label-sm text-label-sm px-2.5 py-1 rounded bg-tertiary/15 text-tertiary tracking-wider uppercase",
      "Scenario variant"), tagRow.lastChild);

    tagRow.appendChild(btn("p-1.5 rounded hover:bg-surface-container flex items-center gap-1 font-label-sm text-label-sm " +
      (state.flags[state.index] ? "text-primary" : "text-text-secondary"),
      state.flags[state.index] ? "Flagged" : "Flag", function () {
        if (state.flags[state.index]) delete state.flags[state.index]; else state.flags[state.index] = true;
        render();
      }, "flag"));
    card.appendChild(tagRow);
    if (item.cs) {
      var c = item.cs;
      var cp = h("div", "mb-4 rounded-lg border border-primary/30 bg-primary-container/10 p-4");
      cp.appendChild(h("div", "font-label-sm text-label-sm uppercase text-primary mb-1", "Scenario " + String.fromCharCode(8212) + " " + c.who.split(",")[0].replace("You are ", "")));
      cp.appendChild(h("div", "font-body-sm text-body-sm text-text-primary", c.who));
      cp.appendChild(h("div", "font-body-sm text-body-sm text-text-secondary mt-1", c.kit));
      cp.appendChild(h("div", "font-body-sm text-body-sm text-text-secondary mt-1", c.where));
      card.appendChild(cp);
    }
    card.appendChild(h("p", "font-headline-sm text-headline-sm text-text-primary leading-snug", stem || item.q.question));

    var opts = h("div", "space-y-2.5");
    item.pairs.forEach(function (pair, i) {
      var isAns = item.answer.indexOf(i) >= 0;
      var isPicked = item.given ? item.given.indexOf(i) >= 0 : item.sel.indexOf(i) >= 0;
      var cls = "group relative w-full text-left flex items-start gap-4 p-3.5 rounded-lg transition-all cursor-pointer ";
      if (shownAnswer && item.given !== null) {
        if (isAns) cls += "bg-tertiary-container/15 ring-2 ring-tertiary";
        else if (isPicked) cls += "bg-error/10 ring-2 ring-error";
        else cls += "bg-surface-interactive opacity-70";
      } else if (isPicked) cls += "bg-surface-container-high ring-2 ring-primary-container";
      else cls += "bg-surface-interactive hover:bg-surface-bright";
      var b = h("button", cls);
      b.type = "button";
      var badge = h("span", "font-label-sm text-label-sm px-1.5 py-0.5 rounded shrink-0 " +
        (isPicked ? "bg-primary-container/20 text-primary font-semibold" : "bg-surface-container text-text-secondary"), "Choice " + L[i]);
      var body = h("div", "flex-1 min-w-0 space-y-1");
      var head = h("div", "flex items-center justify-between gap-2");
      head.appendChild(badge);
      if (shownAnswer && item.given !== null && isAns) {
        head.appendChild(icon("check_circle", 18));
        head.lastChild.classList.add("text-tertiary");
      } else if (shownAnswer && item.given !== null && isPicked) {
        head.appendChild(icon("cancel", 18));
        head.lastChild.classList.add("text-error");
      } else if (isPicked) {
        head.appendChild(h("span", "font-label-sm text-label-sm text-primary font-medium", item.multi ? "Selected " + item.sel.length : "Selected"));
      }
      body.appendChild(head);
      body.appendChild(h("p", "font-body-md text-body-md text-on-surface", pair.text));
      b.appendChild(body);
      b.addEventListener("click", function () {
        if (state.review || state.finished) return;  // finished: session scored (done: {} is a legacy field)
        if (item.multi) {
          if (state.mode === "answer" && item.given !== null) return;
          var k = item.sel.indexOf(i);
          if (k >= 0) item.sel.splice(k, 1); else item.sel.push(i);
          if (state.mode === "exam") item.given = item.sel.slice();
        } else {
          if (state.mode === "answer" && item.given !== null) return;
          item.given = [i];
        }
        render();
      });
      opts.appendChild(b);
    });
    card.appendChild(opts);

    var foot = h("div", "flex flex-col sm:flex-row items-center justify-between gap-3 pt-4 border-t border-border-warm");
    var leftB = h("div", "flex items-center gap-2");
    if (state.index > 0) leftB.appendChild(btn("px-4 py-2 rounded bg-surface-interactive hover:bg-surface-bright text-text-primary font-body-sm text-body-sm flex items-center gap-1.5", "Previous", function () { state.index--; render(); }, "arrow_back"));
    foot.appendChild(leftB);
    var rightB = h("div", "flex items-center gap-2");
    if (done) {
      rightB.appendChild(btn("px-4 py-2 rounded bg-surface-interactive hover:bg-surface-bright text-text-primary font-body-sm text-body-sm flex items-center gap-1.5",
        "Next wrong", function () {
          var w = [], n = state.questions.length;
          for (var k = 1; k <= n; k++) { var j = (state.index + k) % n; if (!isRight(state.questions[j])) { w.push(j); break; } }
          if (w.length) state.index = w[0]; else renderResults();
          render();
        }, "arrow_forward"));
      rightB.appendChild(btn("px-5 py-2 rounded bg-primary-container text-on-primary-container font-semibold hover:opacity-95 flex items-center gap-1.5 font-body-sm text-body-sm",
        "Back to results", function () { renderResults(); }, "analytics"));
    } else {
    if (state.mode === "exam") {
      rightB.appendChild(btn("px-4 py-2 rounded bg-surface-container hover:bg-surface-interactive text-text-primary font-body-sm text-body-sm flex items-center gap-1.5",
        state.review ? "Hide answer" : "Reveal answer", function () { state.review = !state.review; render(); }, "visibility"));
    }
    if (item.multi && state.mode === "answer" && item.given === null) {
      rightB.appendChild(btn("px-4 py-2 rounded bg-surface-container hover:bg-surface-interactive text-text-primary font-body-sm text-body-sm flex items-center gap-1.5",
        "Check answer" + (item.sel.length ? " (" + item.sel.length + ")" : ""), function () {
          if (item.sel.length) { item.given = item.sel.slice(); render(); }
        }, "done"));
    }
    var nextLabel = isLast ? "Finish session" : "Next question";
    rightB.appendChild(btn("px-5 py-2 rounded bg-primary-container text-on-primary-container font-semibold hover:opacity-95 flex items-center gap-1.5",
      nextLabel, function () {
        if (isLast) renderResults(); else { state.review = false; state.index++; render(); }
      }, isLast ? "done_all" : "arrow_forward"));
    }
    foot.appendChild(rightB);
    card.appendChild(foot);
    left.appendChild(card);

    // explanation: fades into the right rail (same footprint as Domain Readiness)
    wrap.appendChild(left);
    var aside = h("div", "lg:col-span-4 space-y-4");
    aside.appendChild(matrix());
    if (shownAnswer && (item.given !== null || state.review)) {
      var ok = isRight(item);
      var letters = function (a) { return a.map(function (i2) { return L[i2]; }).join(" + "); };
      var panel = h("div", "rounded-xl bg-surface-elevated p-4 shadow-md space-y-3 pe-reveal");
      var chipCls = ok ? "bg-tertiary-container/20 text-tertiary" : (item.given === null ? "bg-surface-container text-text-secondary" : "bg-error/15 text-error");
      var chip = h("span", "px-3 py-1 rounded font-label-md text-label-md font-semibold inline-flex items-center gap-1.5 " + chipCls, "");
      chip.appendChild(icon(ok ? "check_circle" : item.given === null ? "help" : "cancel"));
      chip.appendChild(h("span", "", (item.given === null ? "Correct: " + letters(item.answer)
        : (ok ? "Correct \u2014 you picked " : "You picked ") + letters(item.given))));
      panel.appendChild(chip);
      panel.appendChild(h("p", "font-body-sm text-body-sm text-on-surface leading-relaxed", item.q.rationale || "No rationale in the bank for this item."));
      aside.appendChild(panel);
    }
    aside.appendChild(domainCard());
    wrap.appendChild(aside);
    mount.appendChild(wrap);

    if (state.tick) clearInterval(state.tick);
    if (!done) state.tick = setInterval(function () {
      var s = Math.floor((Date.now() - state.started) / 1000);
      tspan.textContent = fmt(s);
    }, 1000);
  }

  Promise.all([
    fetch("/assets/question-bank.json").then(function (r) { return r.json(); }),
    fetch("/assets/question-bank-ccdvp.json").then(function (r) { return r.json(); }).catch(function () { return null; }),
    fetch("/assets/question-bank-extra.json").then(function (r) { return r.json(); }).catch(function () { return null; })
  ]).then(function (both) {
    var bank = both[0];
    [both[1], both[2]].forEach(function (x) { if (x) { Object.assign(bank.exams, x.exams); bank.questions = bank.questions.concat(x.questions); } });
    BANK = bank;
    renderStart();
  }).catch(function () {
    mount.appendChild(h("p", "", "The question bank could not be loaded."));
  });
})();
