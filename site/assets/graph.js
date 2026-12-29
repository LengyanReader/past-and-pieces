/* Past & Pieces · knowledge-graph viewer (canvas force layout, no dependencies) — bilingual zh/en */
(function () {
  "use strict";
  var D = window.HP_DATA;
  var canvas = document.getElementById("graph-canvas");
  if (!D || !canvas) return;

  function L(zh, en) {
    return (window.HPi18n && window.HPi18n.lang() === "en") ? en : zh;
  }

  var COLORS = {
    COL: "#2563eb", OBJ: "#16a34a", PER: "#db2777", INS: "#7c3aed",
    PLC: "#0891b2", EVT: "#d97706", SRC: "#64748b", CLM: "#ea580c", QST: "#9333ea"
  };
  var ctx = canvas.getContext("2d");
  var W = 0, H = 640, dpr = 1;

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  var nodes = D.graph.nodes.map(function (n, i) {
    var ang = i * 2.39996, rad = 70 + (i % 11) * 26;
    return {
      id: n.id, type: n.type, label: n.label || n.id, classes: n.classes || [],
      x: W / 2 + Math.cos(ang) * rad, y: H / 2 + Math.sin(ang) * rad, vx: 0, vy: 0, hidden: false
    };
  });
  var byId = {};
  nodes.forEach(function (n) { byId[n.id] = n; });
  var edges = D.graph.edges.filter(function (e) { return byId[e.from] && byId[e.to]; });

  var selected = null;
  var hover = null;
  var searchQ = "";
  var showAllLabels = false;
  var alpha = 1;

  function resize() {
    var box = canvas.parentElement;
    W = Math.max(320, box.clientWidth);
    H = 640;
    dpr = window.devicePixelRatio || 1;
    canvas.width = Math.floor(W * dpr);
    canvas.height = Math.floor(H * dpr);
    canvas.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resize();
  window.addEventListener("resize", resize);

  // -------- legend & filters --------
  var legend = document.getElementById("graph-legend");
  var typeOrder = Object.keys(COLORS).filter(function (t) {
    return nodes.some(function (n) { return n.type === t; });
  });
  typeOrder.forEach(function (t) {
    var cnt = nodes.filter(function (n) { return n.type === t; }).length;
    var lab = document.createElement("label");
    lab.innerHTML = '<input type="checkbox" checked data-type="' + t + '">' +
      '<span class="dot" style="background:' + COLORS[t] + '"></span>' + t + " " + cnt;
    legend.appendChild(lab);
  });
  legend.addEventListener("change", function (ev) {
    var cb = ev.target;
    if (!cb || cb.type !== "checkbox") return;
    var t = cb.getAttribute("data-type");
    nodes.forEach(function (n) { if (n.type === t) n.hidden = !cb.checked; });
    alpha = Math.max(alpha, 0.35);
  });

  // -------- interaction --------
  var searchInput = document.getElementById("graph-search");
  if (searchInput) {
    searchInput.addEventListener("input", function () {
      searchQ = (searchInput.value || "").trim().toLowerCase();
    });
  }
  document.getElementById("graph-reset").addEventListener("click", function () {
    nodes.forEach(function (n, i) {
      var ang = i * 2.39996, rad = 70 + (i % 11) * 26;
      n.x = W / 2 + Math.cos(ang) * rad; n.y = H / 2 + Math.sin(ang) * rad;
      n.vx = 0; n.vy = 0;
    });
    alpha = 1;
  });
  var labelBtn = document.getElementById("graph-toggle-labels");
  function updateLabelBtn() {
    var zh = showAllLabels ? "隐藏标签" : "显示全部标签";
    var en = showAllLabels ? "Hide labels" : "Show all labels";
    labelBtn.setAttribute("data-i18n-zh", zh);
    labelBtn.setAttribute("data-i18n-en", en);
    labelBtn.textContent = L(zh, en);
  }
  labelBtn.addEventListener("click", function () {
    showAllLabels = !showAllLabels;
    updateLabelBtn();
  });
  updateLabelBtn();

  function findNode(mx, my) {
    var best = null, bd = 18 * 18;
    nodes.forEach(function (n) {
      if (n.hidden) return;
      var dx = n.x - mx, dy = n.y - my, d2 = dx * dx + dy * dy;
      if (d2 < bd) { bd = d2; best = n; }
    });
    return best;
  }
  function canvasPos(ev) {
    var r = canvas.getBoundingClientRect();
    return { x: ev.clientX - r.left, y: ev.clientY - r.top };
  }
  var dragging = null, dragMoved = false;
  canvas.addEventListener("mousedown", function (ev) {
    var p = canvasPos(ev);
    var n = findNode(p.x, p.y);
    dragging = n; dragMoved = false;
  });
  window.addEventListener("mousemove", function (ev) {
    var p = canvasPos(ev);
    if (dragging) {
      var dx = p.x - dragging.x, dy = p.y - dragging.y;
      if (dx * dx + dy * dy > 9) dragMoved = true;
      dragging.x = p.x; dragging.y = p.y; dragging.vx = 0; dragging.vy = 0;
      alpha = Math.max(alpha, 0.25);
    } else {
      hover = findNode(p.x, p.y);
      canvas.style.cursor = hover ? "pointer" : "grab";
    }
  });
  window.addEventListener("mouseup", function () {
    if (dragging && !dragMoved) {
      selected = dragging;
      showDetail(selected);
    }
    dragging = null;
  });

  var detailEl = document.getElementById("graph-detail");
  function neighbours(id) {
    var out = [];
    edges.forEach(function (e) {
      if (e.from === id) out.push({ other: e.to, type: e.type });
      else if (e.to === id) out.push({ other: e.from, type: e.type });
    });
    return out;
  }
  function showDetail(n) {
    if (!n) {
      detailEl.innerHTML = L("点击一个节点查看它的关系、类目与描述。",
                             "Click a node to see its relations, classes and description.");
      return;
    }
    var nb = neighbours(n.id);
    var html = '<div><span class="id mono">' + esc(n.id) + "</span> " +
      '<span class="badge b-neutral">' + esc(n.type) + "</span></div>" +
      '<div style="margin:4px 0"><strong>' + esc(n.label) + "</strong></div>";
    if (n.classes && n.classes.length) {
      html += '<div class="muted">' + L("类目: ", "Classes: ") + n.classes.map(function (c) {
        return '<span class="badge b-neutral">' + esc(c) + "</span>";
      }).join(" ") + "</div>";
    }
    html += '<div style="margin-top:6px">' + L(nb.length + " 条连接:", nb.length + " connections:") + "</div>";
    html += nb.map(function (x) {
      var o = byId[x.other];
      return '<div class="rel">— <span class="mono">' + esc(x.type) + "</span> → " +
        esc(o ? o.label : x.other) + ' <span class="muted">(' + esc(x.other) + ")</span></div>";
    }).join("");
    detailEl.innerHTML = html;
  }

  // -------- physics --------
  function tick() {
    var vis = nodes.filter(function (n) { return !n.hidden; });
    for (var i = 0; i < vis.length; i++) {
      var a = vis[i];
      for (var j = i + 1; j < vis.length; j++) {
        var b = vis[j];
        var dx = b.x - a.x, dy = b.y - a.y;
        var d2 = dx * dx + dy * dy + 0.01;
        if (d2 > 250000) continue;
        var d = Math.sqrt(d2);
        var f = 2600 / d2 * alpha;
        var fx = dx / d * f, fy = dy / d * f;
        a.vx -= fx; a.vy -= fy; b.vx += fx; b.vy += fy;
      }
    }
    edges.forEach(function (e) {
      var a = byId[e.from], b = byId[e.to];
      if (a.hidden || b.hidden) return;
      var dx = b.x - a.x, dy = b.y - a.y;
      var d = Math.sqrt(dx * dx + dy * dy) + 0.01;
      var f = (d - 95) * 0.012 * alpha;
      var fx = dx / d * f, fy = dy / d * f;
      a.vx += fx; a.vy += fy; b.vx -= fx; b.vy -= fy;
    });
    vis.forEach(function (n) {
      n.vx += (W / 2 - n.x) * 0.0025;
      n.vy += (H / 2 - n.y) * 0.0025;
      n.vx *= 0.82; n.vy *= 0.82;
      n.x += n.vx; n.y += n.vy;
      var pad = 26;
      if (n.x < pad) { n.x = pad; n.vx = Math.abs(n.vx) * 0.4; }
      if (n.x > W - pad) { n.x = W - pad; n.vx = -Math.abs(n.vx) * 0.4; }
      if (n.y < pad) { n.y = pad; n.vy = Math.abs(n.vy) * 0.4; }
      if (n.y > H - pad) { n.y = H - pad; n.vy = -Math.abs(n.vy) * 0.4; }
    });
  }

  function matches(n) {
    if (!searchQ) return false;
    return (n.id + " " + n.label + " " + (n.classes || []).join(" ")).toLowerCase().indexOf(searchQ) >= 0;
  }
  function isNeighbour(id) {
    if (!selected) return false;
    return edges.some(function (e) {
      return (e.from === selected.id && e.to === id) || (e.to === selected.id && e.from === id);
    });
  }

  // -------- drawing --------
  function draw() {
    ctx.clearRect(0, 0, W, H);
    edges.forEach(function (e) {
      var a = byId[e.from], b = byId[e.to];
      if (a.hidden || b.hidden) return;
      var active = selected && (e.from === selected.id || e.to === selected.id);
      ctx.strokeStyle = e.kind === "event" ? "#c4b5fd" : (e.kind === "support" ? "#fdba74" : "#cbd5e1");
      ctx.globalAlpha = active ? 0.95 : 0.35;
      ctx.lineWidth = active ? 1.6 : 1;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
      ctx.stroke();
    });
    ctx.globalAlpha = 1;
    nodes.forEach(function (n) {
      if (n.hidden) return;
      var isSel = selected && selected.id === n.id;
      var isNb = isNeighbour(n.id);
      var m = matches(n);
      var r = n.type === "COL" ? 8 : (n.type === "SRC" || n.type === "CLM" || n.type === "QST" ? 4.5 : 6);
      if (isSel) r += 3;
      ctx.beginPath();
      ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
      ctx.fillStyle = COLORS[n.type] || "#94a3b8";
      ctx.globalAlpha = (searchQ && !m) ? 0.25 : 1;
      ctx.fill();
      if (isSel || isNb || m) {
        ctx.lineWidth = 2;
        ctx.strokeStyle = isSel ? "#111827" : (m ? "#facc15" : "#60a5fa");
        ctx.stroke();
      }
      var show = isSel || m || isNb || showAllLabels ||
        (n.type !== "SRC" && n.type !== "CLM" && n.type !== "QST");
      if (show) {
        ctx.globalAlpha = (searchQ && !m && !isSel && !isNb) ? 0.3 : 1;
        ctx.fillStyle = isSel ? "#111827" : "#334155";
        ctx.font = (isSel || m ? "600 " : "") + "10px system-ui, sans-serif";
        var label = n.label.length > 26 ? n.label.slice(0, 26) + "…" : n.label;
        ctx.fillText(label, n.x + r + 3, n.y + 3);
      }
      ctx.globalAlpha = 1;
    });
  }

  function loop() {
    if (alpha > 0.01) {
      tick();
      alpha *= 0.995;
    }
    draw();
    requestAnimationFrame(loop);
  }
  if (window.HPi18n && window.HPi18n.onChange) {
    window.HPi18n.onChange(function () {
      updateLabelBtn();
      showDetail(selected);
    });
  }
  showDetail(null);
  loop();
})();
