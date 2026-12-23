(function () {
  var doc = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce) doc.classList.add('js-anim');

  var WA_NUMBER = '919928946786';
  var EMAIL = 'marwartradingcompany@aol.com';

  // ---- mobile menu ----
  var header = document.getElementById('siteHeader');
  var toggle = document.getElementById('navToggle');
  if (toggle && header) {
    toggle.addEventListener('click', function () {
      var open = header.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && header.classList.contains('open')) {
        header.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', 'Open menu');
        toggle.focus();
      }
    });
  }

  // ---- header shadow once scrolled ----
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 40); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // ---- brand directory filter ----
  var chips = document.querySelectorAll('.bchip');
  if (chips.length) {
    var cards = document.querySelectorAll('.bcard');
    var count = document.getElementById('bcount');
    chips.forEach(function (ch) {
      ch.addEventListener('click', function () {
        chips.forEach(function (c) { c.classList.remove('active'); c.setAttribute('aria-pressed', 'false'); });
        ch.classList.add('active');
        ch.setAttribute('aria-pressed', 'true');
        var f = ch.getAttribute('data-filter'), shown = 0;
        cards.forEach(function (cd) {
          var on = f === 'all' || cd.getAttribute('data-cat') === f;
          cd.style.display = on ? '' : 'none';
          if (on) shown++;
        });
        if (count) count.textContent = 'Showing ' + shown + (shown === 1 ? ' brand' : ' brands');
      });
    });
  }

  // ---- enquiry form: composes a WhatsApp or email message, nothing is stored ----
  var form = document.getElementById('enquiryForm');
  if (form) {
    var via = 'wa';
    form.querySelectorAll('button[data-via]').forEach(function (b) {
      b.addEventListener('click', function () { via = b.getAttribute('data-via'); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ''; };
      var name = v('name'), msg = v('message');
      if (!name || !msg) {
        form.classList.add('invalid');
        (name ? form.elements.message : form.elements.name).focus();
        return;
      }
      form.classList.remove('invalid');
      var lines = ['Hello Marwar Trading Company, I am sending an enquiry from your website.', '', 'Name: ' + name];
      if (v('phone')) lines.push('Phone: ' + v('phone'));
      if (v('type')) lines.push('I am a: ' + v('type'));
      if (v('city')) lines.push('City: ' + v('city'));
      if (v('vehicle')) lines.push('Vehicle or part: ' + v('vehicle'));
      lines.push('', msg);
      var text = lines.join('\n');
      if (via === 'mail') {
        window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Parts enquiry from ' + name) + '&body=' + encodeURIComponent(text);
      } else {
        window.open('https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
      }
    });
  }

  // ---- map loads only when asked (no Google requests until then) ----
  var mapBtn = document.getElementById('mapload');
  if (mapBtn) {
    mapBtn.addEventListener('click', function () {
      var box = document.getElementById('mapbox');
      var f = document.createElement('iframe');
      f.src = box.getAttribute('data-src');
      f.title = 'Map showing the Marwar Trading Company store in Kabir Nagar, Jodhpur';
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      box.innerHTML = '';
      box.appendChild(f);
    });
  }

  if (reduce) return;

  // ---- reveal sections as they enter the viewport (once) ----
  if ('IntersectionObserver' in window) {
    var targets = document.querySelectorAll('main > section:not(.hero), .trustbar, .site-footer .foot-grid');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    targets.forEach(function (el) { el.classList.add('reveal'); io.observe(el); });
  }
})();
