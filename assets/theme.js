/* Theme + mobile menu. Loaded in <head> (no defer) so the theme applies before first paint. */
// The old workers.dev address moves visitors to miyeetechlabs.com, same page.
// miyee-switcher.js is still served there for the apps that load it.
if (location.hostname === "miyeetechlabs.miyee-india.workers.dev") {
  location.replace("https://miyeetechlabs.com" + location.pathname + location.search + location.hash);
}
(function () {
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem("theme");
    if (saved === "light" || saved === "dark") root.setAttribute("data-theme", saved);
  } catch (e) {}

  function current() {
    var t = root.getAttribute("data-theme");
    if (t) return t;
    return window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  document.addEventListener("DOMContentLoaded", function () {
    var tbtn = document.getElementById("theme-toggle");
    if (tbtn) {
      var sync = function () {
        var light = current() === "light";
        tbtn.textContent = light ? "☾" : "☀";
        tbtn.setAttribute("aria-label", light ? "Switch to dark mode" : "Switch to light mode");
      };
      sync();
      tbtn.addEventListener("click", function () {
        var next = current() === "light" ? "dark" : "light";
        root.setAttribute("data-theme", next);
        try { localStorage.setItem("theme", next); } catch (e) {}
        sync();
      });
    }

    var mbtn = document.getElementById("menu-toggle");
    var links = document.getElementById("nav-links");
    if (mbtn && links) {
      var close = function () { links.classList.remove("open"); mbtn.setAttribute("aria-expanded", "false"); };
      mbtn.addEventListener("click", function () {
        var open = links.classList.toggle("open");
        mbtn.setAttribute("aria-expanded", open ? "true" : "false");
      });
      // Close the phone menu after choosing a link, on Escape, or on a tap outside it.
      links.addEventListener("click", function (e) { if (e.target.closest("a")) close(); });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && links.classList.contains("open")) { close(); mbtn.focus(); }
      });
      document.addEventListener("click", function (e) {
        if (links.classList.contains("open") && !links.contains(e.target) && !mbtn.contains(e.target)) close();
      });
    }

    // Soft header shadow once the page scrolls, and a back-to-top button on long pages.
    var nav = document.querySelector(".site-nav");
    var top = document.createElement("button");
    top.type = "button"; top.className = "to-top"; top.setAttribute("aria-label", "Back to top"); top.textContent = "↑";
    top.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
    document.body.appendChild(top);
    var onScroll = function () {
      if (nav) nav.classList.toggle("scrolled", window.scrollY > 8);
      top.classList.toggle("show", window.scrollY > 600);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    // Cards and section headings fade in as they scroll into view (skipped for reduced motion).
    var calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if ("IntersectionObserver" in window && !calm) {
      var items = document.querySelectorAll(".section .card, .section .panel, .section .section-head");
      if (items.length) {
        root.classList.add("reveal-on");
        var io = new IntersectionObserver(function (entries) {
          entries.forEach(function (e) {
            if (!e.isIntersecting) return;
            var el = e.target;
            io.unobserve(el);
            el.classList.add("in");
            // Hand control back to the normal hover styles once the fade has played.
            setTimeout(function () { el.classList.remove("reveal", "in"); }, 600);
          });
        }, { rootMargin: "0px 0px -40px 0px", threshold: 0.05 });
        items.forEach(function (el) { el.classList.add("reveal"); io.observe(el); });
      }
    }
  });
})();
