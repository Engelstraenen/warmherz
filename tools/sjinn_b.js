// WARMHERZ sjinn-Warteschlange mit Referenz je Auftrag (27.11.2026). Tab: https://sjinn.ai/tool-mode/gpt-image-2
// Laden: input#wzjs + Chrome file_upload + (0,eval)(await wzjs.files[0].text())
// Jobs: [{id, p, res:'4K'|'2K', ref:<src eines Bildes im Referenz-Dialog>|null}]
// WQ.run(jobs) ohne await starten. Max WQ.max eigene Aufträge gleichzeitig. Vor jedem Klick: Unlimited · On + 0 credits.
window.WQ = window.WQ || {};
WQ.max = WQ.max || 1;
WQ.log = WQ.log || [];
if (!window.WZW) { const b = new Blob(['onmessage=e=>setTimeout(()=>postMessage(e.data.id),e.data.ms)'], { type: 'text/javascript' }); window.WZW = new Worker(URL.createObjectURL(b)); window.WZcb = {}; WZW.onmessage = e => { const f = WZcb[e.data]; delete WZcb[e.data]; f && f(); }; }
WQ.k = 0; WQ.sleep = ms => new Promise(r => { const id = ++WQ.k + '_' + Date.now(); WZcb[id] = r; WZW.postMessage({ id, ms }); });
if (!window.WQobs) { window.WQlim = 0; window.WQobs = new MutationObserver(ms => { for (const m of ms) for (const n of m.addedNodes) if ((n.textContent || '').includes('maximum limit')) window.WQlim++; }); WQobs.observe(document.body, { childList: true, subtree: true }); }
WQ.btn = t => [...document.querySelectorAll('button,[role=button]')].find(b => b.offsetParent && ((b.getAttribute('aria-label') || '') + '|' + (b.title || '') + '|' + b.innerText).toLowerCase().includes(t.toLowerCase()));
WQ.click = async (t, w = 800) => { const b = WQ.btn(t); if (!b) return false; b.click(); await WQ.sleep(w); return true; };
WQ.bar = () => [...document.querySelectorAll('button')].filter(b => b.offsetParent).map(b => b.innerText.trim()).filter(t => /GPT|16:9|1K|2K|4K|Unlimited|credits/.test(t)).join(' | ');
WQ.ok = () => /Unlimited · On/.test(document.body.innerText) && /(^|\n)\s*0 credits/.test(document.body.innerText);
WQ.done = () => [...document.querySelectorAll('img')].filter(i => (i.alt || '').startsWith('WARMHERZ-')).map(i => [i.alt.split(/[ .]/)[0], i.src]);
WQ.mine = () => WQ.log.filter(l => l.st === 'sent' && !WQ.done().some(d => d[0] === l.id) && Date.now() - l.t < 100 * 60000).length;
WQ.ta = () => [...document.querySelectorAll('textarea')].find(e => e.offsetParent);
WQ.setP = t => { const ta = WQ.ta(); const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set; set.call(ta, ''); ta.dispatchEvent(new Event('input', { bubbles: true })); set.call(ta, t); ta.dispatchEvent(new Event('input', { bubbles: true })); };
WQ.setRes = async r => { if (WQ.bar().includes(r)) return true; const b = [...document.querySelectorAll('button')].find(b => b.offsetParent && /^(1K|2K|4K)$/.test(b.innerText.trim())); if (!b) return false; b.click(); await WQ.sleep(900); const o = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.offsetParent && e.textContent.trim() === r + ' resolution'); if (o) o.click(); await WQ.sleep(900); document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await WQ.sleep(500); return WQ.bar().includes(r); };
WQ.clearRefs = async () => { for (let k = 0; k < 6; k++) { const b = [...document.querySelectorAll('button')].find(b => /^Remove Image/.test(b.getAttribute('aria-label') || '')); if (!b) break; b.click(); await WQ.sleep(500); } };
WQ.dialog = async () => { if (!document.querySelector('[role=dialog]')) await WQ.click('Add reference images', 1800); return document.querySelector('[role=dialog]'); };
WQ.setRef = async (src) => {
  const dlg = await WQ.dialog(); if (!dlg) return 'NODLG';
  const clr = [...dlg.querySelectorAll('button')].find(b => /Clear selection/i.test(b.innerText)); if (clr) { clr.click(); await WQ.sleep(600); }
  const img = [...dlg.querySelectorAll('img')].find(i => i.src === src); if (!img) { const c = [...dlg.querySelectorAll('button')].find(b => b.innerText.trim() === 'Cancel'); c && c.click(); return 'NOIMG'; }
  let card = img; for (let k = 0; k < 7; k++) { card = card.parentElement; const sb = card && card.querySelector('button[aria-label^="Select image"]'); if (sb) { sb.click(); break; } }
  await WQ.sleep(700);
  const use = [...dlg.querySelectorAll('button')].find(b => /^Use \d+ image|Apply selection/i.test(b.innerText.trim()));
  if (use && !use.disabled) { use.click(); await WQ.sleep(1000); return 'applied'; }
  return 'NOUSE';
};
WQ.refCount = () => [...document.querySelectorAll('button')].filter(b => /^Remove Image/.test(b.getAttribute('aria-label') || '')).length;
WQ.submit = async (j) => {
  await WQ.clearRefs();
  if (j.ref) { const r = await WQ.setRef(j.ref); if (r !== 'applied' || WQ.refCount() !== 1) return 'REF-' + r + '-' + WQ.refCount(); }
  if (!(await WQ.setRes(j.res || '2K'))) return 'RES';
  WQ.setP(j.p); await WQ.sleep(900);
  if (!WQ.ok() || !WQ.bar().includes('16:9')) return 'NOT-UNLIMITED ' + WQ.bar();
  const l0 = window.WQlim; const g = [...document.querySelectorAll('button')].find(b => b.offsetParent && /^Generate/.test(b.innerText.trim()));
  if (!g || g.disabled) return 'NO-BUTTON';
  g.click(); await WQ.sleep(15000);
  return window.WQlim > l0 ? 'LIMIT' : 'SENT';
};
WQ.run = async (jobs) => {
  const run = Date.now(); WQ.runId = run;
  for (const j of jobs) {
    if (WQ.done().some(d => d[0] === j.id) || WQ.log.some(l => l.id === j.id && l.st === 'sent')) continue;
    while (WQ.runId === run) {
      if (WQ.mine() >= WQ.max) { await WQ.sleep(60000); continue; }
      const r = await WQ.submit(j);
      WQ.last = new Date().toLocaleTimeString() + ' ' + j.id + ' ' + r;
      if (r === 'SENT') { WQ.log.push({ id: j.id, st: 'sent', t: Date.now() }); break; }
      if (r !== 'LIMIT') { WQ.stopped = WQ.last; return r; }
      await WQ.sleep(60000);
    }
    if (WQ.runId !== run) return 'replaced';
  }
  return 'all sent';
};
'WQ geladen';
