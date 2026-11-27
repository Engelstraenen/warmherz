/* WARMHERZ V3 – Wärmebild-Linse, Linsen-Portal, Temperatur-Skala.
   Technik-Bausteine: Masken-Reveal (Idee getlayers „aerra“ / motionsites „ink-reveal“), hier als Kreis-Linse,
   die unter jedem Foto das deckungsgleiche Wärmebild zeigt. Übergang zwischen Kapiteln = Linsen-Portal. */
(() => {
  const root = document.documentElement;
  const buehne = document.querySelector('.buehne');
  const linse = document.querySelector('.linse');
  const kaps = [...document.querySelectorAll('[data-szene]')];
  if (!buehne || !kaps.length) return;
  const szenen = Object.fromEntries([...buehne.querySelectorAll('.szene')].map(s => [s.dataset.k, s]));
  const touch = matchMedia('(hover: none)').matches;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let vw = innerWidth, vh = innerHeight;
  const L = { x: vw * 0.62, y: vh * 0.45, tx: vw * 0.62, ty: vh * 0.45, r: 0, tr: 0, manuell: 0 };
  let aktiv = null, kommt = null, autoT = 0;

  /* Bildkoordinaten (% im Originalbild) -> Bildschirm, passend zu object-fit:cover + object-position */
  function bildZuSchirm(szene, px, py) {
    const img = szene && szene.querySelector('img,video');
    if (!img) return [vw * px / 100, vh * py / 100, 1];
    const iw = img.naturalWidth || img.videoWidth || 2560, ih = img.naturalHeight || img.videoHeight || 1440;
    const s = Math.max(vw / iw, vh / ih), w = iw * s, h = ih * s;
    const op = getComputedStyle(img).objectPosition.split(' ').map(v => parseFloat(v) / 100);
    const ox = (vw - w) * (isNaN(op[0]) ? .5 : op[0]), oy = (vh - h) * (isNaN(op[1]) ? .5 : op[1]);
    return [ox + w * px / 100, oy + h * py / 100, s];
  }
  const radius = () => Math.min(Math.max(vw, vh) * 0.2, touch ? 130 : 190, Math.min(vw, vh) * 0.32);
  const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;

  function fortschritt(el) {
    const r = el.getBoundingClientRect();
    const weg = Math.max(1, r.height - vh);
    return Math.min(1, Math.max(0, -r.top / weg));
  }

  /* Lecks (Hotspots) */
  const lecks = szenen.k1 ? JSON.parse(szenen.k1.dataset.lecks || '[]') : [];
  const gefunden = new Set();
  function pruefeLecks() {
    if (aktiv !== 'k1' || !lecks.length || L.r < 20) { if (linse) linse.querySelector('b').textContent = ''; return; }
    let nah = null;
    lecks.forEach((l, i) => {
      const [x, y] = bildZuSchirm(szenen.k1, l.x, l.y);
      const d = Math.hypot(x - L.x, y - L.y);
      if (d < L.r * 0.45) { nah = l; if (!gefunden.has(i)) { gefunden.add(i); meldeLeck(i); } }
    });
    if (linse) linse.querySelector('b').textContent = nah ? nah.name + ' · ' + nah.wert : '';
  }
  function meldeLeck(i) {
    document.querySelectorAll('.lecks i')[gefunden.size - 1]?.classList.add('ja');
    document.querySelector(`.leck-liste li[data-i="${i}"]`)?.classList.add('ja');
    const z = document.querySelector('[data-leck-zahl]'); if (z) z.textContent = gefunden.size;
    if (gefunden.size === lecks.length) document.querySelector('.alle-lecks')?.removeAttribute('hidden');
  }

  /* Handy: Linse wandert von selbst über die Lecks bzw. Szenen-Ziele */
  function autoZiel(t) {
    const sz = szenen[aktiv]; if (!sz) return;
    const punkte = aktiv === 'k1' && lecks.length ? lecks : JSON.parse(sz.dataset.wander || '[{"x":55,"y":45},{"x":70,"y":55}]');
    const i = Math.floor(t / 2600) % punkte.length;
    const [x, y] = bildZuSchirm(sz, punkte[i].x, punkte[i].y);
    L.tx = x; L.ty = y;
  }

  function tick(t) {
    /* aktives Kapitel = das, dessen Bereich die Bildschirmmitte enthält */
    let idx = 0;
    kaps.forEach((k, i) => { if (k.getBoundingClientRect().top < vh * 0.5) idx = i; });
    const kap = kaps[idx], p = fortschritt(kap);
    const k = kap.dataset.szene;
    const naechstes = kaps[idx + 1];
    const nk = naechstes && naechstes.dataset.szene !== k ? naechstes.dataset.szene : null;

    if (k !== aktiv) {
      if (szenen[aktiv]) szenen[aktiv].classList.remove('an');
      aktiv = k; if (szenen[k]) szenen[k].classList.add('an');
      document.body.dataset.kap = k;
      skalaAn(idx);
    }
    /* Portal: letzte 18 % des Kapitels -> nächste Szene wächst aus der Linse */
    const pStart = 0.80;
    if (nk && szenen[nk] && p > pStart - 0.12) {
      if (kommt !== nk) { if (szenen[kommt]) szenen[kommt].classList.remove('kommt'); kommt = nk; szenen[nk].classList.add('kommt'); }
      /* vor dem Portal: Linse gleitet zum Anker der nächsten Szene */
      const a = (naechstes.dataset.anker || '50,50').split(',').map(Number);
      const [ax, ay] = bildZuSchirm(szenen[nk], a[0], a[1]);
      if (!L.manuell || p > pStart) { L.tx = ax; L.ty = ay; }
      const q = Math.max(0, (p - pStart) / (1 - pStart));
      const max = Math.hypot(Math.max(L.x, vw - L.x), Math.max(L.y, vh - L.y));
      szenen[nk].style.setProperty('--pr', (q > 0 ? L.r + (max - L.r) * ease(q) : 0) + 'px');
    } else if (kommt) { szenen[kommt].classList.remove('kommt'); szenen[kommt].style.removeProperty('--pr'); kommt = null; }

    /* Linsengröße: nur wo es ein Wärmebild gibt */
    const hatWaerme = szenen[k] && szenen[k].querySelector('.waerme');
    L.tr = hatWaerme && kap.dataset.linse !== 'aus' ? radius() : (kommt ? radius() * 0.5 : 0);
    if (touch && performance.now() - L.manuell > 4000) autoZiel(t);
    if (touch) { const m = Math.min(radius(), vw / 2 - 4); L.tx = Math.min(vw - m, Math.max(m, L.tx)); L.ty = Math.min(vh - m - 40, Math.max(m + 60, L.ty)); }
    const f = reduce ? 1 : 0.14;
    L.x += (L.tx - L.x) * f; L.y += (L.ty - L.y) * f; L.r += (L.tr - L.r) * 0.12;
    root.style.setProperty('--lx', L.x.toFixed(1) + 'px');
    root.style.setProperty('--ly', L.y.toFixed(1) + 'px');
    root.style.setProperty('--lr', L.r.toFixed(1) + 'px');
    if (linse) { linse.style.setProperty('--lpx', L.x + 'px'); linse.style.setProperty('--lpy', L.y + 'px'); linse.style.opacity = L.r > 8 ? 1 : 0; }
    pruefeLecks();
    film(kap, p);
    skalaZeiger();
    requestAnimationFrame(tick);
  }

  /* Scroll-Film (Kapitel mit data-film) */
  function film(kap, p) {
    const v = szenen[kap.dataset.szene]?.querySelector('video'); if (!v || !v.duration) return;
    const ziel = p * (v.duration - 0.05);
    if (Math.abs(v.currentTime - ziel) > 0.03 && !v.seeking) v.currentTime = ziel;
    kap.querySelectorAll('[data-ab]').forEach(el => { const [a, b] = el.dataset.ab.split('-').map(Number); el.classList.toggle('an', p >= a && p < b); });
  }

  /* Temperatur-Skala */
  const skala = document.querySelector('.skala .bar');
  const zeiger = document.querySelector('.skala .zeiger');
  const gradEl = document.querySelector('.skala .grad');
  const TMIN = -10, TMAX = 40, pos = t => 100 - (t - TMIN) / (TMAX - TMIN) * 100;
  const marken = kaps.filter(k => k.dataset.temp);
  if (skala) marken.forEach((k, i) => {
    const b = document.createElement('button'); b.className = 'punkt'; b.style.top = pos(+k.dataset.temp) + '%';
    b.innerHTML = `<span>${k.dataset.temp}° · ${k.dataset.name}</span>`; b.setAttribute('aria-label', `${k.dataset.name} (${k.dataset.temp} Grad)`);
    b.onclick = () => scrollTo({ top: k.offsetTop + 2, behavior: reduce ? 'auto' : 'smooth' });
    skala.appendChild(b); k._punkt = b;
  });
  function skalaAn(idx) { marken.forEach(k => k._punkt && k._punkt.classList.toggle('an', k === kaps[idx])); }
  function skalaZeiger() {
    if (!zeiger) return;
    let t = TMIN;
    for (let i = 0; i < marken.length; i++) {
      const a = marken[i], b = marken[i + 1];
      const ta = +a.dataset.temp, top = a.getBoundingClientRect().top - vh * 0.5;
      if (top > 0) { t = i === 0 ? ta : t; break; }
      if (!b) { t = ta; break; }
      const tb = +b.dataset.temp, h = b.getBoundingClientRect().top - a.getBoundingClientRect().top;
      t = ta + (tb - ta) * Math.min(1, -top / Math.max(1, h));
    }
    zeiger.style.top = pos(t) + '%';
    if (gradEl) gradEl.textContent = (t > 0 ? '+' : '') + t.toFixed(0).replace('-', '−') + '°';
  }

  /* Eingabe */
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { L.tx = e.clientX; L.ty = e.clientY; L.manuell = performance.now(); } }, { passive: true });
  addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' || e.target.closest('a,button,input,textarea,select,label,.glas')) return;
    L.tx = e.clientX; L.ty = e.clientY; L.manuell = performance.now();
    document.querySelector('.linse-tipp')?.style.setProperty('opacity', 0);
  }, { passive: true });
  addEventListener('touchmove', e => {
    if (e.touches.length !== 1 || !e.target.closest('.buehne-greif')) return;
    L.tx = e.touches[0].clientX; L.ty = e.touches[0].clientY; L.manuell = performance.now();
  }, { passive: true });
  addEventListener('resize', () => { vw = innerWidth; vh = innerHeight; });

  /* Wärmebild-Schalter: ganze Seite im Wärmebild */
  document.querySelectorAll('.wb-schalter').forEach(b => b.onclick = () => {
    const an = document.body.classList.toggle('wb-an'); b.setAttribute('aria-pressed', an);
  });
  setTimeout(() => document.querySelector('.linse-tipp')?.style.setProperty('opacity', 0), 7000);
  requestAnimationFrame(tick);
})();
