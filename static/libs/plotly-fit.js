/* Keeps frozen Plotly figures readable: wraps titles/labels wider than the chart and
   grows the margins until nothing sits outside the drawing area. Runs after every plot. */
(function () {
  var P = window.Plotly;
  if (!P || P.__fit) return;
  P.__fit = true;
  var busy = new WeakSet();

  function wrap(text, ratio) {
    var plain = String(text).replace(/<br\s*\/?>/gi, " ");
    var lines = Math.max(2, Math.ceil(1 / ratio)), out = [], n = Math.ceil(plain.length / lines);
    var words = plain.split(" ");
    if (words.length > 1) {
      var cur = "";
      words.forEach(function (w) {
        if (cur && (cur + " " + w).length > n) { out.push(cur); cur = w; } else cur = cur ? cur + " " + w : w;
      });
      out.push(cur);
    } else {
      for (var i = 0; i < plain.length; i += n) out.push(plain.slice(i, i + n));
    }
    return out.join("<br>");
  }
  function titleText(t) { return t && (typeof t === "string" ? t : t.text); }
  function setTitle(u, key, t, txt) { u[key + (typeof t === "string" ? "" : ".text")] = txt; }

  function pass(gd) {
    var svg = gd.querySelector("svg.main-svg");
    if (!svg || !gd._fullLayout) return false;
    var R = svg.getBoundingClientRect(), L = gd._fullLayout, m = L.margin, pad = 6, upd = {}, changed = false;
    var need = { l: 0, r: 0, t: 0, b: 0 };
    function check(el, onWide) {
      var b = el.getBoundingClientRect();
      if (!b.width || !b.height) return;
      var wide = b.width > R.width - 2 * pad;
      if (wide && onWide) { onWide(b); return; }
      need.l = Math.max(need.l, R.left + pad - b.left);
      need.r = Math.max(need.r, b.right - R.right + pad);
      need.t = Math.max(need.t, R.top + pad - b.top);
      need.b = Math.max(need.b, b.bottom - R.bottom + pad);
    }
    var lay = gd.layout || {};
    var tt = gd.querySelector(".gtitle");
    if (tt) check(tt, function (b) {
      var s = titleText(lay.title); if (s) { setTitle(upd, "title", lay.title, wrap(s, (R.width - 2 * pad) / b.width)); changed = true; }
    });
    ["x", "y"].forEach(function (ax) {
      gd.querySelectorAll("." + ax + "title").forEach(function (el, i) {
        var key = ax + "axis" + (i ? i + 1 : ""), a = lay[key];
        var t = a && a.title; var s = titleText(t);
        var avail = ax === "y" ? R.height : R.width;
        var b = el.getBoundingClientRect(); var len = ax === "y" ? b.height : b.width;
        if (s && len > avail - 2 * pad) { upd[key + ".title.text"] = wrap(s, (avail - 2 * pad) / len); changed = true; }
        else check(el);
      });
    });
    gd.querySelectorAll(".annotation").forEach(function (el) {
      var idx = +el.getAttribute("data-index"), a = (lay.annotations || [])[idx];
      check(el, function (b) {
        if (a && a.text) { upd["annotations[" + idx + "].text"] = wrap(a.text, (R.width - 2 * pad) / b.width); changed = true; }
      });
    });
    gd.querySelectorAll(".legend, .xtick text, .ytick text, .infolayer .g-gtitle").forEach(function (el) { check(el); });
    var sides = { l: "l", r: "r", t: "t", b: "b" };
    Object.keys(sides).forEach(function (k) {
      if (need[k] > 1) { upd["margin." + k] = Math.ceil((m[k] || 0) + need[k]); changed = true; }
    });
    if (changed) { upd.autosize = true; return P.relayout(gd, upd).then(function () { return true; }); }
    return false;
  }

  function fit(gd, n) {
    if (!gd || !gd.querySelector || busy.has(gd)) return;
    busy.add(gd);
    (function loop(i) {
      Promise.resolve(pass(gd)).then(function (again) {
        if (again && i < 7) loop(i + 1); else busy.delete(gd);
      }, function () { busy["delete"](gd); });
    })(0);
  }
  ["newPlot", "plot", "react"].forEach(function (name) {
    var o = P[name]; if (!o) return;
    P[name] = function () {
      var r = o.apply(this, arguments), gd = arguments[0];
      return Promise.resolve(r).then(function (g) {
        if (typeof gd === "string") gd = document.getElementById(gd);
        setTimeout(function () { fit(gd); }, 30); return g;
      });
    };
  });
  var tm;
  window.addEventListener("resize", function () {
    clearTimeout(tm);
    tm = setTimeout(function () { document.querySelectorAll(".js-plotly-plot").forEach(function (g) { fit(g); }); }, 300);
  });
})();
