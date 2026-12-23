(function () {
  // Mobile navigation
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('mobile-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Missed-call calculator
  var calc = document.querySelector('[data-calc]');
  if (calc) {
    var f = function (n) { return Number(calc.querySelector('[name="' + n + '"]').value) || 0; };
    var out = calc.querySelector('[data-out]');
    var jobs = calc.querySelector('[data-jobs]');
    var run = function () {
      var j = f('missed') * (f('rate') / 100) * 4.33;
      out.textContent = '$' + Math.round(j * f('value')).toLocaleString('en-US');
      jobs.textContent = j.toFixed(1);
    };
    calc.addEventListener('input', run);
    run();
  }

  // Answering service cost calculator
  var cc = document.querySelector('[data-costcalc]');
  if (cc) {
    var g = function (n) { return Number(cc.querySelector('[name="' + n + '"]').value) || 0; };
    var usd = function (v) { return '$' + Math.round(v).toLocaleString('en-US'); };
    var runCost = function () {
      var perMin = g('calls') * g('mins') * g('ppm');
      var perCall = g('calls') * g('ppc');
      var jobs = g('jobs');
      cc.querySelector('[data-ppm-out]').textContent = usd(perMin);
      cc.querySelector('[data-ppc-out]').textContent = usd(perCall);
      cc.querySelector('[data-cpj-out]').textContent = jobs ? usd(perMin / jobs) : '-';
      cc.querySelector('[data-cpj2-out]').textContent = jobs ? usd(perCall / jobs) : '-';
    };
    cc.addEventListener('input', runCost);
    runCost();
  }

  // Analytics: count phone-number taps as call leads (Vercel Web Analytics custom event).
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (a && window.va) window.va('event', { name: 'Call click', data: { page: window.location.pathname } });
  });

  // Lead form. Set data-endpoint on the form to a Formspree / Web3Forms / n8n webhook URL.
  // With no endpoint, the form opens the visitor's email app with the details filled in.
  document.querySelectorAll('form[data-lead]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = form.querySelector('.form-status');
      var data = new FormData(form);
      if (data.get('company_website')) return; // honeypot
      var required = ['name', 'email', 'phone'];
      for (var i = 0; i < required.length; i++) {
        if (!String(data.get(required[i]) || '').trim()) {
          status.className = 'form-status err';
          status.textContent = 'Add your ' + required[i] + ' so we can reach you.';
          form.querySelector('[name="' + required[i] + '"]').focus();
          return;
        }
      }
      var endpoint = form.getAttribute('data-endpoint');
      if (!endpoint) {
        var body = 'Name: ' + data.get('name') + '\nEmail: ' + data.get('email') + '\nPhone: ' + data.get('phone') +
          '\nTrade: ' + (data.get('trade') || '') + '\n\n' + (data.get('message') || '');
        window.location.href = 'mailto:support@topdispatchcrm.com?subject=' +
          encodeURIComponent('New lead from website: ' + data.get('name')) + '&body=' + encodeURIComponent(body);
        status.className = 'form-status ok';
        status.textContent = 'Your email app is opening with your details. Send it and we reply within a few hours.';
        return;
      }
      var b = form.querySelector('button[type="submit"]');
      b.disabled = true;
      var payload = {};
      data.forEach(function (v, k) { if (k !== 'company_website') payload[k] = v; });
      payload.page = window.location.href;
      // Unique subject per lead so Gmail doesn't stack every lead into one thread.
      var when = new Date().toLocaleString('en-US', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
      payload._subject = 'New lead: ' + String(data.get('name') || '').trim() +
        (data.get('trade') ? ' (' + data.get('trade') + ')' : '') + ' - ' + window.location.pathname + ' - ' + when;
      fetch(endpoint, { method: 'POST', body: JSON.stringify(payload), headers: { 'Content-Type': 'application/json', Accept: 'application/json' } })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok || String(res.j && res.j.success) === 'false') { if (window.console) console.warn('Form endpoint:', res.j && res.j.message); throw new Error(); }
          form.reset();
          if (window.va) window.va('event', { name: 'Lead', data: { form: String(payload.form || 'contact'), page: window.location.pathname } });
          status.className = 'form-status ok';
          status.textContent = 'Details sent. Our team will contact you within a few hours.';
        })
        .catch(function () {
          // Fallback so no lead is lost: open the visitor's email app with the details filled in.
          var body = 'Name: ' + data.get('name') + '\nEmail: ' + data.get('email') + '\nPhone: ' + data.get('phone') +
            '\nTrade: ' + (data.get('trade') || '') + '\n\n' + (data.get('message') || '');
          status.className = 'form-status ok';
          status.textContent = 'Opening your email app with your details. Press send and we will reply within a few hours, or call (833) 505-4136.';
          window.location.href = 'mailto:manmeetsingh0177@gmail.com?subject=' +
            encodeURIComponent('New lead from website: ' + data.get('name')) + '&body=' + encodeURIComponent(body);
        })
        .finally(function () { b.disabled = false; });
    });
  });
})();
