/* 256 Mathematical Wonders — site behaviour.
   Loaded synchronously in <head> so the reader's theme and highlight are
   applied before the first paint: a dark-theme reader never sees a flash of
   cream. The only state kept is a hue and a theme name, both in localStorage.
   The highlight starts at the author's #AC43D9 (hue 282) and re-rolls on
   request. Every shade is solved for WCAG AA contrast against the paper it
   will sit on, so a random hue can never produce an unreadable link. */
(function () {
  "use strict";

  var root = document.documentElement;
  var THEME_KEY = "mw-theme";
  var ACCENT_KEY = "mw-accent-hue";
  var SEED_HUE = 282;            /* #AC43D9 in HSL: 282°, 66.4%, 55.7% */
  var SATURATION = 0.664;
  var PAPER = [251, 248, 242];   /* --paper, light theme */
  var DARK_GROUND = [20, 22, 26];/* --paper, dark theme */
  var MIN_CONTRAST = 4.6;        /* AA asks 4.5; the margin absorbs rounding */

  function store(key, value) {
    try { localStorage.setItem(key, value); } catch (e) { /* private mode */ }
  }
  function recall(key) {
    try { return localStorage.getItem(key); } catch (e) { return null; }
  }

  function channel(c) {
    c = c / 255;
    return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
  }
  function luminance(rgb) {
    return 0.2126 * channel(rgb[0]) + 0.7152 * channel(rgb[1]) + 0.0722 * channel(rgb[2]);
  }
  function contrast(a, b) {
    var la = luminance(a), lb = luminance(b);
    return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
  }

  function hue2rgb(p, q, t) {
    if (t < 0) t += 1;
    if (t > 1) t -= 1;
    if (t < 1 / 6) return p + (q - p) * 6 * t;
    if (t < 1 / 2) return q;
    if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
    return p;
  }
  function hsl(hue, sat, light) {
    var h = ((hue % 360) + 360) % 360 / 360;
    var q = light < 0.5 ? light * (1 + sat) : light + sat - light * sat;
    var p = 2 * light - q;
    return [
      Math.round(hue2rgb(p, q, h + 1 / 3) * 255),
      Math.round(hue2rgb(p, q, h) * 255),
      Math.round(hue2rgb(p, q, h - 1 / 3) * 255)
    ];
  }
  function hex(rgb) {
    return "#" + rgb.map(function (v) {
      var s = v.toString(16);
      return s.length === 1 ? "0" + s : s;
    }).join("");
  }

  /* The lightest legible shade (light theme) or the darkest legible shade
     (dark theme) at this hue and saturation; on light paper the accessible
     set is the darker shades, on the dark ground the lighter ones. */
  function shade(hue, onDark) {
    var lo = 0.05, hi = 0.95, i, mid;
    if (onDark) {
      /* contrast rises with lightness: find the first lightness that clears */
      for (i = 0; i < 22; i++) {
        mid = (lo + hi) / 2;
        if (contrast(hsl(hue, SATURATION, mid), DARK_GROUND) >= MIN_CONTRAST) hi = mid;
        else lo = mid;
      }
      return hex(hsl(hue, SATURATION, Math.min(0.9, hi + 0.012)));
    }
    /* contrast falls with lightness: find the last lightness that clears */
    for (i = 0; i < 22; i++) {
      mid = (lo + hi) / 2;
      if (contrast(hsl(hue, SATURATION, mid), PAPER) >= MIN_CONTRAST) lo = mid;
      else hi = mid;
    }
    return hex(hsl(hue, SATURATION, Math.max(0.12, lo - 0.012)));
  }

  function systemDark() {
    return !!(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
  }
  function savedTheme() {
    var t = recall(THEME_KEY);
    return t === "dark" || t === "light" ? t : null;
  }
  function effectiveDark() {
    var t = savedTheme();
    if (t) return t === "dark";
    return systemDark();
  }
  function activeHue() {
    var n = parseInt(recall(ACCENT_KEY), 10);
    if (isNaN(n)) return SEED_HUE;
    return ((n % 360) + 360) % 360;
  }

  function paint() {
    var t = savedTheme();
    if (t) root.dataset.theme = t;
    else root.removeAttribute("data-theme");
    root.style.setProperty("--accent", shade(activeHue(), effectiveDark()));
  }

  function setTheme(theme) {
    store(THEME_KEY, theme);
    paint();
  }

  function shuffle() {
    var next = Math.floor(Math.random() * 360);
    if (Math.abs(next - activeHue()) < 25) next = (next + 137) % 360;
    store(ACCENT_KEY, String(next));
    paint();
  }

  paint();

  if (window.matchMedia) {
    var media = window.matchMedia("(prefers-color-scheme: dark)");
    var onChange = function () { if (!savedTheme()) paint(); };
    if (media.addEventListener) media.addEventListener("change", onChange);
    else if (media.addListener) media.addListener(onChange);
  }

  function wire() {
    var themeButton = document.getElementById("theme-toggle");
    if (themeButton) {
      themeButton.addEventListener("click", function () {
        setTheme(effectiveDark() ? "light" : "dark");
      });
    }
    var accentButton = document.getElementById("accent-toggle");
    if (accentButton) accentButton.addEventListener("click", shuffle);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", wire);
  } else {
    wire();
  }

  /* Exposed for inspection in the console: the same solver the page uses. */
  window.MWAccent = { shade: shade, contrast: contrast, seed: SEED_HUE };
}());
