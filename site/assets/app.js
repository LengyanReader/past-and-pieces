/* Past & Pieces · registry browser (claims / sources / entities / events / questions) — bilingual zh/en */
(function () {
  "use strict";
  var D = window.HP_DATA;
  var root = document.getElementById("reg-out");
  if (!D || !root) return;

  var qInput = document.getElementById("reg-q");
  var tabs = document.getElementById("reg-tabs");
  var countEl = document.getElementById("reg-count");
  var state = { tab: "claims", q: "" };

  function L(zh, en) {
    return (window.HPi18n && window.HPi18n.lang() === "en") ? en : zh;
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function badgeStatus(s) {
    var v = String(s || "").toLowerCase();
    if (v.indexOf("partially") >= 0) return '<span class="badge b-partial">Partially Verified</span>';
    if (v.indexOf("verified") >= 0) return '<span class="badge b-verified">Verified</span>';
    if (v.indexOf("extracted") >= 0) return '<span class="badge b-extracted">Extracted</span>';
    if (v.indexOf("unverified") >= 0) return '<span class="badge b-unverified">Unverified</span>';
    return '<span class="badge b-neutral">' + esc(s || "—") + "</span>";
  }
  function badgeLevel(l) {
    if (!l) return "";
    return '<span class="badge b-' + String(l).toLowerCase() + '">' + esc(l) + "</span>";
  }
  function badgeType(t) {
    return '<span class="badge b-neutral">' + esc(t) + "</span>";
  }
  function has(obj, needle) {
    try { return JSON.stringify(obj).toLowerCase().indexOf(needle) >= 0; } catch (e) { return false; }
  }

  var TOTALS = {
    claims: D.claims.length, sources: D.sources.length, entities: D.entities.length,
    events: D.events.length, questions: D.questions.length
  };
  var UNIT = {
    claims: ["条主张", "claims"], sources: ["条来源", "sources"], entities: ["个实体", "entities"],
    events: ["个事件", "events"], questions: ["个问题", "questions"]
  };
  function cnt(tab, n) {
    return n + " / " + TOTALS[tab] + " " + L(UNIT[tab][0], UNIT[tab][1]);
  }

  var RENDERERS = {
    claims: function (q) {
      var list = D.claims.filter(function (c) { return !q || has(c, q); });
      return {
        count: cnt("claims", list.length),
        html: list.map(function (c) {
          var sup = (c.supports || []).map(function (s) {
            var t = s.url
              ? '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.source_id) + "</a>"
              : esc(s.source_id);
            return t + " " + esc(s.source_title || "");
          }).join("<br>");
          return '<div class="item"><div class="head">' +
            '<span class="id mono">' + esc(c.claim_id) + "</span>" +
            badgeStatus(c.verification_status) + badgeLevel(c.evidence_level) +
            (c.claim_type ? badgeType(c.claim_type) : "") +
            "</div>" +
            '<div class="body">' + esc(c.claim_text) + "</div>" +
            (sup ? '<div class="sup">' + L("证据: ", "Evidence: ") + sup + "</div>" : "") +
            (c.next_step ? '<div class="sup">' + L("待办: ", "Next: ") + esc(c.next_step) + "</div>" : "") +
            "</div>";
        }).join("")
      };
    },
    sources: function (q) {
      var list = D.sources.filter(function (s) { return !q || has(s, q); });
      return {
        count: cnt("sources", list.length),
        html: list.map(function (s) {
          return '<div class="item"><div class="head">' +
            '<span class="id mono">' + esc(s.source_id) + "</span>" +
            badgeLevel(s.evidence_level) +
            (s.source_type ? badgeType(s.source_type) : "") +
            "</div>" +
            '<div class="body"><strong>' + esc(s.title) + "</strong>" +
            (s.url ? '<div><a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.url) + "</a></div>" : "") +
            (s.content_summary ? '<div class="muted" style="margin-top:4px">' + esc(s.content_summary) + "</div>" : "") +
            "</div>" +
            '<div class="sup">' + esc(s.creator || "") + " · " + esc(s.language || "") +
            " · " + L("访问 ", "accessed ") + esc(s.access_date || "") + "</div>" +
            "</div>";
        }).join("")
      };
    },
    entities: function (q) {
      var list = D.entities.filter(function (e) { return !q || has(e, q); });
      return {
        count: cnt("entities", list.length),
        html: list.map(function (e) {
          var cls = (e.classes || []).map(function (c) {
            return '<span class="badge b-neutral">' + esc(c) + "</span>";
          }).join(" ");
          return '<div class="item"><div class="head">' +
            '<span class="id mono">' + esc(e.entity_id) + "</span>" + badgeType(e.entity_type) +
            " " + cls + "</div>" +
            '<div class="body">' + esc(e.preferred_name) +
            (e.description ? '<div class="muted">' + esc(e.description) + "</div>" : "") +
            "</div></div>";
        }).join("")
      };
    },
    events: function (q) {
      var list = D.events.filter(function (e) { return !q || has(e, q); });
      return {
        count: cnt("events", list.length),
        html: list.map(function (e) {
          var parts = (e.participants || []).map(function (p) {
            return '<span class="badge b-neutral">' + esc(p.role) + ": " + esc(p.name) + "</span>";
          }).join(" ");
          return '<div class="item"><div class="head">' +
            '<span class="id mono">' + esc(e.event_id) + "</span>" + badgeType(e.event_type) +
            " " + esc(e.event_period || "") + "</div>" +
            '<div class="body">' + esc(e.event_name) + "</div>" +
            '<div class="sup">' + parts + "</div></div>";
        }).join("")
      };
    },
    questions: function (q) {
      var list = D.questions.filter(function (x) { return !q || has(x, q); });
      return {
        count: cnt("questions", list.length),
        html: list.map(function (x) {
          return '<div class="item"><div class="head">' +
            '<span class="id mono">' + esc(x.question_id) + "</span>" +
            '<span class="badge b-neutral">' + esc(x.status || "open") + "</span></div>" +
            '<div class="body">' + esc(x.question_text) + "</div></div>";
        }).join("")
      };
    }
  };

  function render() {
    state.q = (qInput.value || "").trim().toLowerCase();
    var r = (RENDERERS[state.tab] || RENDERERS.claims)(state.q);
    countEl.textContent = r.count;
    root.innerHTML = r.html || '<div class="item muted">' + L("未找到匹配结果。", "No matches found.") + "</div>";
  }

  tabs.addEventListener("click", function (ev) {
    var btn = ev.target.closest ? ev.target.closest("button[data-tab]") : null;
    if (!btn) return;
    state.tab = btn.getAttribute("data-tab");
    Array.prototype.forEach.call(tabs.querySelectorAll("button"), function (b) {
      b.classList.toggle("active", b === btn);
    });
    render();
  });
  qInput.addEventListener("input", render);
  if (window.HPi18n && window.HPi18n.onChange) {
    window.HPi18n.onChange(function () { render(); });
  }
  render();
})();
