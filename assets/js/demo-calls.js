// Home page example calls: tabs plus a replayed call transcript.
// The full transcripts are plain HTML, so without JS (or with reduced
// motion) visitors still see every message and every completed step.
(function () {
  var section = document.getElementById("example-calls");
  if (!section) return;

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var tabs = Array.prototype.slice.call(section.querySelectorAll(".demo-tab"));
  var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
  var BARS = 40;
  var run = 0; // bumps on every restart so stale timers stop
  var started = false;

  panels.forEach(function (panel) {
    var wave = panel.querySelector(".call-wave");
    for (var i = 0; i < BARS; i++) {
      var s = document.createElement("span");
      var mid = 1 - Math.abs(i - BARS / 2) / (BARS / 2);
      var max = 0.25 + mid * 0.55 + Math.random() * 0.2;
      s.style.setProperty("--max", max.toFixed(2));
      s.style.setProperty("--min", (max * 0.18).toFixed(2));
      s.style.setProperty("--dur", (0.6 + Math.random() * 0.9).toFixed(2) + "s");
      s.style.setProperty("--delay", (-Math.random()).toFixed(2) + "s");
      wave.appendChild(s);
    }
    panel.querySelectorAll(".msg").forEach(function (m) { m.dataset.text = m.textContent; });
    panel.querySelector(".demo-replay").addEventListener("click", function () { play(panel); });
  });

  function showAll(panel) {
    var card = panel.querySelector(".call-card");
    card.classList.remove("is-live", "is-ringing", "speaking-agent", "speaking-caller");
    panel.querySelectorAll(".msg").forEach(function (m) {
      m.classList.remove("pending", "typing");
      m.textContent = m.dataset.text;
    });
    panel.querySelectorAll(".outcome-list li").forEach(function (li) { li.classList.add("done"); });
    panel.querySelector(".call-status-text").textContent = "Call ended";
    panel.querySelector(".call-foot-state").textContent = "complete";
  }

  function fmt(sec) {
    var m = Math.floor(sec / 60), s = sec % 60;
    return (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
  }

  function play(panel) {
    if (reduceMotion) { showAll(panel); return; }
    var id = ++run;
    var card = panel.querySelector(".call-card");
    var list = panel.querySelector(".call-transcript");
    var msgs = Array.prototype.slice.call(panel.querySelectorAll(".msg"));
    var steps = panel.querySelectorAll(".outcome-list li");
    var statusText = panel.querySelector(".call-status-text");
    var footState = panel.querySelector(".call-foot-state");
    var seconds = 0, clock = null;

    msgs.forEach(function (m) { m.classList.add("pending"); m.classList.remove("typing"); m.textContent = m.dataset.text; });
    steps.forEach(function (li) { li.classList.remove("done"); });
    card.classList.remove("is-live", "speaking-agent", "speaking-caller");
    card.classList.add("is-ringing");
    statusText.textContent = "Ringing";
    footState.textContent = "live";
    list.scrollTop = 0;

    function alive() { return id === run; }
    function wait(ms, fn) { setTimeout(function () { if (alive()) fn(); }, ms); }
    function scroll() { list.scrollTo({ top: list.scrollHeight, behavior: "smooth" }); }
    function tick(m) {
      (m.dataset.done || "").split(",").forEach(function (n) {
        var li = panel.querySelector('.outcome-list li[data-step="' + n.trim() + '"]');
        if (li) li.classList.add("done");
      });
    }

    function next(i) {
      if (i >= msgs.length) {
        card.classList.remove("speaking-agent", "speaking-caller", "is-live");
        clearInterval(clock);
        statusText.textContent = "Call ended · " + fmt(seconds);
        footState.textContent = "complete";
        return;
      }
      var m = msgs[i], text = m.dataset.text, isAgent = m.classList.contains("agent");
      card.classList.toggle("speaking-agent", isAgent);
      card.classList.toggle("speaking-caller", !isAgent);
      m.textContent = "";
      m.classList.remove("pending");
      m.classList.add("typing");
      var pos = 0, step = isAgent ? 2 : 3;
      (function type() {
        if (!alive()) return;
        pos = Math.min(text.length, pos + step);
        m.textContent = text.slice(0, pos);
        scroll();
        if (pos < text.length) { setTimeout(type, 40); return; }
        m.classList.remove("typing");
        tick(m);
        card.classList.remove("speaking-agent", "speaking-caller");
        wait(isAgent ? 900 : 700, function () { next(i + 1); });
      })();
    }

    wait(1300, function () {
      card.classList.remove("is-ringing");
      card.classList.add("is-live");
      statusText.textContent = "Live · 00:00";
      clock = setInterval(function () {
        if (!alive()) { clearInterval(clock); return; }
        seconds++;
        if (card.classList.contains("is-live")) statusText.textContent = "Live · " + fmt(seconds);
      }, 1000);
      next(0);
    });
  }

  function select(tab, focus) {
    tabs.forEach(function (t, i) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      panels[i].hidden = !on;
    });
    if (focus) tab.focus();
    var panel = panels[tabs.indexOf(tab)];
    if (started) play(panel); else showAll(panel);
  }

  tabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () { started = true; select(tab); });
    tab.addEventListener("keydown", function (e) {
      var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!d) return;
      e.preventDefault();
      started = true;
      select(tabs[(i + d + tabs.length) % tabs.length], true);
    });
  });

  // Start the first call when the demo scrolls into view.
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      started = true;
      var current = tabs.filter(function (t) { return t.getAttribute("aria-selected") === "true"; })[0];
      play(panels[tabs.indexOf(current)]);
    }, { threshold: 0.35 });
    io.observe(panels[0].parentNode.querySelector(".demo-tabs"));
  } else {
    started = true;
    panels.forEach(showAll);
  }
})();
