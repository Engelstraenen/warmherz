# PROJEKT-MASTERFILE – WARMHERZ
Gilt zusätzlich zur globalen Masterfile (~/.claude/CLAUDE.md).

## 1. Ziel und Endprodukt
- Demo-Webseite für einen **fiktiven** Heizungs-/Wärmepumpen-Familienbetrieb „WARMHERZ“ (Bielefeld, seit 1987, Inhaber „Heinz Brinkmann“, Monteur „Lukas“, Azubi „Lea“ – alles erfunden, als Demo gekennzeichnet).
- Zweck: Akquise-Referenz von PROJEKT EX für Heizungsbetriebe in NRW. Kampagne jetzt bis Ende Januar 2027 (Förderbonus sinkt am 1.2.2027).
- Zwei Zielgruppen: Hausbesitzer (Förderrechner, Vorab-Check per Foto) und Bewerber (Nachwuchs/Monteure = größtes Problem der Branche).
- Verbindung zur App **Werkakte** (`~/Documents/handwerker-app`): Anfragen und Bewerbungen landen als Akte in der App.
- Vorgänger/Referenz: WÄRMEWERK-Demo (https://engelstraenen.github.io/demo-getlayers-01/pex-pr-preise-leere-punkte-v1/referenzen/waermewerk/), wirkte zu technisch/kalt.

## 0. NEUBAU V3 „Wärmebild“ (ab 27.11.2026, ersetzt Stil A „Signal“ für die neue Seite)
- Eugen wählte Storyboard 1 „Wärmebild“: Finger/Maus = Wärmebildkamera-Linse, Linsen-Portal als Übergang, Temperatur-Skala (−10…+40°) als Navigation.
- Farbwelt Tinte #121424 + Wärmebild-Gelb #ffc83d, Schrift IBM Plex Sans 700 + Inter Tight (lokal).
- Quelle src3/ + tools/build3.py, Unterseiten tools/seiten3.py → neu/. Bilder assets-roh/ → tools/assets3.py (schärfen, WebP). Wärmebild-Paare per tools/align_waerme.py deckungsgleich.
- Lokal: python3 tools/serve3.py 4365 → http://localhost:4365 (Port 4365 = WARMHERZ V3).
- Online: tools/publish3.sh "Text" → Repo https://github.com/Engelstraenen/warmherz-site, Seite https://engelstraenen.github.io/warmherz-site/ (gh-pages per commit-tree aus main:neu).
- Drehbuch konzepte/v3/drehbuch.md, Daten konzepte/v3/daten.md, Bild-Jobs konzepte/v3/bild-jobs.json, Film-Prompts konzepte/v3/film-prompts.md.
- Alte Seite (site/, Repo warmherz) bleibt unverändert online, bis Eugen V3 abnimmt.
- FILME 4K (Eugen 27.11.2026, immer): 720P-Rohfilme assets-roh/video/<n>.mp4 → tools/upscale4k.sh f1 f2 f3 (Real-ESRGAN x2plus, ~/Library/Caches/video-upscale, → assets-roh/video/4k/) → tools/vid4k.sh <n> scroll|loop (Desktop 3840, Handy <n>-m.mp4 1920) → build3.py.
- UPGRADE 27.11.2026 (Eugen-Kritik: Infrarot überall, Regler ohne Wirkung, zu viel Text, repetitiv): Linse NUR im Einstieg k1 (und Unterseiten-Hero b1), jedes Kapitel eigene Mechanik + eigener Übergang (data-ueber zoom/wisch/portal/fade in linse.js), Regler müssen sichtbar etwas verändern (Haus-Grafik, Wärmebild-Wisch, Wärme-Blöcke, Thermometer), Text = Überschrift + 1 Zeile. Filme F1 Umbau, F2 Team (Loop), F3 Wärmepumpe (Scroll). Platzhalter {{loop:NAME:POSTER}} in build3.py.

## 2. Qualitätsanspruch & Referenzen
- STIL A „SIGNAL“ (Eugen 18.11.2026, verbindlich): Schwarz #0E0E0E, Weiß, Papier #F2EFEA, EINE Akzentfarbe Signal-Orange #FF5B1F. Schrift: IBM Plex Sans 700 (Überschriften, wie Werkakte-App, Eugen 18.11.2026) + Inter Tight (Text). Bricolage war „zu verspielt“. NIE Kursivschrift, keine Serifen-Akzente, kein Braun/Creme/Petrol. Hervorhebung nur per Farbe.
- Gruppenfotos immer eng, in Interaktion, echt (nie in einer Reihe mit Abstand). Freier Platz = Foto erzählt es selbst (Armgeste/leerer Stuhl) + kräftiger orange Leuchtring mit Etikett, nie dünne gestrichelte Linie.
- Jeder Button muss zum passenden Ziel führen (Chef → Kontakt/Anruf, Job-Button → Bewerbungs-Chat mit vorgewählter Stelle).
- Fotos fotorealistisch über sjinn (Nano Banana 2, Unlimited), keine Schrift in Bildern.

## 3. Regeln für dieses Projekt
- Fiktive Marke, überall als Demo kennzeichnen. Keine echten Personen/Firmen.
- Förderzahlen GEPRÜFT gegen KfW 458 (gültig ab 21.07.2026, Prüfung 18.11.2026): Grund 30 %, Klimabonus 16 % (−4 Pkt. halbjährlich ab 1.2.2027, Selbstnutzer), Einkommensbonus 40/30/10 % (≤30/40/50 Tsd. €, mit Kind +10 Tsd.), Deckel 70 % bzw. 80 % bei geringem Einkommen, förderfähig 28.000 € (−750 € halbjährlich ab 1.2.2027). Kein Effizienzbonus mehr aufgeführt. Wertschöpfungsbonus Q1/2027 geplant, Details offen. Vor Livegang erneut prüfen.

## 4. Skills, Plugins, Agenten, MCP
| Name | wofür |
|---|---|
| claude-in-chrome | sjinn.ai Bilder |
| ffmpeg / headless Chrome | Konzept-Boards rendern |

## 5. Zugänge
- sjinn.ai: in Chrome eingeloggt (17.11.2026) ✅
- GitHub (Engelstraenen) ✅ – gh-Token ohne `workflow`-Recht → Pages über Branch gh-pages statt Actions-Workflow

## 5b. Seitenstruktur (Eugen 18.11.2026)
- Mehrseitig, nie wieder alles auf einer langen Seite: Landing (index) kurz und stark mit Teasern, jede Leistung/Karriere/Service als eigene Unterseite.
- Seiten: index, waermepumpe, heizungstausch, fussbodenheizung, bad, wartung, foerderung, ablauf, foto-check, jobs, ausbildung, fachkraefte, ueber-uns, kontakt, impressum, datenschutz.
- Lange Scroll-Storys nur auf Unterseiten (z. B. „Dein Tag“ auf ausbildung.html), nie auf der Landing.
- Foto-Check (3–5 Fotos + Beschreibung → Akte in Werkakte) = Produktidee für ALLE Handwerkskunden von PROJEKT EX.

## 6. Workflow & Freigabepunkte
1. Konzept-Boards (A Zwei Türen, B Ein Tag mit Lukas, C Hier fehlt noch jemand) → Eugen wählt/kombiniert
2. Fotos auf sjinn (4K, 16:9), Eugen sieht sie im Chat
3. Seite bauen (statisches HTML/CSS/JS in `site/`), Desktop + Handy prüfen
4. IMMER auf GitHub pushen und öffentlich auf GitHub Pages stellen, ohne Rückfrage (Eugen 19.11.2026): `tools/deploy.sh "Beschreibung"`

## 7. Befehle
- Online stellen: `tools/deploy.sh "Beschreibung"` (baut, committet, pusht main + Branch gh-pages). Repo: https://github.com/Engelstraenen/warmherz (öffentlich), Seite: https://engelstraenen.github.io/warmherz/
- Seiten bauen: `python3 tools/pages_content.py && python3 tools/build.py` (src/layout.html + src/pages + src/parts → site/, prüft alle internen Links). NIE site/*.html direkt bearbeiten.
- Seite lokal: `cd site && python3 -m http.server 4360 --bind 127.0.0.1` → http://localhost:4360
- Vorschau-Modus für First Frames: `?shot=<section-id>` (zeigt nur diesen Abschnitt, Animationen eingefroren), dazu `&scene=<0-6>`, `&hover=<selector>`, `&hide=<selector>`, `&chat`. Rendern: `tools/shot.sh "?shot=foerderung" 1440 900 out.png`.
- First-Frame-Boards: `konzepte/firstframe.html#<0-12>` mit headless Chrome 2400×1260.
- Headless Chrome: Mindestbreite ~500 px → Handy-Prüfung im Browser-Panel (mobile preset), nicht headless.
- Konzept-Boards neu rendern: headless Chrome auf `konzepte/board.html#a|b|c` (2520×1560), dann `sips` → JPEG.

## 8. Offene Fragen
- 18.11.2026: Website von Eugen als fertig erklärt. projektex.de-Kopie aktualisiert Grok aus gh-pages.zip.
- Optional: Gesicht im Notdienst-Film (~1 s) per neuem MiniMax-Lauf oder Upscale-Skill mit Gesichtsreparatur.
- Webseite: ?von= aus Job-Links an den Bewerbungs-Chat weitergeben.

## 9. Entschieden
- 27.11.2026 (Eugen): V3 „Wärmebild“ ABGENOMMEN, fertig. Repo warmherz-site geht an Grogbot (projektex.de). Filme 4K (Scroll-Filme all-intra), Spulen von Eugen als sauber bestätigt.
- 18./19.11.2026: Wartung-Video = Storyboard A (Ankunft im Schnee), Startbild A2 (Hände frei, 1 Koffer am Boden, kein Logo), Final MiniMax H3 2K + ffmpeg-Nachschärfung (cas+unsharp), Schlagwörter als HTML-Overlay synchron zur Videozeit (film.js), Handy lädt 720p. Vor jeder Final-Lieferung `python3 tools/video_check.py <video> <startbild>` + Gesicht alle 0,25 s prüfen.
- 19.11.2026: Scroll-Geschichten (flow.js) auf Ablauf, Fußbodenheizung, Bad, Wartung; Heizungstausch-Kopfbild = Vorher/Nachher-Schieber. projektex.de hat eine KOPIE der Seite (kein iframe) → nach jedem Deploy muss Grogpot neu hochladen.
- 19.11.2026 (Eugen): Alles immer auf GitHub pushen und öffentlich stellen, ohne Rückfrage. Website online: https://engelstraenen.github.io/warmherz/ · App-Demo: https://engelstraenen.github.io/werkakte/
- 18.11.2026 (Claude, Eugen schläft, Vollmacht): Scroll-Video = MiniMax H3 (768p, ohne Kamin); Wan 3.0 verworfen (480p, Kamin passt nicht zu „ohne Öl/Gas“). Rechner auf KfW 458 korrigiert, Werbezahl „bis zu 22.400 €“ (80 %).
- 18.11.2026: Diashow-Video (Fotos mit Kamerafahrt) abgelehnt → echtes Video über sjinn. Landing bekommt Scroll-Video „Von −10 °C auf 21 °C“ (Startbild-Wahl offen).
- 18.11.2026: Mehrseitige Website mit Baukasten, Karriere-Bereich (Jobs/Ausbildung/Fachkräfte), Foto-Check-Seite.
- 18.11.2026: Stil A „Signal“ gewählt. Startfoto h-luecke (Armgeste in die Lücke), Jobs-Einstieg h-stuhl (leerer Stuhl, Kaffee). Neuer Kontaktbereich mit Rückruf-Formular und Themenvorwahl.
- 18.11.2026: Konzept B + C kombiniert (Teamfoto mit Lücke + Ein Tag mit Lukas + Countdown). Dazu Leistungen, Wärmepumpe interaktiv, Förderrechner, Vorab-Check, Karriere mit Chat-Bewerbung, Chef/Nachfolge.
- 18.11.2026: Statische Seite in `site/` (HTML/CSS/JS, GSAP 3.12.5 + Schriften Fraunces/Manrope lokal, kein Google-Abruf). Fotos 4K von sjinn → WebP 2000–2400 px.
- 17.11.2026: Neue fiktive Marke WARMHERZ statt WÄRMEWERK. Werkakte läuft unter Engelstränen UG (später PROJEKT EX UG).
- 17.11.2026: Größtes Branchenproblem = Nachwuchs/Mitarbeiter → Seite und App drehen sich um Recruiting + Förderrechner.

## 10. Ablage
- Projekt: `Dropbox/CLAUDE/Projekte/WARMHERZ/` (konzepte/, site/, brand/, tools/, verlauf/)
