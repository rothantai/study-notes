/* 國一段考複習：隨堂快問快答、錯題本、段落標記、重點遮罩、完成進度 */
(function (global) {
  var KEY = 'study-notes-v1';
  var S = {};
  try { S = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { S = {}; }
  S.wrong = S.wrong || {}; S.marks = S.marks || {}; S.done = S.done || {};
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

  var PAGE = { id: '', title: '', url: '' };
  var L = 'ABCDEFGH';

  // 選項每次隨機排列，答案不會固定在同一個位置
  function shuffle(a) {
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function norm(s) {
    return String(s).replace(/[０-９]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })
      .replace(/[－−]/g, '-').replace(/[＋]/g, '+').replace(/[：]/g, ':').replace(/[\s，,。公分cm分鐘]/gi, '').toLowerCase();
  }
  function jump(hash, instant) {
    var t = document.querySelector(hash);
    if (!t) return;
    t.scrollIntoView({ behavior: instant ? 'auto' : 'smooth', block: 'start' });
    t.classList.remove('flash'); void t.offsetWidth; t.classList.add('flash');
    try { history.replaceState(null, '', hash); } catch (e) {}
  }

  /* ---------- 進度（我已完成） ---------- */
  function doneButtons(total) {
    var d = S.done[PAGE.id] = S.done[PAGE.id] || {};
    function render() {
      var n = 0;
      document.querySelectorAll('.done-btn').forEach(function (b) {
        var on = !!d[b.dataset.id]; b.setAttribute('aria-pressed', on);
        b.textContent = on ? '✓ 已完成（再按一次取消）' : '我已完成'; if (on) n++;
        var a = document.querySelector('.nav a[href="#' + b.dataset.id + '"]'); if (a) a.classList.toggle('done', on);
      });
      var t = document.getElementById('progtxt'), bar = document.getElementById('progbar');
      if (t) t.textContent = '已完成 ' + n + '／' + total; if (bar) bar.style.width = (n / total * 100) + '%';
    }
    document.addEventListener('click', function (e) {
      var b = e.target.closest('.done-btn'); if (!b) return;
      d[b.dataset.id] = !d[b.dataset.id]; save(); render();
    });
    render();
  }

  /* ---------- 段落標記 ---------- */
  function markSections(list) {
    // list: [{el: sectionElement, host: element to put button in, id, label}]
    list.forEach(function (it) {
      var k = PAGE.id + ':' + it.id;
      var b = el('button', 'mark-btn'); b.type = 'button';
      function paint() { var on = !!S.marks[k]; b.classList.toggle('on', on); b.textContent = on ? '★ 已標記' : '☆ 標記再複習'; }
      b.addEventListener('click', function () {
        if (S.marks[k]) delete S.marks[k];
        else S.marks[k] = { page: PAGE.id, title: it.title || PAGE.title, url: PAGE.url + '#' + it.id, label: it.label, subject: it.subject || PAGE.subject || subjectOf(PAGE.id), time: Date.now() };
        save(); paint();
      });
      paint(); it.host.appendChild(b);
    });
  }

  /* 科目代碼：段考頁的頁面 id 是「exam3-科目」，例如 exam3-hist */
  function subjectOf(page) {
    var m = /^exam\d+-([a-z]+)/.exec(page || '');
    return m ? m[1] : '';
  }

  /* ---------- 重點遮罩：{{關鍵字}} → 點一下才顯示 ---------- */
  function maskify(html) {
    return String(html).replace(/\{\{([\s\S]+?)\}\}/g, '<span class="mask" tabindex="0" role="button" aria-label="點一下顯示">$1</span>');
  }
  document.addEventListener('click', function (e) {
    var m = e.target.closest && e.target.closest('.mask'); if (m) m.classList.toggle('show');
  });
  document.addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.key === ' ') && e.target.classList && e.target.classList.contains('mask')) { e.preventDefault(); e.target.classList.toggle('show'); }
  });

  /* ---------- 快問快答 ---------- */
  var stats = { total: 0, first: {}, list: [] };
  function wrongKey(q) { return (q.page || PAGE.id) + ':' + q.id; }

  function recordWrong(q) {
    var k = wrongKey(q), w = S.wrong[k] || { count: 0 };
    w.page = q.page || PAGE.id; w.title = q.pageTitle || PAGE.title; w.id = q.id;
    w.subject = q.subject || w.subject || PAGE.subject || subjectOf(w.page);
    w.url = (q.url || PAGE.url) + '#' + (q.sec || ''); w.qurl = (q.url || PAGE.url) + '#q-' + q.id;
    w.secName = q.secName || ''; w.q = q.qText || q.q; w.opts = q.opts || null; w.ans = q.ans;
    w.hint = q.hint || ''; w.why = q.why || null; w.explain = q.explain || ''; w.fig = !!q.fig;
    w.count++; w.time = Date.now(); w.fixed = false; S.wrong[k] = w; save();
  }
  function markFixed(q) { var k = wrongKey(q); if (S.wrong[k]) { S.wrong[k].fixed = true; S.wrong[k].time = Date.now(); save(); } }

  // attach(box, q): box 是題目容器；q: {id, q, opts?, ans, hint, explain, sec, secName}
  function attach(box, q, opt) {
    opt = opt || {};
    box.classList.add('sq'); if (!opt.review) box.id = box.id || 'q-' + q.id;
    var fb = el('div', 'sq-fb'); fb.hidden = true;
    var tries = 0, done = false, reported = false;
    function report(ok) { if (!reported) { reported = true; if (opt.onResult) opt.onResult(ok, q); } }
    var isFill = !q.opts;
    var area;
    var order = [];
    if (!isFill) {
      order = q.opts.map(function (o, i) { return i; });
      if (!q.opts.some(function (o) { return /以上/.test(o); })) shuffle(order);
      area = el('div', 'sq-opts');
      order.forEach(function (i, pos) {
        var b = el('button', 'sq-opt', '<b>' + L[pos] + '</b><span>' + q.opts[i] + '</span>'); b.type = 'button'; b.dataset.i = i;
        area.appendChild(b);
      });
    } else {
      area = el('div', 'sq-fill');
      area.innerHTML = '<input type="text" inputmode="' + (q.inputmode || 'text') + '" placeholder="' + (q.placeholder || '輸入答案') + '" aria-label="答案"><button type="button">送出</button>';
    }
    var tools = el('div', 'sq-tools');
    var star = el('button', 'sq-star'); star.type = 'button';
    function paintStar() { var w = S.wrong[wrongKey(q)]; var on = w && !w.fixed; star.textContent = on ? '★ 在錯題本中' : '☆ 加入錯題本'; star.classList.toggle('on', !!on); }
    star.addEventListener('click', function () {
      var w = S.wrong[wrongKey(q)];
      if (w && !w.fixed) { markFixed(q); } else { recordWrong(q); S.wrong[wrongKey(q)].count--; save(); }
      paintStar(); if (opt.onChange) opt.onChange();
    });
    tools.appendChild(star);
    box.appendChild(area); box.appendChild(fb); box.appendChild(tools);
    paintStar();
    var counted = !opt.review && !opt.mini;
    if (counted) { stats.total++; stats.list.push(q); }

    function correct() {
      done = true;
      if (counted && stats.first[q.id] === undefined) stats.first[q.id] = true;
      // 錯題本規則：只有在錯題本裡第一次就答對，才算訂正
      if (opt.review && tries === 0) markFixed(q);
      fb.hidden = false; fb.className = 'sq-fb ok';
      var note = tries === 0 ? (opt.review ? '已訂正，這題移到「已訂正」。' : '')
        : (opt.review ? '這次先答錯了，下次在錯題本第一次就答對，才算訂正。' : '這題已放進錯題本，之後到錯題本第一次就答對，才算訂正。');
      fb.innerHTML = '<b>✓ 答對了！</b>' + (q.explain ? '<div class="sq-exp">' + q.explain + '</div>' : '') + (note ? '<div class="sq-note">' + note + '</div>' : '');
      report(tries === 0);
      paintStar(); refresh(); if (opt.onChange) opt.onChange();
    }
    function wrong(pickText, idx) {
      tries++;
      if (counted && stats.first[q.id] === undefined) stats.first[q.id] = false;
      recordWrong(q); report(false);
      fb.hidden = false; fb.className = 'sq-fb ng';
      var html = '<b>✗ 還不對' + (pickText ? '（你' + (isFill ? '填了 ' : '選了 ') + pickText + '）' : '') + '</b>';
      var hint = (q.why && idx != null && q.why[idx]) || q.hint;
      if (hint) html += '<div class="sq-hint"><span>解析提示</span>' + hint + '</div>';
      html += '<div class="sq-acts">';
      var asLink = opt.review || q.goUrl;
      if (q.sec && !asLink) html += '<button type="button" class="sq-go">↑ 回到重點：' + (q.secName || '對應段落') + '</button>';
      if (q.sec && asLink) html += '<a class="sq-go" href="' + (q.goUrl || q.url || '') + '#' + q.sec + '">→ 回到重點：' + (q.secName || '對應段落') + '</a>';
      html += '<button type="button" class="sq-show">看正確答案</button></div>';
      fb.innerHTML = html;
      var go = fb.querySelector('button.sq-go'); if (go) go.addEventListener('click', function () { jump('#' + q.sec); });
      fb.querySelector('.sq-show').addEventListener('click', reveal);
      paintStar(); refresh(); if (opt.onChange) opt.onChange();
    }
    function reveal() {
      done = true;
      var ansText = isFill ? (Array.isArray(q.ans) ? q.ans[0] : q.ans) : L[order.indexOf(q.ans)];
      if (!isFill) area.querySelectorAll('.sq-opt').forEach(function (b) { b.disabled = true; if (+b.dataset.i === q.ans) b.classList.add('right'); });
      else area.querySelectorAll('input,button').forEach(function (x) { x.disabled = true; });
      fb.className = 'sq-fb info';
      fb.innerHTML = '<b>正確答案：' + ansText + '</b>' + (q.explain ? '<div class="sq-exp">' + q.explain + '</div>' : '') +
        '<div class="sq-note">已放進錯題本，之後到「我的錯題本」再練一次。</div>';
    }
    if (!isFill) {
      area.addEventListener('click', function (e) {
        var b = e.target.closest('.sq-opt'); if (!b || done || b.disabled) return;
        var i = +b.dataset.i;
        if (i === q.ans) { b.classList.add('right'); area.querySelectorAll('.sq-opt').forEach(function (x) { x.disabled = true; }); correct(); }
        else { b.classList.add('bad'); b.disabled = true; wrong('(' + L[order.indexOf(i)] + ')', i); }
      });
    } else {
      var inp = area.querySelector('input'), btn = area.querySelector('button');
      function submit() {
        if (done) return; var v = norm(inp.value); if (!v) return;
        var ok = [].concat(q.ans).some(function (a) { return norm(a) === v; });
        if (ok) { inp.classList.add('right'); inp.disabled = btn.disabled = true; correct(); }
        else { inp.classList.add('bad'); wrong(inp.value); inp.select(); }
      }
      btn.addEventListener('click', submit);
      inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') submit(); inp.classList.remove('bad'); });
    }
  }

  var summaryEl = null;
  function refresh() {
    if (!summaryEl) return;
    var ans = Object.keys(stats.first), ok = ans.filter(function (k) { return stats.first[k]; }).length;
    var wrongSecs = {};
    stats.list.forEach(function (q) { if (stats.first[q.id] === false && q.sec) wrongSecs[q.sec] = q.secName || q.sec; });
    var secBtns = Object.keys(wrongSecs).map(function (s) { return '<button type="button" data-sec="' + s + '">' + wrongSecs[s] + '</button>'; }).join('');
    summaryEl.innerHTML = '<div class="sq-sum-t">第一次就答對 <b>' + ok + '</b>／' + ans.length + ' 題（共 ' + stats.total + ' 題）</div>' +
      (secBtns ? '<div class="sq-sum-r">建議回去看：' + secBtns + '</div>' : '') +
      '<a class="sq-sum-link" href="' + rootHref() + 'review.html">我的錯題本 →</a>';
  }
  function rootHref() { var depth = (PAGE.url.match(/\//g) || []).length; return depth ? new Array(depth + 1).join('../') : ''; }
  function quiz(container, list, o) {
    o = o || {};
    list.forEach(function (q, i) {
      var box = el('div', 'q-card');
      box.innerHTML = '<div class="sq-h"><span class="qn">' + (i + 1) + '</span><div class="sq-q">' + q.q + '</div></div>';
      container.appendChild(box); attach(box, q, { mini: o.mini });
    });
    if (!o.mini) summary(container);
  }
  // 本節小測驗：放在段落最後（before 之前）。rows: [題目, 選項陣列或 null, 答案, 提示, 解析]
  function mini(section, before, secName, rows) {
    var wrap = el('div', 'mini');
    wrap.innerHTML = '<div class="mini-h"><b>本節小測驗</b><span>' + rows.length + ' 題・答錯會提示，並放進錯題本</span></div>';
    var box = el('div'); wrap.appendChild(box);
    if (before && before.parentNode === section) section.insertBefore(wrap, before); else section.appendChild(wrap);
    quiz(box, rows.map(function (r, i) {
      return { id: 'm-' + section.id + '-' + (i + 1), q: r[0], opts: r[1] || null, ans: r[2], hint: r[3], explain: r[4],
        sec: section.id, secName: secName, inputmode: r[1] ? null : 'numeric' };
    }), { mini: true });
  }
  function summary(container) {
    summaryEl = el('div', 'sq-sum'); container.appendChild(summaryEl);
    summaryEl.addEventListener('click', function (e) { var b = e.target.closest('button[data-sec]'); if (b) jump('#' + b.dataset.sec); });
    refresh();
  }

  global.Study = {
    init: function (p) { PAGE = p; },
    doneButtons: doneButtons, markSections: markSections, quiz: quiz, attach: attach, summary: summary, mini: mini,
    maskify: maskify, subjectOf: subjectOf, shuffle: shuffle,
    jump: jump, data: function () { return S; }, save: save
  };
})(window);
