/* Adonai Ceramic Coating Grays: menu, quote links (personal quote page), paint check, area headline, GA4 key events.
   Events (playbook #118): quote_click, whatsapp_click, phone_click, paint_check. */
(function () {
  var WA = '447979152568';

  function track(name, params) {
    try {
      params = params || {};
      params.page = location.pathname;
      if (typeof window.gtag === 'function') window.gtag('event', name, params);
      (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: name }, params));
    } catch (e) {}
  }

  // Header shadow once the page scrolls
  var head = document.querySelector('header.site');
  if (head) {
    var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.querySelector('nav.main');
  if (btn && nav) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Quote links: tell the quote page which page (and area) the customer came from
  var area = '';
  try {
    var q = new URLSearchParams(location.search).get('area');
    if (q) area = q.replace(/[^A-Za-z \-']/g, '').trim().slice(0, 30);
  } catch (e) {}
  document.querySelectorAll('a[data-quote]').forEach(function (a) {
    try {
      var u = new URL(a.href);
      u.searchParams.set('src', 'website:' + location.pathname + (area ? ' (' + area + ')' : ''));
      a.href = u.toString();
    } catch (e) {}
  });

  // Click tracking
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('tel:') === 0) track('phone_click', { link_url: h });
    else if (h.indexOf('wa.me') > -1) track('whatsapp_click', { link_url: h });
    else if (a.hasAttribute('data-quote') || h.indexOf('/instant-quote/') > -1) track('quote_click', { link_url: h });
  });

  // Dynamic area line (playbook #62): ?area=Tilbury personalises the sub-headline. H1 stays fixed for SEO.
  if (area) {
    area = area.replace(/\b\w/g, function (c) { return c.toUpperCase(); });
    document.querySelectorAll('[data-area-line]').forEach(function (el) { el.textContent = 'Ceramic coating for drivers in ' + area + ' · studio in Grays'; el.hidden = false; });
  }

  // Paint check (playbook #31: dwell-time tool)
  document.querySelectorAll('.paintcheck').forEach(function (box) {
    var out = box.querySelector('.pc-out'), wa = box.querySelector('.pc-wa');
    function rec() {
      var on = Array.prototype.map.call(box.querySelectorAll('input:checked'), function (c) { return c.value; });
      var msg;
      if (!on.length) msg = 'Tick anything above to see a recommendation.';
      else if (on.indexOf('deep') > -1) msg = 'Deep scratches or chips may need paint repair before polishing. Send Fabio photos first; he will tell you honestly what polishing can and can’t fix, then quote correction + coating for the rest.';
      else if (on.indexOf('swirls') > -1 || on.indexOf('light') > -1 || on.indexOf('dull') > -1 || on.indexOf('etch') > -1)
        msg = on.length >= 3 ? 'Recommendation: 2-stage paint correction + 3-year protection (around £800), or correction + 5-year ceramic coating (£1,100–£1,200).' : 'Recommendation: paint enhancement (1-stage correction + 1-year protection, £300), or upgrade to a 3-year ceramic coating (£700–£1,000).';
      else if (on.indexOf('new') > -1) msg = 'Recommendation: new car ceramic coating. Light prep, then a 3-year (£700–£1,000) or 5-year (£1,100–£1,200) coating.';
      else msg = 'Recommendation: decontamination (iron remover + clay bar) and a paint enhancement with protection (£300).';
      out.innerHTML = '<strong>' + msg.replace(/</g, '&lt;') + '</strong>';
      if (wa) wa.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent('Hi Fabio, I did the paint check on your website. I ticked: ' + on.join(', ') + '. ' + msg);
      track('paint_check', { ticked: on.length });
    }
    box.addEventListener('change', rec);
    var pr = box.querySelector('.pc-print');
    if (pr) pr.addEventListener('click', function () { document.body.classList.add('print-check'); window.print(); setTimeout(function () { document.body.classList.remove('print-check'); }, 500); });
  });
})();
