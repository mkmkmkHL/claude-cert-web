/* Practice tests: exam picker + two modes.
   answer mode = instant right/wrong highlight + rationale; exam mode = score at the end.
   Bank: /assets/question-bank.json (Amey, 80 questions per exam). */
(function () {
  var mount = document.getElementById("practice-app");
  if (!mount) return;
  var BANK = null, state = null;
  var LETTERS = ["A", "B", "C", "D", "E", "F"];

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function shuffle(l) {
    for (var i = l.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1)), t = l[i]; l[i] = l[j]; l[j] = t;
    }
    return l;
  }

  function start(slug, count, mode) {
    var pool = BANK.questions.filter(function (q) { return q.exam === slug; });
    var picked = shuffle(pool.slice()).slice(0, Math.min(count, pool.length));
    var questions = picked.map(function (q) {
      var pairs = shuffle(Object.keys(q.options).sort().map(function (k) {
        return { text: q.options[k], correct: k === q.answer };
      }));
      return { q: q, pairs: pairs, answer: pairs.findIndex(function (p) { return p.correct; }),
               given: null, done: false };
    });
    state = { slug: slug, mode: mode, questions: questions, index: 0, started: Date.now() };
    render();
  }

  function renderStart() {
    mount.innerHTML = "";
    var card = el("div", "quiz__card");
    card.appendChild(el("h2", "quiz__title", "Start a practice session"));

    var examLabel = el("label", "quiz__label", "Certification");
    examLabel.setAttribute("for", "prac-exam");
    var exam = el("select", "quiz__select");
    exam.id = "prac-exam";
    Object.keys(BANK.exams).forEach(function (slug) {
      var o = el("option", null, BANK.exams[slug].title + " (" + BANK.exams[slug].count + " in bank)");
      o.value = slug;
      exam.appendChild(o);
    });

    var countLabel = el("label", "quiz__label", "Questions");
    countLabel.setAttribute("for", "prac-count");
    var count = el("select", "quiz__select");
    count.id = "prac-count";
    [10, 15, 25, 40, 80].forEach(function (n) {
      var o = el("option", null, String(n));
      o.value = n;
      if (n === 15) o.selected = true;
      count.appendChild(o);
    });

    var modeLabel = el("label", "quiz__label", "Mode");
    var modeBox = el("div", "prac-modes");
    [["answer", "Answer mode — instant feedback and rationale per question"],
     ["exam", "Practice quiz — no feedback until the end, scored like the real exam"]].forEach(function (m, i) {
      var l = el("label", "prac-mode");
      var r = el("input");
      r.type = "radio"; r.name = "prac-mode"; r.value = m[0];
      if (i === 0) r.checked = true;
      l.appendChild(r); l.appendChild(document.createTextNode(" " + m[1]));
      modeBox.appendChild(l);
    });

    var go = el("button", "quiz__button quiz__button--primary", "Start");
    go.type = "button";
    go.addEventListener("click", function () {
      var mode = modeBox.querySelector("input:checked").value;
      start(exam.value, parseInt(count.value, 10), mode);
    });

    card.appendChild(examLabel); card.appendChild(exam);
    card.appendChild(countLabel); card.appendChild(count);
    card.appendChild(modeLabel); card.appendChild(modeBox);
    card.appendChild(go);
    mount.appendChild(card);
  }

  function tickTimer(timer) {
    if (state.tick) clearInterval(state.tick);
    state.tick = setInterval(function () {
      var s = Math.floor((Date.now() - state.started) / 1000);
      timer.textContent = Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2);
    }, 1000);
  }

  function render() {
    var item = state.questions[state.index];
    mount.innerHTML = "";
    var card = el("div", "quiz__card");

    var meta = el("div", "quiz__meta");
    meta.appendChild(el("span", null, "Question " + (state.index + 1) + " of " + state.questions.length +
                        " · " + (state.mode === "answer" ? "Answer mode" : "Practice quiz")));
    var timer = el("span", "quiz__timer", "0:00");
    meta.appendChild(timer);
    card.appendChild(meta);

    var bar = el("div", "quiz__bar");
    var fill = el("div", "quiz__bar-fill");
    fill.style.width = Math.round(100 * state.index / state.questions.length) + "%";
    bar.appendChild(fill);
    card.appendChild(bar);

    card.appendChild(el("p", "quiz__question", item.q.question));

    var list = el("div", "quiz__options");
    item.pairs.forEach(function (pair, i) {
      var b = el("button", "quiz__option", LETTERS[i] + ". " + pair.text);
      b.type = "button";
      if (state.mode === "answer" && item.done) {
        b.disabled = true;
        if (i === item.answer) b.classList.add("is-correct");
        else if (i === item.given) b.classList.add("is-incorrect");
      } else if (item.given === i) b.classList.add("is-selected");
      b.addEventListener("click", function () {
        if (state.mode === "answer") {
          if (item.done) return;
          item.given = i; item.done = true;
          render();
        } else {
          item.given = i;
          render();
        }
      });
      list.appendChild(b);
    });
    card.appendChild(list);

    if (state.mode === "answer" && item.done) {
      var ok = item.given === item.answer;
      var fb = el("p", "prac-feedback " + (ok ? "is-right" : "is-wrong"),
                  (ok ? "Correct." : "Not quite — the answer is " + LETTERS[item.answer] + "."));
      card.appendChild(fb);
      card.appendChild(el("p", "quiz__review-r", item.q.rationale));
    }

    var nav = el("div", "quiz__nav");
    if (state.index > 0) {
      var back = el("button", "quiz__button", "Back");
      back.type = "button";
      back.addEventListener("click", function () { state.index--; render(); });
      nav.appendChild(back);
    }
    var isLast = state.index === state.questions.length - 1;
    var answerModeReady = state.mode === "answer" && item.done;
    if (state.mode === "answer" && !item.done && !isLast) {
      var skip = el("button", "quiz__button", "Next");
      skip.type = "button";
      skip.addEventListener("click", function () { state.index++; render(); });
      nav.appendChild(skip);
    } else if (!isLast || state.mode === "answer") {
      var next = el("button", "quiz__button quiz__button--primary", isLast ? "Finish" : "Next");
      next.type = "button";
      if (state.mode === "answer" && !answerModeReady) next.disabled = true;
      if (state.mode === "exam" && item.given === null && isLast) next.disabled = true;
      next.addEventListener("click", function () {
        if (isLast) results(); else { state.index++; render(); }
      });
      nav.appendChild(next);
    }
    card.appendChild(nav);
    mount.appendChild(card);
    card.scrollIntoView({ behavior: "smooth", block: "start" });
    tickTimer(timer);
  }

  function results() {
    if (state.tick) clearInterval(state.tick);
    var right = 0, byDomain = {};
    state.questions.forEach(function (item) {
      var ok = item.given === item.answer;
      if (ok) right++;
      var d = byDomain[item.q.domain] || (byDomain[item.q.domain] = { got: 0, asked: 0 });
      d.asked++; if (ok) d.got++;
    });
    var total = state.questions.length;
    var pct = Math.round(100 * right / total);
    var seconds = Math.floor((Date.now() - state.started) / 1000);

    mount.innerHTML = "";
    var card = el("div", "quiz__card");
    card.appendChild(el("h2", "quiz__title", right + " of " + total + " correct (" + pct + "%)"));
    card.appendChild(el("p", "quiz__meta", "Time " + Math.floor(seconds / 60) + "m " + (seconds % 60) + "s · " +
                        (pct >= 80 ? "Passing standard met (80%)." : "Below the 80% passing standard — review the weak domains below.")));

    var table = el("table", "quiz__table");
    var head = el("tr");
    head.appendChild(el("th", null, "Domain"));
    head.appendChild(el("th", null, "Score"));
    table.appendChild(head);
    Object.keys(byDomain).sort(function (a, b2) {
      return byDomain[a].got / byDomain[a].asked - byDomain[b2].got / byDomain[b2].asked;
    }).forEach(function (d) {
      var tr = el("tr");
      tr.appendChild(el("td", null, d));
      tr.appendChild(el("td", null, byDomain[d].got + "/" + byDomain[d].asked));
      table.appendChild(tr);
    });
    card.appendChild(table);

    state.questions.forEach(function (item, n) {
      var ok = item.given === item.answer;
      var block = el("div", "quiz__review " + (ok ? "is-right" : "is-wrong"));
      block.appendChild(el("p", "quiz__review-q", (n + 1) + ". " + item.q.question));
      item.pairs.forEach(function (pair, i) {
        var note = "";
        if (i === item.answer) note = "  (correct)";
        else if (i === item.given) note = "  (your answer)";
        var line = el("p", "quiz__review-o", LETTERS[i] + ". " + pair.text + note);
        if (i === item.answer) line.classList.add("is-answer");
        block.appendChild(line);
      });
      block.appendChild(el("p", "quiz__review-r", item.q.rationale));
      card.appendChild(block);
    });

    var again = el("button", "quiz__button quiz__button--primary", "New session");
    again.type = "button";
    again.addEventListener("click", renderStart);
    card.appendChild(again);
    mount.appendChild(card);
    mount.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  Promise.all([
    fetch("/assets/question-bank.json").then(function (r) { return r.json(); }),
    fetch("/assets/question-bank-ccdvp.json").then(function (r) { return r.json(); }).catch(function () { return null; }),
    fetch("/assets/question-bank-extra.json").then(function (r) { return r.json(); }).catch(function () { return null; })
  ])
    .then(function (both) {
      var bank = both[0];
      [both[1], both[2]].forEach(function (x) {
        if (x) {
          Object.assign(bank.exams, x.exams);
          bank.questions = bank.questions.concat(x.questions.filter(function (q) { return !q.multi; }));
        }
      });
      var order = ["associate-foundations", "developer-foundations", "developer-professional",
                   "architect-foundations", "architect-professional"];
      var ordered = {};
      order.concat(Object.keys(bank.exams)).forEach(function (k) {
        if (bank.exams[k]) ordered[k] = bank.exams[k];
      });
      bank.exams = ordered;
      BANK = bank;
      renderStart();
    })
    .catch(function () {
      mount.appendChild(el("p", null, "The question bank could not be loaded."));
    });
})();
