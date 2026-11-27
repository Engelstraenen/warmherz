/* WARMHERZ V3 – Rechner, Zähler, Einblenden, Formulare. Alles läuft lokal im Browser (Demo, nichts wird gesendet). */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const eur = n => Math.round(n).toLocaleString('de-DE') + ' €';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menü */
  const menue = $('.menue');
  $$('.burger').forEach(b => b.onclick = () => { menue.classList.add('auf'); $('.zu', menue).focus(); });
  $$('.menue .zu, .menue a').forEach(b => b.addEventListener('click', () => menue.classList.remove('auf')));
  addEventListener('keydown', e => { if (e.key === 'Escape') menue?.classList.remove('auf'); });

  /* Zahlen rollen (Idee getlayers „brewns“: Ziffern rollen statt springen) */
  function zaehle(el) {
    const ziel = parseFloat(el.dataset.zaehl), nk = (el.dataset.zaehl.split(',')[1] || el.dataset.zaehl.split('.')[1] || '').length;
    const vor = el.dataset.vor || '', nach = el.dataset.nach || '', t0 = performance.now(), d = reduce ? 1 : 1400;
    const f = t => { const q = Math.min(1, (t - t0) / d), v = ziel * (1 - Math.pow(1 - q, 3));
      el.textContent = vor + v.toLocaleString('de-DE', { minimumFractionDigits: nk, maximumFractionDigits: nk }) + nach; if (q < 1) requestAnimationFrame(f); };
    requestAnimationFrame(f);
  }
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target; io.unobserve(el);
    if (el.dataset.zaehl) zaehle(el);
    if (el.classList.contains('rein')) el.classList.add('da');
    if (el.classList.contains('kinetik')) $$('span', el).forEach((s, i) => setTimeout(() => s.classList.add('da'), 250 + i * 380));
    if (el.classList.contains('balken')) $$('.s i', el).forEach(i => i.style.width = i.dataset.w);
  }), { threshold: 0.35 });
  $$('[data-zaehl], .rein, .kinetik, .balken').forEach(el => io.observe(el));

  /* Heizungsalter */
  const alt = $('#heiz-bj');
  if (alt) { const out = $('#heiz-alt'), msg = $('#heiz-msg');
    const f = () => { const a = 2026 - alt.value; out.textContent = a + ' Jahre';
      msg.textContent = a >= 30 ? 'Über 30 Jahre: Ob eine Austauschpflicht nach GEG besteht, hängt von Kesselart und Ausnahmen ab. Wir prüfen das vor Ort.'
        : a >= 20 ? 'Älter als 20 Jahre: Damit gehört Ihre Heizung zur großen Mehrheit der alten Öl- und Gaskessel in Deutschland.'
        : a >= 15 ? 'Noch im besten Alter, aber jetzt ist die Zeit, den Wechsel zu planen, ohne Druck.' : 'Noch jung. Wir kümmern uns um die Wartung.'; };
    alt.oninput = f; f(); }

  /* Heizlast-Schätzer (Richtwerte, ersetzt keine Berechnung nach DIN EN 12831) */
  const hl = $('#heizlast');
  if (hl) {
    const WM2 = { '1977': 130, '1994': 100, '2001': 80, '2015': 60, 'neu': 40 };
    const RAUM = [['Wohnen', .30], ['Küche', .12], ['Schlafen', .13], ['Bad', .10], ['Kind 1', .12], ['Kind 2', .12], ['Flur', .11]];
    let bj = '1977', san = false;
    const fl = $('#hl-flaeche'), out = $('#hl-flaeche-out');
    const rechne = () => {
      out.textContent = fl.value + ' m²';
      const w = WM2[bj] * (san ? 0.7 : 1), kw = fl.value * w / 1000;
      $('#hl-kw').textContent = kw.toLocaleString('de-DE', { maximumFractionDigits: 1, minimumFractionDigits: 1 }) + ' kW';
      $('#hl-wm2').textContent = Math.round(w) + ' W/m²';
      $('#hl-balken').innerHTML = RAUM.map(([n, a]) => { const v = kw * a; return `<div class="b"><span>${n}</span><span class="s"><i style="width:${Math.min(100, v / (kw * .3) * 100)}%"></i></span><em>${v.toLocaleString('de-DE', { maximumFractionDigits: 1, minimumFractionDigits: 1 })}</em></div>`; }).join('');
    };
    $$('#hl-bj button').forEach(b => b.onclick = () => { bj = b.dataset.v; $$('#hl-bj button').forEach(x => x.setAttribute('aria-pressed', x === b)); rechne(); });
    $$('#hl-san button').forEach(b => b.onclick = () => { san = b.dataset.v === '1'; $$('#hl-san button').forEach(x => x.setAttribute('aria-pressed', x === b)); rechne(); });
    fl.oninput = rechne; rechne();
  }

  /* Förderrechner KfW 458 (Stand 21.07.2026) */
  const fr = $('#foerder');
  if (fr) {
    let selbst = true, eink = 'hoch';
    const k = $('#fr-kosten'), ko = $('#fr-kosten-out');
    const rechne = () => {
      const kosten = +k.value; ko.textContent = eur(kosten);
      const faehig = Math.min(kosten, 28000);
      const ek = { '30': 40, '40': 30, '50': 10, 'hoch': 0 }[eink];
      const satzRoh = 30 + (selbst ? 16 : 0) + (selbst ? ek : 0);
      const deckel = selbst && eink === '30' ? 80 : 70;
      const satz = Math.min(satzRoh, deckel), z = faehig * satz / 100;
      $('#fr-satz').textContent = satz + ' %';
      $('#fr-zuschuss').textContent = eur(z);
      $('#fr-eigen').textContent = eur(kosten - z);
      $('#fr-teile').innerHTML = [['Grundförderung', 30], ['Klimageschwindigkeitsbonus', selbst ? 16 : 0], ['Einkommensbonus', selbst ? ek : 0]]
        .map(([n, v]) => `<div class="b"><span>${n}</span><span class="s"><i style="width:${v / 46 * 100}%"></i></span><em>${v} %</em></div>`).join('')
        + (satzRoh > deckel ? `<p class="quelle">Gedeckelt auf ${deckel} % (Summe wäre ${satzRoh} %).</p>` : '');
    };
    $$('#fr-selbst button').forEach(b => b.onclick = () => { selbst = b.dataset.v === '1'; $$('#fr-selbst button').forEach(x => x.setAttribute('aria-pressed', x === b)); rechne(); });
    $$('#fr-eink button').forEach(b => b.onclick = () => { eink = b.dataset.v; $$('#fr-eink button').forEach(x => x.setAttribute('aria-pressed', x === b)); rechne(); });
    k.oninput = rechne; rechne();
  }

  /* Countdown bis 01.02.2027 (Klimabonus sinkt von 16 auf 12 %) */
  const cd = $('#countdown');
  if (cd) { const ziel = new Date('2027-02-01T00:00:00+01:00').getTime();
    const f = () => { let s = Math.max(0, (ziel - Date.now()) / 1000);
      const t = Math.floor(s / 86400); s -= t * 86400; const h = Math.floor(s / 3600); s -= h * 3600; const m = Math.floor(s / 60);
      cd.innerHTML = [[t, 'Tage'], [h, 'Stunden'], [m, 'Minuten']].map(([v, n]) => `<div><b>${v}</b><span>${n}</span></div>`).join(''); };
    f(); setInterval(f, 30000); }

  /* Wetter Bielefeld (open-meteo, ohne Schlüssel) -> Richtwert Leistungszahl Luft/Wasser bei 35 °C Vorlauf */
  const wetter = $('#wetter');
  if (wetter) {
    const cop = t => Math.min(5.5, Math.max(2.2, 3.8 + 0.11 * (t - 2)));
    const zeige = (t, live) => {
      $('#w-temp').textContent = (t > 0 ? '+' : '') + t.toLocaleString('de-DE', { maximumFractionDigits: 1 }).replace('-', '−') + ' °C';
      $('#w-cop').textContent = cop(t).toLocaleString('de-DE', { maximumFractionDigits: 1, minimumFractionDigits: 1 });
      $('#w-stand').textContent = live ? 'Bielefeld, gerade eben (open-meteo.com)' : 'Beispielwert, Wetter gerade nicht abrufbar';
    };
    zeige(-2, false);
    fetch('https://api.open-meteo.com/v1/forecast?latitude=52.02&longitude=8.53&current=temperature_2m')
      .then(r => r.json()).then(d => zeige(d.current.temperature_2m, true)).catch(() => {});
  }

  /* Bewerbung in 60 Sekunden */
  const bw = $('#bewerbung');
  if (bw) {
    let i = 0, t0 = 0, iv;
    const zeige = n => { $$('.schritt', bw).forEach((s, k) => s.classList.toggle('an', k === n)); i = n; };
    $$('[data-stelle]', bw).forEach(b => b.onclick = () => { $$('[data-stelle]', bw).forEach(x => x.setAttribute('aria-pressed', x === b)); bw.dataset.stelle = b.dataset.stelle;
      if (!t0) { t0 = Date.now(); iv = setInterval(() => { $('.uhr', bw).textContent = Math.max(0, 60 - Math.round((Date.now() - t0) / 1000)) + ' s'; }, 500); } zeige(1); });
    $$('[data-erf]', bw).forEach(b => b.onclick = () => { $$('[data-erf]', bw).forEach(x => x.setAttribute('aria-pressed', x === b)); zeige(2); });
    $('form', bw).onsubmit = e => { e.preventDefault(); clearInterval(iv); zeige(3);
      $('#bw-zeit').textContent = Math.round((Date.now() - t0) / 1000) + ' Sekunden'; };
    const vor = new URLSearchParams(location.search).get('stelle');
    if (vor) $(`[data-stelle="${vor}"]`, bw)?.click();
  }

  /* Foto-Check: Vorschau lokal, nichts wird hochgeladen */
  const fc = $('#fotocheck');
  if (fc) {
    $$('.fotos input', fc).forEach(inp => inp.onchange = () => {
      const f = inp.files[0], l = inp.closest('label'); if (!f) return;
      const u = URL.createObjectURL(f); l.classList.add('voll'); l.querySelector('span').innerHTML = `<img src="${u}" alt="">`;
      $('#fc-zahl').textContent = $$('.fotos label.voll', fc).length;
    });
    $('form', fc).onsubmit = e => { e.preventDefault(); $('form', fc).hidden = true; $('.fc-danke', fc).hidden = false; };
  }

  /* Stimmen (Beispiele, keine echten Bewertungen) */
  const st = $$('.stimme');
  if (st.length) { let i = 0; st[0].classList.add('an'); setInterval(() => { st[i].classList.remove('an'); i = (i + 1) % st.length; st[i].classList.add('an'); }, 6500); }

  /* Vorher/Nachher-Schieber */
  $$('.schieber').forEach(s => {
    const set = x => { const r = s.getBoundingClientRect(); s.style.setProperty('--s', Math.min(100, Math.max(0, (x - r.left) / r.width * 100)) + '%'); };
    s.addEventListener('pointerdown', e => { set(e.clientX); s.setPointerCapture(e.pointerId); });
    s.addEventListener('pointermove', e => { if (e.buttons || e.pointerType === 'mouse') set(e.clientX); });
  });
})();

