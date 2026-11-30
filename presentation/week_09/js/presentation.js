/* Vetology Week 9 — presentation controller (no dependencies, works offline).
   Keys: → / Space / PageDown = next · ← / PageUp = previous · Home / End
         F = full screen · N = presenter notes · T = start/reset timer · Esc = close figure
   URL hash #1…#7 opens a specific slide. */
(function () {
  "use strict";

  var BASE_W = 1600, BASE_H = 900, BAR_H = 64, MARGIN = 24;
  var TARGET_SECONDS = 300, HARD_LIMIT = 360;

  var stage = document.getElementById("stage");
  var slides = Array.prototype.slice.call(document.querySelectorAll(".slide"));
  var counter = document.getElementById("counter");
  var progress = document.getElementById("progress");
  var titleNow = document.getElementById("title-now");
  var dots = document.getElementById("dots");
  var notes = document.getElementById("notes");
  var notesBtn = document.getElementById("notes-btn");
  var notesBody = document.getElementById("notes-body");
  var budget = document.getElementById("budget");
  var timerEl = document.getElementById("timer");
  var lightbox = document.getElementById("lightbox");
  var lightboxImg = document.getElementById("lightbox-img");
  var lightboxCap = document.getElementById("lightbox-cap");
  var current = 0;

  function fmt(n) { return n.toLocaleString("en-US"); }
  function pad(n) { return String(n).padStart(2, "0"); }
  function mmss(s) { return pad(Math.floor(s / 60)) + ":" + pad(Math.floor(s % 60)); }

  /* ---------- build confusion matrices from data attributes (single source of numbers) ---------- */
  var dsNames = ["Canine Thorax", "Feline Thorax", "Canine Abdomen"];
  document.querySelectorAll(".cm-row").forEach(function (row) {
    var refName = row.querySelector(".row-h b").textContent;
    row.querySelectorAll(".cm").forEach(function (cm, i) {
      var d = cm.dataset;
      var sens = parseFloat(d.sens), spec = parseFloat(d.spec);
      cm.setAttribute("data-ds", dsNames[i] + " · " + refName);
      cm.setAttribute("role", "img");
      cm.setAttribute("aria-label", dsNames[i] + ", " + refName + ": TP " + d.tp + ", FN " + d.fn + ", FP " + d.fp +
        ", TN " + d.tn + "; sensitivity " + d.sens + "%, specificity " + d.spec + "%");
      cm.innerHTML =
        '<div class="cm-grid">' +
          '<div class="cell tp"><i>TP</i><b>' + fmt(+d.tp) + '</b></div>' +
          '<div class="cell fn"><i>FN</i><b>' + fmt(+d.fn) + '</b></div>' +
          '<div class="cell fp"><i>FP</i><b>' + fmt(+d.fp) + '</b></div>' +
          '<div class="cell tn"><i>TN</i><b>' + fmt(+d.tn) + '</b></div>' +
        '</div>' +
        '<div class="cm-metrics">' +
          '<div class="metric sens' + (sens < 30 ? ' low' : '') + '">Sensitivity<b>' + d.sens + '%</b><span class="meter"><i style="width:' + sens + '%"></i></span></div>' +
          '<div class="metric spec">Specificity<b>' + d.spec + '%</b><span class="meter"><i style="width:' + spec + '%"></i></span></div>' +
        '</div>';
    });
  });

  /* ---------- FN vs FP bars (one shared scale) ---------- */
  var barRows = Array.prototype.slice.call(document.querySelectorAll(".bar-row"));
  var maxTotal = Math.max.apply(null, barRows.map(function (r) { return +r.dataset.fn + +r.dataset.fp; }));
  barRows.forEach(function (r) {
    var fn = +r.dataset.fn, fp = +r.dataset.fp;
    var track = document.createElement("div");
    track.className = "bar-track";
    track.innerHTML =
      '<div class="hbar fn" style="width:' + (fn / maxTotal * 78) + '%">FN ' + fmt(fn) + '</div>' +
      '<div class="hbar fp" style="width:' + Math.max(fp / maxTotal * 78, 0.6) + '%"></div>' +
      '<span class="bar-fp-label">FP ' + fmt(fp) + '</span>';
    r.appendChild(track);
  });

  /* ---------- timing budget per slide (from data-time, seconds) ---------- */
  var times = slides.map(function (s) { return +s.dataset.time || 0; });
  function cumulative(i) { var t = 0; for (var j = 0; j <= i; j++) t += times[j]; return t; }

  /* ---------- navigation ---------- */
  slides.forEach(function (s, i) {
    var b = document.createElement("button");
    b.type = "button";
    b.setAttribute("aria-label", "Go to slide " + (i + 1) + ": " + (s.dataset.title || ""));
    b.addEventListener("click", function () { show(i); });
    dots.appendChild(b);
  });

  function show(i, fromHash) {
    current = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach(function (s, j) {
      s.classList.toggle("active", j === current);
      s.classList.toggle("before", j < current);
      s.setAttribute("aria-hidden", j === current ? "false" : "true");
    });
    Array.prototype.forEach.call(dots.children, function (b, j) {
      b.classList.toggle("active", j === current);
      b.setAttribute("aria-current", j === current ? "step" : "false");
    });
    counter.textContent = pad(current + 1) + " / " + pad(slides.length);
    progress.style.width = ((current + 1) / slides.length * 100) + "%";
    titleNow.textContent = slides[current].dataset.title || "";
    var n = slides[current].querySelector(".speaker");
    notesBody.innerHTML = n ? n.innerHTML : "";
    budget.textContent = "Slide " + (current + 1) + ": " + mmss(times[current]) +
      " · end by " + mmss(cumulative(current)) + " · hard stop 06:00";
    if (!fromHash && location.hash !== "#" + (current + 1)) history.replaceState(null, "", "#" + (current + 1));
    if (timerStart === null && current > 0) startTimer();
  }

  function fit() {
    if (window.innerWidth <= 900) { stage.style.transform = "none"; return; }
    var scale = Math.min((window.innerWidth - MARGIN * 2) / BASE_W, (window.innerHeight - BAR_H - MARGIN * 2) / BASE_H);
    stage.style.transform = "translate(-50%, -50%) scale(" + scale + ")";
  }

  function toggleFullscreen() {
    var d = document, el = d.documentElement;
    if (!d.fullscreenElement && !d.webkitFullscreenElement) {
      (el.requestFullscreen || el.webkitRequestFullscreen || function () {}).call(el);
    } else {
      (d.exitFullscreen || d.webkitExitFullscreen || function () {}).call(d);
    }
  }

  function toggleNotes() {
    var open = notes.classList.toggle("open");
    notesBtn.setAttribute("aria-pressed", open ? "true" : "false");
  }

  /* ---------- timer (starts automatically on first advance, or with T) ---------- */
  var timerStart = null, timerId = null;
  function tick() {
    var s = timerStart === null ? 0 : (Date.now() - timerStart) / 1000;
    timerEl.textContent = mmss(s);
    timerEl.classList.toggle("warn", s >= TARGET_SECONDS && s < HARD_LIMIT);
    timerEl.classList.toggle("over", s >= HARD_LIMIT);
  }
  function startTimer() {
    timerStart = Date.now();
    if (timerId) clearInterval(timerId);
    timerId = setInterval(tick, 500);
    tick();
  }
  function resetTimer() { startTimer(); }

  /* ---------- figure lightbox ---------- */
  var lastFocus = null;
  function openFigure(src, cap) {
    lastFocus = document.activeElement;
    lightboxImg.src = src;
    lightboxImg.alt = cap;
    lightboxCap.textContent = cap + " (non-blinded original, unchanged)";
    lightbox.hidden = false;
    document.getElementById("lightbox-close").focus();
  }
  function closeFigure() {
    lightbox.hidden = true;
    if (lastFocus) lastFocus.focus();
  }
  document.querySelectorAll(".fig-btn").forEach(function (b) {
    b.addEventListener("click", function () { openFigure(b.dataset.fig, b.dataset.cap); });
  });
  document.getElementById("lightbox-close").addEventListener("click", closeFigure);
  lightbox.addEventListener("click", function (e) { if (e.target === lightbox) closeFigure(); });

  /* ---------- keyboard ---------- */
  document.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var k = e.key;
    if (!lightbox.hidden) {
      if (k === "Escape" || k === "Esc") { e.preventDefault(); closeFigure(); }
      return;
    }
    if (k === "ArrowRight" || k === " " || k === "Spacebar" || k === "PageDown") { e.preventDefault(); show(current + 1); }
    else if (k === "ArrowLeft" || k === "PageUp") { e.preventDefault(); show(current - 1); }
    else if (k === "Home") { e.preventDefault(); show(0); }
    else if (k === "End") { e.preventDefault(); show(slides.length - 1); }
    else if (k === "f" || k === "F") { e.preventDefault(); toggleFullscreen(); }
    else if (k === "n" || k === "N") { e.preventDefault(); toggleNotes(); }
    else if (k === "t" || k === "T") { e.preventDefault(); resetTimer(); }
  });

  document.getElementById("prev").addEventListener("click", function () { show(current - 1); });
  document.getElementById("next").addEventListener("click", function () { show(current + 1); });
  document.getElementById("fs").addEventListener("click", toggleFullscreen);
  notesBtn.addEventListener("click", toggleNotes);
  notesBtn.setAttribute("aria-pressed", "false");

  /* ---------- touch swipe ---------- */
  var x0 = null;
  document.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  document.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 60) show(current + (dx < 0 ? 1 : -1));
    x0 = null;
  }, { passive: true });

  window.addEventListener("resize", fit);
  window.addEventListener("hashchange", function () {
    var n = parseInt(location.hash.slice(1), 10);
    if (!isNaN(n)) show(n - 1, true);
  });

  fit();
  tick();
  var start = parseInt(location.hash.slice(1), 10);
  show(isNaN(start) ? 0 : start - 1, true);
})();
