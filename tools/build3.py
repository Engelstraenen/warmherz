#!/usr/bin/env python3
"""WARMHERZ V3: baut neu/*.html aus src3/layout.html + src3/pages/*.html.
Platzhalter:
  {{img:NAME:KLASSE[:eager]}}  -> <img> mit srcset aus neu/assets/img/NAME-<breite>.webp (fehlt das Bild: nichts, nie Platzhalter)
  {{imgtag:NAME:ALT}}          -> normales Inhaltsbild
  {{film:NAME:POSTER}}         -> <video> aus neu/assets/video/NAME.mp4 (+ -720.mp4 fürs Handy), sonst Poster-Bild
Prüft am Ende alle internen Links.
Start: python3 tools/build3.py
"""
import os, re, time, glob

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(HERE, 'src3'), os.path.join(HERE, 'neu')
IMG = os.path.join(OUT, 'assets', 'img')
VER = time.strftime('%Y%m%d%H%M')
WIDTHS = (1280, 1920, 2560, 3584)


def breiten(name):
    return [w for w in WIDTHS if os.path.exists(os.path.join(IMG, f'{name}-{w}.webp'))]


def srcset(name):
    ws = breiten(name)
    return ', '.join(f'assets/img/{name}-{w}.webp {w}w' for w in ws), ws


def img(name, klasse, eager=False):
    s, ws = srcset(name)
    if not ws:
        return ''
    lad = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{klasse}" src="assets/img/{name}-{ws[0]}.webp" srcset="{s}" sizes="100vw" alt="" {lad}>'


def imgtag(name, alt):
    s, ws = srcset(name)
    if not ws:
        return ''
    return f'<img src="assets/img/{name}-{ws[0]}.webp" srcset="{s}" sizes="(max-width:900px) 100vw, 50vw" alt="{alt}" loading="lazy" decoding="async">'


def handy(name, v):
    """Handy-Fassung: 1920 px (-m.mp4, aus 4K) vor alter 720P-Fassung (-720.mp4)."""
    for s in ('-m', '-720'):
        if os.path.exists(v.replace('.mp4', s + '.mp4')):
            return f'assets/video/{name}{s}.mp4?v={{{{ver}}}}'
    return f'assets/video/{name}.mp4?v={{{{ver}}}}'


def film(name, poster):
    v = os.path.join(OUT, 'assets', 'video', name + '.mp4')
    if not os.path.exists(v):
        return img(poster, 'foto')
    ws = breiten(poster)
    pst = f' poster="assets/img/{poster}-{ws[0]}.webp"' if ws else ''
    klein = handy(name, v)
    return (f'<video class="foto" muted playsinline preload="auto"{pst} data-gross="assets/video/{name}.mp4?v={{{{ver}}}}" data-klein="{klein}">'
            f'<source src="{klein}" media="(max-width: 800px)"><source src="assets/video/{name}.mp4?v={{{{ver}}}}"></video>')


def loop(name, poster):
    v = os.path.join(OUT, 'assets', 'video', name + '.mp4')
    if not os.path.exists(v):
        return img(poster, 'foto')
    ws = breiten(poster)
    pst = f' poster="assets/img/{poster}-{ws[0]}.webp"' if ws else ''
    klein = handy(name, v)
    return (f'<video class="foto" muted playsinline loop autoplay preload="metadata"{pst}>'
            f'<source src="{klein}" media="(max-width: 800px)"><source src="assets/video/{name}.mp4?v={{{{ver}}}}"></video>')


def ersetze(t):
    t = re.sub(r'\{\{img:([\w-]+):([\w-]+)(:eager)?\}\}', lambda m: img(m[1], m[2], bool(m[3])), t)
    t = re.sub(r'\{\{imgtag:([\w-]+):([^}]+)\}\}', lambda m: imgtag(m[1], m[2]), t)
    t = re.sub(r'\{\{loop:([\w-]+):([\w-]+)\}\}', lambda m: loop(m[1], m[2]), t)
    t = re.sub(r'\{\{film:([\w-]+):([\w-]+)\}\}', lambda m: film(m[1], m[2]), t)
    return t


SKALA = '''<aside class="skala" aria-label="Kapitel nach Temperatur">
  <span class="lbl">+40°</span>
  <div class="bar"><div class="zeiger"><span class="grad">−10°</span></div></div>
  <span class="lbl">−10°</span>
</aside>'''


def main():
    lay = open(os.path.join(SRC, 'layout.html')).read()
    seiten = sorted(glob.glob(os.path.join(SRC, 'pages', '*.html')))
    for p in seiten:
        raw = open(p).read()
        meta, body = {}, raw
        if raw.startswith('---'):
            _, fm, body = raw.split('---', 2)
            for line in fm.strip().splitlines():
                k, v = line.split(':', 1)
                meta[k.strip()] = v.strip()
        pre = ''
        if meta.get('preload'):
            s, ws = srcset(meta['preload'])
            if ws:
                pre = f'<link rel="preload" as="image" imagesrcset="{s}" imagesizes="100vw" fetchpriority="high">'
        start = os.path.basename(p) == 'index.html'
        skripte = '<script src="assets/js/main.js?v={{ver}}" defer></script>'
        if 'class="buehne' in body or 'class="szene' in body:
            skripte = '<script src="assets/js/linse.js?v={{ver}}" defer></script>\n' + skripte
        html = (lay.replace('{{title}}', meta.get('title', 'WARMHERZ'))
                .replace('{{desc}}', meta.get('desc', ''))
                .replace('{{preload}}', pre)
                .replace('{{bodyclass}}', meta.get('bodyclass', ''))
                .replace('{{skala}}', SKALA if start else '')
                .replace('{{body}}', ersetze(body))
                .replace('{{scripts}}', skripte)
                .replace('{{ver}}', VER))
        open(os.path.join(OUT, os.path.basename(p)), 'w').write(html)
    # interne Links prüfen
    fehler = []
    for f in glob.glob(os.path.join(OUT, '*.html')):
        t = open(f).read()
        for href in re.findall(r'(?:href|src)="([^"#:?]+)(?:[#?][^"]*)?"', t):
            if href.startswith(('http', 'mailto', 'tel', 'data')) or not href:
                continue
            if not os.path.exists(os.path.join(OUT, href)):
                fehler.append(f'{os.path.basename(f)} -> {href}')
    print(f'{len(seiten)} Seiten gebaut (v={VER}).', 'Fehlende Ziele:' if fehler else 'Alle Links ok.')
    for x in sorted(set(fehler)):
        print('  ', x)


if __name__ == '__main__':
    main()
