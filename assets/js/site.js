(function () {
  var root = document.documentElement;
  var T = {};
  try { T = JSON.parse(document.getElementById("i18n").textContent) } catch (e) {}
  var zh = root.lang === "zh";
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;") }
  var HS = '<span class="hs">#</span>';

  /* theme: follows the system until the button is used, then remembers the choice */
  var tb = document.getElementById("theme");
  function isDark() { var t = root.getAttribute("data-theme"); return t ? t === "dark" : matchMedia("(prefers-color-scheme: dark)").matches }
  var SV = '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">';
  function themeLabel() {
    var d = isDark();
    tb.innerHTML = SV + (d ? '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>' : '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>') + "</svg>";
    var l = d ? T.light : T.dark; tb.setAttribute("aria-label", l); tb.title = l;
  }
  themeLabel();
  tb.addEventListener("click", function () {
    var n = isDark() ? "light" : "dark"; root.setAttribute("data-theme", n);
    try { localStorage.setItem("pinn-theme", n) } catch (e) {}
    themeLabel();
  });

  /* code blocks: copy button */
  document.querySelectorAll(".copy").forEach(function (b) {
    b.addEventListener("click", function () {
      var pre = b.closest(".codeblk").querySelector("pre");
      var done = function () { b.textContent = T.copied; b.classList.add("ok"); setTimeout(function () { b.textContent = T.copy; b.classList.remove("ok") }, 1500) };
      var select = function () { var r = document.createRange(); r.selectNodeContents(pre); var s = getSelection(); s.removeAllRanges(); s.addRange(r) };
      try { navigator.clipboard.writeText(pre.innerText).then(done, select) } catch (e) { select() }
    });
  });

  /* figures: click to enlarge */
  var lb = document.getElementById("lb");
  document.querySelectorAll("article figure img").forEach(function (img) {
    img.addEventListener("click", function () {
      var cap = img.closest("figure").querySelector("figcaption");
      document.getElementById("lbimg").src = img.currentSrc || img.src;
      document.getElementById("lbcap").textContent = cap ? cap.textContent : (img.alt || "");
      if (lb.showModal) lb.showModal();
    });
  });
  document.getElementById("lbclose").addEventListener("click", function () { lb.close() });
  lb.addEventListener("click", function (e) { if (e.target === lb) lb.close() });

  /* navbar: hides while scrolling down, comes back on scroll up; stays hidden briefly after an in-page jump so it never covers the target */
  var hd = document.querySelector(".wrap>header");
  if (hd) {
    var lastY = window.scrollY, pinUntil = location.hash ? Date.now() + 800 : 0;
    var onScroll = function () {
      var y = window.scrollY, d = y - lastY;
      hd.classList.toggle("stuck", y > 0);
      if (y <= hd.offsetHeight) hd.classList.remove("hide");
      else if (d > 4 || Date.now() < pinUntil) hd.classList.add("hide");
      else if (d < -4) hd.classList.remove("hide");
      if (Math.abs(d) > 4 || y <= 0) lastY = y;
    };
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (a && a.getAttribute("href").length > 1) { pinUntil = Date.now() + 800; hd.classList.add("hide") }
    });
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }

  /* collapsibles open and close smoothly */
  document.querySelectorAll("details").forEach(function (d) {
    var s = d.querySelector("summary"); if (!s) return;
    var dc = document.createElement("div"); dc.className = "dc";
    while (s.nextSibling) dc.appendChild(s.nextSibling);
    d.appendChild(dc);
    var anim = null;
    s.addEventListener("click", function (e) {
      if (reduce || !dc.animate) return;
      e.preventDefault(); if (anim) anim.cancel();
      var opening = !d.open || d.dataset.closing === "1";
      if (opening) {
        d.dataset.closing = ""; d.open = true;
        anim = dc.animate([{ height: "0px", opacity: 0 }, { height: dc.scrollHeight + "px", opacity: 1 }], { duration: 200, easing: "ease" });
        anim.onfinish = function () { anim = null };
      } else {
        d.dataset.closing = "1";
        anim = dc.animate([{ height: dc.offsetHeight + "px", opacity: 1 }, { height: "0px", opacity: 0 }], { duration: 180, easing: "ease" });
        anim.onfinish = function () { d.open = false; d.dataset.closing = ""; anim = null };
      }
    });
  });

  /* outline: mark the section being read */
  var tocLinks = [].slice.call(document.querySelectorAll(".sidetoc ol a"));
  if (tocLinks.length) {
    var targets = tocLinks.map(function (a) { return document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))) });
    var spy = function () {
      var best = null;
      targets.forEach(function (el, i) { if (el && el.getBoundingClientRect().top < 40) best = tocLinks[i] });
      var openLis = [];
      if (best) [].forEach.call(document.querySelectorAll('.sidetoc a[href="' + best.getAttribute("href") + '"], details.toc a[href="' + best.getAttribute("href") + '"]'), function (a) {
        for (var li = a.closest("li"); li; li = li.parentElement && li.parentElement.closest("li")) openLis.push(li);
      });
      document.querySelectorAll(".sidetoc li.open, details.toc li.open").forEach(function (l) { if (openLis.indexOf(l) < 0) l.classList.remove("open"); });
      openLis.forEach(function (l) { l.classList.add("open"); });
      [].forEach.call(document.querySelectorAll('ol[data-expand="1"] ol'), function (ol) {
        var want = ol.parentElement.classList.contains("open") ? ol.scrollHeight + "px" : "0px";
        if (ol.style.maxHeight !== want) ol.style.maxHeight = want;
      });
      tocLinks.forEach(function (a) {
        var on = a === best; a.classList.toggle("active", on);
        if (on) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      });
      if (best && best.offsetParent) {
        var nv = best.closest("nav");
        if (nv.scrollHeight > nv.clientHeight) {
          var r = best.getBoundingClientRect(), n = nv.getBoundingClientRect();
          if (r.top < n.top + 8) nv.scrollTop -= n.top + 8 - r.top; else if (r.bottom > n.bottom - 8) nv.scrollTop += r.bottom - n.bottom + 8;
        }
      }
    };
    window.addEventListener("scroll", spy, { passive: true }); spy();
  }

  /* list pages: sort and tag filter over the cards already in the page */
  var side = document.getElementById("ctl"), list = document.getElementById("list");
  if (side && list) {
    var items = [].map.call(list.querySelectorAll(".card"), function (el) {
      return { el: el, date: el.dataset.date, title: el.dataset.title, tags: JSON.parse(el.dataset.tags || "[]") };
    });
    var bar = side.querySelector(".tagbar"), countEl = document.getElementById("count"), current = "all", sortMode = "new";
    var counts = {}; items.forEach(function (p) { p.tags.forEach(function (t) { counts[t] = (counts[t] || 0) + 1 }) });
    var names = ["all"].concat(Object.keys(counts).sort(function (a, b) { return counts[b] - counts[a] || a.localeCompare(b) }));
    names.forEach(function (t) {
      var b = document.createElement("button"); b.type = "button"; b.className = "tag"; b.dataset.f = t;
      b.innerHTML = "<span>" + (t === "all" ? esc(T.all) : HS + esc(t)) + '</span><span class="n">' + (t === "all" ? items.length : counts[t]) + "</span>";
      b.addEventListener("click", function () { setFilter(t, true) }); bar.appendChild(b);
    });
    var tg = document.createElement("button"); tg.type = "button"; tg.className = "tagtoggle"; tg.setAttribute("aria-controls", bar.id);
    var tgLabel = function () {
      var o = side.classList.contains("open"); tg.setAttribute("aria-expanded", String(o));
      tg.innerHTML = (current === "all" ? esc(T.filter) : esc(T.tag) + T.colon + " <b>" + HS + esc(current) + "</b>") + " " + (o ? "−" : "+");
    };
    tg.addEventListener("click", function () { side.classList.toggle("open"); tgLabel() }); side.insertBefore(tg, bar);
    var render = function (animate) {
      var shown = items.filter(function (p) { return current === "all" || p.tags.indexOf(current) >= 0 });
      shown.sort(function (a, b) { return a.date < b.date ? 1 : a.date > b.date ? -1 : 0 });
      if (sortMode === "old") shown.reverse();
      if (sortMode === "title") shown.sort(function (a, b) { return a.title.localeCompare(b.title, zh ? "zh" : "en") });
      var byYear = sortMode !== "title", per = {}, frag = document.createDocumentFragment(), year = null, cards = null;
      shown.forEach(function (p) { var y = p.date.slice(0, 4); per[y] = (per[y] || 0) + 1 });
      shown.forEach(function (p) {
        var y = byYear ? p.date.slice(0, 4) : "x";
        if (y !== year) {
          if (byYear) { var h = document.createElement("p"); h.className = "year"; h.innerHTML = y + "<span>" + per[y] + "</span>"; frag.appendChild(h) }
          cards = document.createElement("div"); cards.className = "cards"; if (!byYear) cards.style.marginTop = "14px";
          frag.appendChild(cards); year = y;
        }
        cards.appendChild(p.el);
      });
      if (!shown.length) { var e = document.createElement("p"); e.className = "empty"; e.textContent = T.nothing; frag.appendChild(e) }
      list.textContent = ""; list.appendChild(frag);
      if (animate) { list.classList.remove("swap"); void list.offsetWidth; list.classList.add("swap") }
      var n = shown.length;
      countEl.textContent = (n === 1 ? countEl.dataset.one : countEl.dataset.many).replace("{n}", n) + (current === "all" ? "" : T.tagged.replace("{t}", "#" + current)) + T.end;
    };
    var setFilter = function (t, animate) {
      current = counts[t] ? t : "all"; tgLabel();
      bar.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.f === current)) });
      render(animate);
      try {
        var u = new URL(location.href);
        if (current === "all") u.searchParams.delete("tag"); else u.searchParams.set("tag", current);
        history.replaceState(null, "", u);
      } catch (e) {}
    };
    var sb = side.querySelectorAll(".sortbar button");
    sb.forEach(function (b) {
      b.addEventListener("click", function () {
        sortMode = b.dataset.s; sb.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)) }); render(true);
      });
    });
    list.addEventListener("click", function (e) {
      var a = e.target.closest("a.tag[data-tag]");
      if (a) { e.preventDefault(); setFilter(a.dataset.tag, true); window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }) }
    });
    side.hidden = false;
    var start = "all"; try { start = new URL(location.href).searchParams.get("tag") || "all" } catch (e) {}
    setFilter(start, false);
  }

  /* search: Cmd/Ctrl+K or "/" opens it; the index is fetched on first use */
  var sd = document.getElementById("search"), q = document.getElementById("q"), res = document.getElementById("results"), sel = 0, hits = [], index = null;
  var isMac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
  var kh = isMac ? "⌘K" : "Ctrl K";
  document.getElementById("kbdhint").textContent = kh;
  var sbtn = document.getElementById("searchbtn"); sbtn.title = T.search + " (" + kh + ")";
  function loadIndex() {
    if (index) return;
    index = [];
    fetch(document.querySelector("header .site").getAttribute("href") + "index.json")
      .then(function (r) { return r.json() }).then(function (d) { index = d; if (sd.open) search() }).catch(function () {});
  }
  function hl(s, term) {
    if (!term) return esc(s);
    var i = s.toLowerCase().indexOf(term); if (i < 0) return esc(s);
    return esc(s.slice(0, i)) + "<mark>" + esc(s.slice(i, i + term.length)) + "</mark>" + esc(s.slice(i + term.length));
  }
  function search() {
    var term = q.value.trim().toLowerCase();
    hits = (index || []).filter(function (x) {
      return !term || (x.t + " " + x.d + " " + x.g.join(" ")).toLowerCase().indexOf(term) >= 0;
    }).slice(0, 8);
    sel = 0;
    res.innerHTML = hits.length ? hits.map(function (x, i) {
      return '<li role="option" aria-selected="' + (i === 0) + '"><a href="' + esc(x.u) + '"><span class="k1">' + esc(x.k) + "</span><span>" + hl(x.t, term) + '</span><span class="k3">' + x.date + "</span></a></li>";
    }).join("") : (term ? '<p class="none">' + esc(T.none) + " “" + esc(q.value) + "”</p>" : "");
  }
  function mark() {
    [].forEach.call(res.children, function (li, i) {
      li.setAttribute("aria-selected", String(i === sel));
      if (i === sel && li.scrollIntoView) li.scrollIntoView({ block: "nearest" });
    });
  }
  function openSearch() { if (sd.open) return; loadIndex(); q.value = ""; search(); sd.showModal(); q.focus() }
  sbtn.addEventListener("click", openSearch);
  var nf = document.getElementById("nfsearch"); if (nf) nf.addEventListener("click", openSearch);
  document.addEventListener("keydown", function (e) {
    var typing = /INPUT|TEXTAREA|SELECT/.test(e.target.tagName || "") || e.target.isContentEditable;
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openSearch(); return }
    if (e.key === "/" && !typing && !sd.open) { e.preventDefault(); openSearch() }
  });
  q.addEventListener("input", search);
  q.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); if (hits.length) { sel = (sel + 1) % hits.length; mark() } }
    else if (e.key === "ArrowUp") { e.preventDefault(); if (hits.length) { sel = (sel - 1 + hits.length) % hits.length; mark() } }
    else if (e.key === "Escape") { e.preventDefault(); sd.close() }
    else if (e.key === "Enter" && hits[sel]) { e.preventDefault(); location.href = hits[sel].u }
  });
  sd.addEventListener("click", function (e) { if (e.target === sd) sd.close() });
})();
