/* Past & Pieces · bilingual switch (zh / en), persisted in localStorage ("hp_lang") */
(function () {
  "use strict";
  var KEY = "hp_lang";
  var lang = "zh";
  try {
    var s = localStorage.getItem(KEY);
    if (s === "en" || s === "zh") lang = s;
  } catch (e) { /* localStorage unavailable */ }
  var listeners = [];

  function apply() {
    document.documentElement.classList.toggle("lang-en", lang === "en");
    document.documentElement.lang = lang === "en" ? "en" : "zh-CN";
    var els = document.querySelectorAll("[data-i18n-zh]");
    Array.prototype.forEach.call(els, function (el) {
      var v = el.getAttribute(lang === "en" ? "data-i18n-en" : "data-i18n-zh");
      if (v !== null) el.textContent = v;
    });
    var phs = document.querySelectorAll("[data-ph-zh]");
    Array.prototype.forEach.call(phs, function (el) {
      var v = el.getAttribute(lang === "en" ? "data-ph-en" : "data-ph-zh");
      if (v !== null) el.setAttribute("placeholder", v);
    });
    var tzh = document.documentElement.getAttribute("data-title-zh");
    var ten = document.documentElement.getAttribute("data-title-en");
    if (tzh && ten) document.title = (lang === "en" ? ten : tzh) + " · Past & Pieces";
    var btns = document.querySelectorAll("#lang-switch button");
    Array.prototype.forEach.call(btns, function (b) {
      b.classList.toggle("active", b.getAttribute("data-lang") === lang);
    });
  }

  function set(l) {
    if (l !== "en" && l !== "zh") return;
    lang = l;
    try { localStorage.setItem(KEY, l); } catch (e) { /* ignore */ }
    apply();
    listeners.forEach(function (fn) { try { fn(lang); } catch (e) { /* ignore */ } });
  }

  function bind() {
    var sw = document.getElementById("lang-switch");
    if (sw) {
      sw.addEventListener("click", function (ev) {
        var b = ev.target.closest ? ev.target.closest("button[data-lang]") : null;
        if (b) set(b.getAttribute("data-lang"));
      });
    }
    apply();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }

  window.HPi18n = {
    lang: function () { return lang; },
    set: set,
    onChange: function (fn) { listeners.push(fn); }
  };
})();
