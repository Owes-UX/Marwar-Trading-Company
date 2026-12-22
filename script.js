(function () {
  var doc = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Flag that JS-driven animation is on, so no-JS visitors never get hidden content.
  if (!reduce) doc.classList.add('js-anim');

  // Mobile menu toggle
  var header = document.getElementById('siteHeader');
  var toggle = document.getElementById('navToggle');
  if (toggle && header) {
    toggle.addEventListener('click', function () {
      var open = header.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }

  // Header gains a shadow once the page is scrolled
  if (header) {
    var onScroll = function () {
      header.classList.toggle('scrolled', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  if (reduce) return;

  // Reveal sections as they enter the viewport (once)
  if ('IntersectionObserver' in window) {
    var targets = document.querySelectorAll('main > section:not(.hero), .site-footer .foot-grid');
    if (targets.length) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add('in');
            io.unobserve(e.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      targets.forEach(function (el) {
        el.classList.add('reveal');
        io.observe(el);
      });
    }
  }
})();
