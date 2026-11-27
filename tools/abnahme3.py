#!/usr/bin/env python3
"""Abnahme: je Storyboard-Panel das Panel (groß) + Seite Desktop (1600x900) + Handy (390x844) an derselben Stelle.
Start: python3 tools/abnahme.py [port]   → abnahme/<seite>-<n>-{storyboard,desktop,handy}.jpg + abnahme/daten.json
Vorlage KEHRWERK tools/abnahme.py, erweitert um mehrere Seiten (Hauptseite SB2, Tag SB1, Lernen L2)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
from PIL import Image
PORT = sys.argv[1] if len(sys.argv) > 1 else '4365'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'abnahme'); os.makedirs(OUT, exist_ok=True)
SEITEN = [
  ('haupt', 'index.html', 'konzepte/v3/roh/sb1.png', [
    ('Haus nachts, Linse zeigt Wärmelecks', 'k1', .02), ('Monteurin mit Wärmebildkamera', 'k2', .6), ('Vorher: alter Heizkeller', 'k3', .4),
    ('Heizlast: Haus als Wärmebild-Grafik', 'k4', .4), ('Umbau (Scroll-Film)', 'k5', .55), ('Nachher: Wärmepumpe (Scroll-Film)', 'k6', .45),
    ('21°: Wohnzimmer, Trennlinie', 'k7', .45), ('Team (Film)', 'k8', .12), ('Foto-Check (Handy)', 'k9', .5)]),
]
async def main():
    data = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for key, url, sb, panels in SEITEN:
            im = Image.open(os.path.join(ROOT, sb)).convert('RGB'); W, H = im.size; pw, ph = W / 3, H / 3
            for i in range(9):
                r, c = divmod(i, 3); im.crop((int(c * pw), int(r * ph), int((c + 1) * pw), int((r + 1) * ph))).save(f'{OUT}/{key}-{i+1}-storyboard.jpg', quality=88)
            for tag, w, h, mob in (('desktop', 1600, 900, False), ('handy', 390, 844, True)):
                pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
                await pg.goto(f'http://localhost:{PORT}/{url}', wait_until='networkidle'); await pg.wait_for_timeout(1500)
                await pg.evaluate("document.querySelector('.demo-hinweis')&&document.querySelector('.demo-hinweis').remove()")
                for i, (name, sid, t) in enumerate(panels):
                    await pg.evaluate(f"(()=>{{const s=document.getElementById('{sid}');const st=s.classList.contains('stage');scrollTo(0,s.offsetTop+Math.max(0,s.offsetHeight-innerHeight)*{t})}})()")
                    await pg.wait_for_timeout(600)
                    if not mob and sid == 'k1': await pg.mouse.move(w*0.66, h*0.45); await pg.wait_for_timeout(300); await pg.mouse.move(w*0.7, h*0.55)
                    await pg.wait_for_timeout(4200 if sid in ('k4', 'k9') else 1600)
                    await pg.screenshot(path=f'{OUT}/{key}-{i+1}-{tag}.jpg', type='jpeg', quality=80)
                await pg.close()
            data.append({'seite': key, 'url': url, 'panels': [n for n, _, _ in panels]})
        await b.close()
    json.dump(data, open(f'{OUT}/daten.json', 'w'), ensure_ascii=False, indent=1)
    print('ok', OUT)
asyncio.run(main())
