/* Adonai Ceramic Coating Grays: menu, quote estimator (→ WhatsApp), paint check, area headline, GA4 key events.
   Events (playbook #118): quote_click, quote_step1, form_lead, whatsapp_click, phone_click, paint_check. */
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

  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.querySelector('nav.main');
  if (btn && nav) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Click tracking
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('tel:') === 0) track('phone_click', { link_url: h });
    else if (h.indexOf('wa.me') > -1) track('whatsapp_click', { link_url: h });
    else if (h.indexOf('#quote') > -1 || h.indexOf('/instant-quote/') > -1) track('quote_click', { link_url: h });
  });

  // Dynamic area line (playbook #62): ?area=Tilbury personalises the sub-headline and the form. H1 stays fixed for SEO.
  try {
    var q = new URLSearchParams(location.search).get('area');
    if (q) {
      var area = q.replace(/[^A-Za-z \-']/g, '').trim().slice(0, 30);
      if (area) {
        area = area.replace(/\b\w/g, function (c) { return c.toUpperCase(); });
        document.querySelectorAll('[data-area-line]').forEach(function (el) { el.textContent = 'Ceramic coating for drivers in ' + area + ' · studio in Grays'; el.hidden = false; });
        document.querySelectorAll('[data-area-input]').forEach(function (el) { if (!el.value) el.value = area; });
      }
    }
  } catch (e) {}

  function radio(form, name) { var r = form.querySelector('input[name=' + name + ']:checked'); return r ? r.value : ''; }

  // Quote estimator
  document.querySelectorAll('form.quote').forEach(function (form) {
    var service = form.querySelector('[name=service]');
    var ests = form.querySelectorAll('.estimate');
    var paintOnly = form.querySelector('.paint-only');
    var started = false;

    function estimateText() {
      var opt = service.options[service.selectedIndex];
      if (!opt || !opt.value) return 'Pick a service to see the usual price range.';
      var range = opt.getAttribute('data-range');
      var paint = opt.getAttribute('data-paint') === '1';
      var size = radio(form, 'size'), cond = radio(form, 'condition');
      var txt = range ? 'Usual price: ' + range + '.' : 'Fabio will advise the right option.';
      if (paint && range && range.indexOf('–') > -1) {
        var score = (size.indexOf('SUV') > -1 ? 2 : size.indexOf('Small') > -1 ? 0 : 1) + (cond.indexOf('Heavy') > -1 ? 2 : cond.indexOf('Good') > -1 ? 0 : 1);
        txt += score <= 1 ? ' Your answers point to the lower end.' : score >= 3 ? ' Your answers point to the upper end.' : ' Your answers point to the middle of the range.';
      }
      var adds = Array.prototype.map.call(form.querySelectorAll('input[name=addon]:checked'), function (c) { return c.value; });
      if (adds.length) txt += ' Plus extras: ' + adds.join(', ') + '.';
      return txt + ' Final price confirmed from photos.';
    }
    function update() {
      var opt = service.options[service.selectedIndex];
      if (paintOnly) paintOnly.hidden = !(opt && opt.getAttribute('data-paint') === '1');
      var t = estimateText();
      ests.forEach(function (el) { el.textContent = t; });
    }
    form.addEventListener('change', function () {
      update();
      if (!started && service.value) { started = true; track('quote_step1', { service: service.value }); }
    });
    update();

    var next = form.querySelector('.to-step2'), back = form.querySelector('.to-step1');
    if (next) next.addEventListener('click', function () {
      if (!service.value) { service.focus(); return; }
      form.classList.add('on2');
      track('quote_step2_view', { service: service.value });
      var f = form.querySelector('.step2 input'); if (f) f.focus();
    });
    if (back) back.addEventListener('click', function () { form.classList.remove('on2'); });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form);
      var adds = f.getAll('addon');
      var lines = [
        'Hi Fabio, I would like a quote from Adonai Ceramic Coating Grays.',
        'Service: ' + (f.get('service') || '-'),
        'Car: ' + (f.get('car') || '-') + ' (' + (f.get('size') || '-') + ')',
        'Paint: ' + (f.get('condition') || '-'),
        'Extras: ' + (adds.length ? adds.join(', ') : 'none'),
        'Area: ' + (f.get('area') || '-'),
        'Name: ' + (f.get('name') || '-'),
        'Mobile: ' + (f.get('phone') || '-'),
        'Drop-off: ' + (f.get('date') || 'flexible') + ', ' + (f.get('slot') || ''),
        'Estimate seen: ' + estimateText(),
        'Page: ' + location.pathname
      ];
      track('form_lead', { method: 'whatsapp_quote', service: f.get('service') || '' });
      window.location.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n'));
    });
  });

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
