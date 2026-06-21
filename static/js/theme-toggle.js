/**
 * Day / Night theme toggle.
 * Pairs with the [data-theme] CSS variable overrides in main.css.
 *
 * - Reads any saved choice from localStorage, falling back to the
 *   OS-level prefers-color-scheme setting.
 * - The actual <html data-theme="..."> attribute is set as early as
 *   possible by a small inline script in the document <head>, so the
 *   page never flashes the wrong theme on load. This file only wires
 *   up the button and keeps things in sync afterwards.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "theme";
  var root = document.documentElement;

  function getStoredTheme() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function storeTheme(theme) {
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch (e) {
      /* localStorage unavailable (private mode, etc.) — theme just won't persist */
    }
  }

  function currentTheme() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }

  function applyTheme(theme, button) {
    root.setAttribute("data-theme", theme);
    storeTheme(theme);
    if (button) {
      button.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      button.setAttribute(
        "aria-label",
        theme === "dark" ? "Switch to day mode" : "Switch to night mode"
      );
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    var button = document.getElementById("theme-toggle");
    if (!button) return;

    // Sync the button's a11y state with whatever theme is already active.
    applyTheme(currentTheme(), button);

    button.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      applyTheme(next, button);
    });

    // If the user hasn't explicitly chosen a theme on this device,
    // keep following the OS setting live.
    if (!getStoredTheme() && window.matchMedia) {
      window
        .matchMedia("(prefers-color-scheme: dark)")
        .addEventListener("change", function (event) {
          if (getStoredTheme()) return; // an explicit choice now exists, stop following
          applyTheme(event.matches ? "dark" : "light", button);
        });
    }
  });
})();