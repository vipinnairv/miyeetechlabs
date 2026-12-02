/* Count up the plain numbers in a stat strip (for example "20+" or "45") once they scroll into view.
   Text values and reduced-motion visitors are left as they are. */
(function () {
  if (!("IntersectionObserver" in window)) return;
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var nodes = [].filter.call(document.querySelectorAll(".stat-grid:not(.spec) b"), function (b) {
    return /^\d+\+?$/.test(b.textContent.trim());
  });
  if (!nodes.length) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      var el = e.target, txt = el.textContent.trim(), plus = txt.slice(-1) === "+", end = parseInt(txt, 10);
      var start = performance.now(), dur = 900;
      el.textContent = "0" + (plus ? "+" : "");
      (function tick(now) {
        var t = Math.min(1, (now - start) / dur), eased = 1 - Math.pow(1 - t, 3);
        el.textContent = Math.round(end * eased) + (plus ? "+" : "");
        if (t < 1) requestAnimationFrame(tick);
      })(start);
    });
  }, { threshold: 0.4 });
  nodes.forEach(function (n) { io.observe(n); });
})();