/* Unterseiten-Kopf: Wärmebild-Linse im Hero */
(() => {
  document.querySelectorAll('.u-hero').forEach(h => {
    if (!h.querySelector('.waerme')) return;
    const touch = matchMedia('(hover: none)').matches;
    let x = h.clientWidth * .6, y = h.clientHeight * .45, tx = x, ty = y, man = 0, r = 0;
    const R = () => Math.min(170, Math.max(h.clientWidth, h.clientHeight) * .18);
    h.addEventListener('pointermove', e => { const b = h.getBoundingClientRect(); tx = e.clientX - b.left; ty = e.clientY - b.top; man = performance.now(); });
    h.addEventListener('pointerdown', e => { const b = h.getBoundingClientRect(); tx = e.clientX - b.left; ty = e.clientY - b.top; man = performance.now(); });
    const ring = h.querySelector('.u-linse');
    const f = t => {
      if (touch && performance.now() - man > 4000) { tx = h.clientWidth * (.5 + .25 * Math.sin(t / 1900)); ty = h.clientHeight * (.45 + .15 * Math.sin(t / 1300)); }
      x += (tx - x) * .14; y += (ty - y) * .14; r += (R() - r) * .08;
      h.style.setProperty('--lx', x + 'px'); h.style.setProperty('--ly', y + 'px'); h.style.setProperty('--lr', r + 'px');
      if (ring) { ring.style.setProperty('--lpx', x + 'px'); ring.style.setProperty('--lpy', y + 'px'); }
      requestAnimationFrame(f);
    };
    requestAnimationFrame(f);
  });
})();
