// Theme bootstrap — runs in <head> before paint to avoid a flash of the wrong theme.
// Preference order: saved choice > system preference > light.
(function () {
  "use strict";
  var root = document.documentElement;
  var stored = null;
  try { stored = localStorage.getItem("rr-theme"); } catch (e) { /* private mode */ }
  var systemDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  var theme = stored || (systemDark ? "dark" : "light");
  root.setAttribute("data-theme", theme);

  function syncButton() {
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    syncButton();
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.addEventListener("click", function () {
        theme = theme === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", theme);
        try { localStorage.setItem("rr-theme", theme); } catch (e) { /* ignore */ }
        syncButton();
      });
    }
    // Follow the OS when the visitor hasn't made an explicit choice
    if (window.matchMedia) {
      var mq = window.matchMedia("(prefers-color-scheme: dark)");
      var onChange = function (e) {
        var saved = null;
        try { saved = localStorage.getItem("rr-theme"); } catch (err) { /* ignore */ }
        if (!saved) {
          theme = e.matches ? "dark" : "light";
          root.setAttribute("data-theme", theme);
          syncButton();
        }
      };
      if (mq.addEventListener) mq.addEventListener("change", onChange);
    }
  });
})();