#!/usr/bin/env python3
"""Erzeugt die Unterseiten-Quellen src3/pages/*.html (Inhalte V3). Danach tools/build3.py."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(HERE, 'src3', 'pages')

def hero(foto, waerme, kicker, h1, text, zurueck, extra=''):
    if not foto:
        return f'''<section class="u-hero ohne-bild"><div class="text"><a class="zurueck" href="index.html#{zurueck}">← Zurück zur Geschichte</a><p class="mono gelb hero-rein">{kicker}</p><h1 class="hero-rein">{h1}</h1><p class="hero-rein">{text}</p>{extra}</div></section>'''
    # Upgrade 27.11.2026: Wärmebild-Linse nur noch auf der Wärmebild-Seite, Filme statt Standbild wo vorhanden
    if foto != 'b1':
        waerme = None
    film = {'b8': 'f2', 'b6': 'f3'}.get(foto)
    w = f'{{{{img:{waerme}:waerme}}}}' if waerme else ''
    ring = '<div class="linse u-linse" aria-hidden="true"><b></b></div>' if waerme else ''
    bild = f'{{{{loop:{film}:{foto}}}}}' if film else f'{{{{img:{foto}:foto:eager}}}}'
    return f'''<section class="u-hero"><div class="szene">{bild}{w}</div>{ring}
<div class="text"><a class="zurueck" href="index.html#{zurueck}">← Zurück zur Geschichte</a><p class="mono gelb hero-rein">{kicker}</p><h1 class="hero-rein">{h1}</h1><p class="hero-rein">{text}</p>{extra}</div></section>'''

def faq(*qa):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qa) + '</div>'

def cta(t='Foto-Check starten', h='foto-check.html'):
    return f'<section class="u-teil"><h2 class="rein">Ihr nächster Schritt.</h2><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="{h}">{t}</a><a class="btn leer" href="tel:+495210000000">0521 000 000 (Demo)</a></div></section>'

S = {}
S['thermografie'] = ('Wärmebild-Check · WARMHERZ (Demo)', 'Thermografie vor der Heizungsplanung: wann, wie, was Sie bekommen.', 'b2', 'k2', [
 hero('b2', None, 'Wärmebild-Check', 'Wir sehen, was Sie nicht sehen.', 'Eine Wärmebildkamera misst die Oberflächentemperatur. Kalte Außenluft, warme Räume: Wo die Wärme durchkommt, leuchtet es.', 'k2'),
 '''<section class="u-teil"><h2 class="rein">So läuft der Check.</h2><ol class="schritte">
<li><h3>Termin bei Kälte</h3><p>Ideal unter 5 °C Außentemperatur, abends oder früh morgens, ohne Sonne auf der Fassade.</p></li>
<li><h3>Heizen wie immer</h3><p>Das Haus ist mindestens 12 Stunden normal beheizt, Rollläden oben, Fenster zu.</p></li>
<li><h3>Rundgang außen</h3><p>Fassade, Dach, Fenster, Rollladenkästen, Sockel. Jede Seite des Hauses.</p></li>
<li><h3>Rundgang innen</h3><p>Heizkeller, Leitungen, Heizkörper, Ecken und Anschlüsse.</p></li>
<li><h3>Bericht</h3><p>Bilder mit Erklärung: was wichtig ist, was warten kann, was es für die Heizlast bedeutet.</p></li></ol></section>''',
 '''<section class="u-teil"><h2 class="rein">Wo Altbauten Wärme verlieren.</h2><div class="glas" style="max-width:720px"><div class="balken">
<div class="b"><span>Fenster</span><span class="s"><i data-w="90%"></i></span><em>20–25 %</em></div>
<div class="b"><span>Außenwand</span><span class="s"><i data-w="90%"></i></span><em>20–25 %</em></div>
<div class="b"><span>Dach</span><span class="s"><i data-w="72%"></i></span><em>15–20 %</em></div>
<div class="b"><span>Lüftung</span><span class="s"><i data-w="60%"></i></span><em>10–20 %</em></div>
<div class="b"><span>Keller/Boden</span><span class="s"><i data-w="34%"></i></span><em>5–11 %</em></div></div>
<p class="quelle" style="margin-top:12px">Richtwerte unsanierter Altbau, Quellen weichen ab (FIZ Karlsruhe über baulinks.de; StMB Bayern „Energetische Sanierung“). Ihr Haus messen wir einzeln.</p></div>
<div class="bildzeile"><figure>{{imgtag:u1:Wärmebild eines Fensterrahmens}}<figcaption>Fensterrahmen im Wärmebild: der Rahmen leuchtet, das Glas weniger.</figcaption></figure></div></section>''',
 '<section class="u-teil"><h2 class="rein">Häufige Fragen.</h2>' + faq(
  ('Was kostet der Wärmebild-Check?', 'In dieser Demo ist er Teil der Heizungsberatung. Ein echter Betrieb nennt hier seinen Preis.'),
  ('Ersetzt das eine Energieberatung?', 'Nein. Der Check zeigt, wo Wärme verloren geht, und hilft bei der Heizlast. Für einen Sanierungsfahrplan braucht es eine Energieberatung.'),
  ('Warum nicht im Sommer?', 'Ohne Temperaturunterschied zwischen innen und außen gibt es nichts zu sehen. Mindestens 10 bis 15 Grad Unterschied sind nötig.')) + '</section>',
 cta('Wärmebild-Check anfragen')])
S['heizungstausch'] = ('Heizungstausch · WARMHERZ (Demo)', 'Vom alten Öl- oder Gaskessel zur Wärmepumpe: Vorher, Arbeit, Ergebnis.', 'b3', 'k3', [
 hero('b3', 'b3t', 'Heizungstausch', 'Raus mit dem alten Kessel.', 'Alter Kessel, ungedämmte Rohre, Öltanks: Hier geht Wärme verloren, bevor sie ein Zimmer erreicht. So läuft der Tausch.', 'k3'),
 '''<section class="u-teil"><h2 class="rein">Vorher und nachher.</h2><div class="schieber" style="--s:50%">{{imgtag:b5:Neuer Heizkeller mit Hydraulikmodul}}<div class="oben" style="position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--s)) 0 0)">{{imgtag:b3:Alter Heizkeller mit Ölkessel}}</div><div class="griff"></div><span class="tag l">Vorher</span><span class="tag r">Nachher</span></div></section>''',
 '''<section class="u-teil"><h2 class="rein">Wie alt sind Deutschlands Heizungen?</h2><div class="glas" style="max-width:720px"><div class="balken">
<div class="b"><span>Öl, ohne Brennwert</span><span class="s"><i data-w="86%"></i></span><em>86 %</em></div>
<div class="b"><span>Gas, ohne Brennwert</span><span class="s"><i data-w="66%"></i></span><em>66 %</em></div>
<div class="b"><span>Gas-Brennwert</span><span class="s"><i data-w="26%"></i></span><em>26 %</em></div>
<div class="b"><span>Öl-Brennwert</span><span class="s"><i data-w="21%"></i></span><em>21 %</em></div></div>
<p class="quelle" style="margin-top:12px">Anteil älter als 20 Jahre (ohne Brennwert) bzw. älter als 15 Jahre (Brennwert). Erhebungen des Schornsteinfegerhandwerks 2025, ZIV, 05/2026.</p></div></section>''',
 '<section class="u-teil"><h2 class="rein">Häufige Fragen.</h2>' + faq(
  ('Muss ich meine alte Heizung austauschen?', 'Das hängt von Kesselart, Alter und Ausnahmen im Gebäudeenergiegesetz ab. Wir prüfen das vor Ort, eine Rechtsberatung ersetzt das nicht.'),
  ('Was passiert mit dem Öltank?', 'Restöl wird abgepumpt, die Tanks zerlegt und fachgerecht entsorgt. Der Raum wird frei, oft für den Speicher.'),
  ('Wie lange bin ich ohne Heizung?', 'Meist ein bis zwei Tage. Im Winter planen wir eine Übergangslösung ein.')) + '</section>',
 cta()])
S['heizlast'] = ('Heizlast · WARMHERZ (Demo)', 'Warum die Heizlast über Größe, Kosten und Effizienz der Wärmepumpe entscheidet.', 'b4', 'k4', [
 hero('b4', None, 'Heizlast', 'Nicht zu groß. Nicht zu klein.', 'Die Heizlast sagt, wie viel Wärme Ihr Haus am kältesten Tag braucht. Danach richtet sich alles: Gerät, Heizkörper, Vorlauftemperatur, Kosten.', 'k4'),
 '''<section class="u-teil"><h2 class="rein">Richtwerte nach Baualter.</h2><div class="tab-wrap"><table class="tabelle"><tr><th>Baujahr</th><th>unsaniert</th><th>teilsaniert</th><th>140 m² ergibt</th></tr>
<tr><td>bis 1977</td><td><b>ca. 130 W/m²</b></td><td>ca. 90 W/m²</td><td>13–18 kW</td></tr>
<tr><td>1978–1994</td><td><b>ca. 100 W/m²</b></td><td>ca. 70 W/m²</td><td>10–14 kW</td></tr>
<tr><td>1995–2001</td><td><b>ca. 80 W/m²</b></td><td>ca. 55 W/m²</td><td>8–11 kW</td></tr>
<tr><td>2002–2015</td><td><b>ca. 60 W/m²</b></td><td>–</td><td>7–9 kW</td></tr>
<tr><td>ab 2016</td><td><b>ca. 40 W/m²</b></td><td>–</td><td>5–6 kW</td></tr></table></div>
<p class="quelle">Grobe Richtwerte für die Ersteinschätzung, keine Heizlastberechnung nach DIN EN 12831.</p></section>''',
 '''<section class="u-teil"><h2 class="rein">Hydraulischer Abgleich.</h2><p class="rein">Jeder Heizkörper bekommt genau die Wassermenge, die sein Raum braucht. Ohne Abgleich ist das erste Zimmer heiß und das letzte kalt, und die Pumpe arbeitet zu viel. Für die Förderung ist er Pflicht.</p><div class="bildzeile"><figure>{{imgtag:u2:Ventil-Voreinstellung beim hydraulischen Abgleich}}<figcaption>Voreinstellung am Thermostatventil.</figcaption></figure></div></section>''',
 cta()])
S['ablauf'] = ('Ablauf · WARMHERZ (Demo)', 'Von der ersten Nachricht bis zur warmen Wohnung: so läuft der Wechsel zur Wärmepumpe.', 'b5', 'k5', [
 hero('b5', None, 'Ablauf', 'Vom Foto bis 21 Grad.', 'Ein Ansprechpartner von Anfang bis Ende. Die Arbeit im Keller dauert meist drei Tage.', 'k5'),
 '''<section class="u-teil"><h2 class="rein">Schritt für Schritt.</h2><ol class="schritte">
<li><h3>Foto-Check</h3><p>3–5 Fotos, erste Einschätzung am nächsten Werktag.</p></li>
<li><h3>Besuch &amp; Wärmebild</h3><p>Rundgang, Messung, Heizlast Raum für Raum.</p></li>
<li><h3>Angebot &amp; Förderung</h3><p>Festpreis-Angebot, Förderantrag vor Auftrag.</p></li>
<li><h3>Tag 1: Ausbau</h3><p>Alter Kessel raus, Tank leer, Platz frei.</p></li>
<li><h3>Tag 2: Hydraulik</h3><p>Innenmodul, Speicher, Leitungen, Außengerät aufs Fundament.</p></li>
<li><h3>Tag 3: Inbetriebnahme</h3><p>Füllen, prüfen, einstellen, hydraulischer Abgleich.</p></li>
<li><h3>Einweisung</h3><p>App, Heizkurve, was Sie tun und was nicht.</p></li>
<li><h3>Wartung</h3><p>Einmal im Jahr, Erinnerung kommt von uns.</p></li></ol></section>''',
 cta()])
S['waermepumpe'] = ('Wärmepumpe · WARMHERZ (Demo)', 'Wie eine Luft/Wasser-Wärmepumpe aus kalter Luft Wärme macht, mit gemessenen Jahresarbeitszahlen.', 'b6', 'k6', [
 hero('b6', 'b6t', 'Wärmepumpe', 'Aus kalter Luft wird Wärme.', 'Die Luft, die aus dem Gerät kommt, ist kälter als die Winterluft. Die Wärme, die ihr fehlt, steckt jetzt im Heizwasser.', 'k6'),
 '''<section class="u-teil"><h2 class="rein">Der Kreislauf in vier Schritten.</h2><ol class="schritte">
<li><h3>Verdampfen</h3><p>Ein Kältemittel siedet schon weit unter null Grad und nimmt Wärme aus der Außenluft auf.</p></li>
<li><h3>Verdichten</h3><p>Der Verdichter presst das Gas zusammen, dabei wird es heiß. Hierfür braucht die Pumpe Strom.</p></li>
<li><h3>Verflüssigen</h3><p>Das heiße Gas gibt seine Wärme ans Heizwasser ab und wird wieder flüssig.</p></li>
<li><h3>Entspannen</h3><p>Ein Ventil senkt den Druck, das Kältemittel wird wieder eiskalt. Der Kreis beginnt von vorn.</p></li></ol></section>''',
 '''<section class="u-teil"><h2 class="rein">COP oder JAZ?</h2><p class="rein">Der COP ist ein Prüfstandswert bei festen Bedingungen. Die Jahresarbeitszahl (JAZ) misst ein ganzes Jahr im echten Haus: Wärme geteilt durch Strom. Nur die JAZ sagt etwas über Ihre Kosten.</p>
<div class="glas" style="max-width:720px"><div class="balken">
<div class="b"><span>L/W Ø Bestand</span><span class="s"><i data-w="63%"></i></span><em>3,3</em></div>
<div class="b"><span>L/W Spanne</span><span class="s"><i data-w="77%"></i></span><em>2,4–4,0</em></div>
<div class="b"><span>Erdreich</span><span class="s"><i data-w="100%"></i></span><em>3,6–5,2</em></div></div>
<p class="quelle" style="margin-top:12px">Fraunhofer ISE, „WP-QS im Bestand“, Zwischenergebnis 2024: 22 Luft/Wasser- und 10 Erdreich-Wärmepumpen in Häusern von 1850 bis 2001.</p></div></section>''',
 '<section class="u-teil"><h2 class="rein">Häufige Fragen.</h2>' + faq(
  ('Funktioniert das im Altbau?', 'Der Feldtest des Fraunhofer ISE zeigt: ja, auch in Häusern ab 1850. Entscheidend sind Heizlast, Vorlauftemperatur und eine saubere Einstellung.'),
  ('Wie laut ist das Außengerät?', 'Moderne Geräte sind leise. Wir planen den Standort mit Abstand zum Nachbarn und prüfen die Schallwerte.'),
  ('Brauche ich neue Heizkörper?', 'Nicht immer. Oft reicht es, einzelne Heizkörper in kritischen Räumen zu tauschen. Das zeigt die Heizlast Raum für Raum.')) + '</section>',
 cta()])
S['foerderung'] = ('Förderung · WARMHERZ (Demo)', 'KfW 458 Heizungsförderung, Stand 21.07.2026: Grundförderung, Boni, Deckel, Fristen.', None, 'kfoerder', [
 hero(None, None, 'Förderung · Stand 21.07.2026', 'Bis zu 70 % Zuschuss.', 'Heizungsförderung für Privatpersonen (KfW 458). Wir stellen den Antrag mit Ihnen, bevor der Auftrag unterschrieben wird.', 'kfoerder', '<div class="countdown" id="countdown" style="margin-top:8px"></div><p class="quelle">bis der Klimageschwindigkeitsbonus am 01.02.2027 von 16 auf 12 % sinkt</p>'),
 '''<section class="u-teil"><h2 class="rein">Die Bausteine.</h2><div class="tab-wrap"><table class="tabelle"><tr><th>Baustein</th><th>Satz</th><th>für wen</th></tr>
<tr><td>Grundförderung</td><td><b>30 %</b></td><td>alle</td></tr>
<tr><td>Klimageschwindigkeitsbonus</td><td><b>16 %</b> bis 31.01.2027, dann 12 %, halbjährlich −4 Punkte</td><td>Selbstnutzer, Tausch einer alten Öl-, Gas- oder Kohleheizung</td></tr>
<tr><td>Einkommensbonus</td><td><b>40 / 30 / 10 %</b></td><td>Selbstnutzer bis 30 / 40 / 50 Tsd. € zu versteuerndem Haushaltseinkommen</td></tr>
<tr><td>Deckel</td><td><b>70 %</b> (80 % bei geringem Einkommen)</td><td></td></tr>
<tr><td>Förderfähige Kosten</td><td><b>max. 28.000 €</b></td><td>erste Wohneinheit</td></tr></table></div>
<p class="quelle">Quellen: kfw.de/458, Merkblatt Stand 21.07.2026; cleanthinking.de (Juli 2026). Ein Effizienzbonus ist seit 21.07.2026 nicht mehr aufgeführt. Für Q1/2027 ist ein Wertschöpfungsbonus angekündigt, Details offen. Keine Rechts- oder Steuerberatung.</p></section>''',
 '''<section class="u-teil"><h2 class="rein">Rechnen Sie selbst.</h2><div class="foerder-buehne u-foerder">
<div class="foerder-text"><div id="foerder" class="foerder-regler">
<div class="feld"><label for="fr-kosten">Was kostet Ihre neue Heizung? <output id="fr-kosten-out"></output></label><input id="fr-kosten" type="range" min="15000" max="45000" step="500" value="32000"></div>
<div class="feld"><label>Wohnen Sie selbst im Haus?</label><div class="wahl" id="fr-selbst"><button data-v="1" aria-pressed="true">ja</button><button data-v="0" aria-pressed="false">vermietet</button></div></div>
<div class="feld"><label>Haushaltseinkommen (zu versteuern)</label><div class="wahl" id="fr-eink"><button data-v="30" aria-pressed="false">bis 30 T€</button><button data-v="40" aria-pressed="false">bis 40 T€</button><button data-v="50" aria-pressed="false">bis 50 T€</button><button data-v="hoch" aria-pressed="true">mehr</button></div></div>
</div></div>
<div class="thermo-wrap"><svg class="thermo" viewBox="0 0 160 560" aria-hidden="true"><rect class="rohr" x="52" y="16" width="56" height="440" rx="28"/><g class="teile"><rect id="th-g" x="60" width="40"/><rect id="th-k" x="60" width="40"/><rect id="th-e" x="60" width="40"/></g><circle class="kugel" cx="80" cy="490" r="48"/><g class="striche"></g></svg>
<ul class="thermo-legende" id="fr-teile"></ul><div class="thermo-zahl"><span class="mono">Zuschuss <span id="fr-satz"></span></span><b class="ergebnis" id="fr-zuschuss"></b></div><div class="kostenbalken"><i id="fr-bz"></i><span>Ihr Anteil <b id="fr-eigen"></b></span></div></div>
<p class="quelle foerder-quelle">kfw.de/458, Stand 21.07.2026. Förderfähig max. 28.000 € (1. Wohneinheit), Deckel 70 %, bei geringem Einkommen 80 %. Keine Rechts- oder Steuerberatung.</p>
</div></section>''',
 '<section class="u-teil"><h2 class="rein">Häufige Fragen.</h2>' + faq(
  ('Wann muss der Antrag gestellt werden?', 'Vor dem Auftrag, mit einem Liefer- und Leistungsvertrag mit aufschiebender Bedingung. Wir bereiten das mit Ihnen vor.'),
  ('Gilt das auch für Vermieter?', 'Ja, mit der Grundförderung von 30 %. Die Boni sind an selbst genutztes Wohneigentum gebunden.'),
  ('Was ist mit dem Wertschöpfungsbonus?', 'Er ist für das erste Quartal 2027 angekündigt. Bis die Regeln feststehen, rechnen wir ohne ihn.')) + '</section>',
 cta('Förderung mit Foto-Check klären')])
S['fussbodenheizung'] = ('Fußbodenheizung · WARMHERZ (Demo)', 'Fußbodenheizung nachrüsten: niedrige Vorlauftemperatur, gleichmäßige Wärme, ideal für die Wärmepumpe.', 'b7', 'k7', [
 hero('b7', 'b7t', 'Fußbodenheizung', 'Der ganze Boden ist die Heizung.', 'Gleichmäßig warm von unten, ohne heiße Stellen am Fenster. Und genau die niedrige Vorlauftemperatur, die eine Wärmepumpe mag.', 'k7'),
 '''<section class="u-teil"><h2 class="rein">Warum der Boden besser heizt.</h2><div class="tab-wrap"><table class="tabelle"><tr><th></th><th>Heizkörper (alt)</th><th>Fußbodenheizung</th></tr>
<tr><td>Vorlauftemperatur</td><td>50–55 °C, im Altbau oft mehr</td><td><b>30–35 °C</b></td></tr>
<tr><td>Wärmeverteilung</td><td>warm am Heizkörper, kalt am Boden</td><td><b>gleichmäßig im Raum</b></td></tr>
<tr><td>Passt zur Wärmepumpe</td><td>mit größeren Heizkörpern</td><td><b>ideal</b></td></tr></table></div>
<div class="bildzeile"><figure>{{imgtag:u3:Fußbodenheizungsrohre im Schneckenmuster}}<figcaption>Rohre auf Dämmplatten, danach kommt der Estrich oder das Trockensystem.</figcaption></figure></div></section>''',
 '<section class="u-teil"><h2 class="rein">Häufige Fragen.</h2>' + faq(
  ('Muss dafür der ganze Boden raus?', 'Nicht unbedingt. Es gibt dünne Systeme, die in den alten Estrich gefräst werden. Welche Lösung passt, sehen wir vor Ort.'),
  ('Wie lange dauert das je Raum?', 'Mit Fräsverfahren oft ein bis zwei Tage je Raum, mit neuem Estrich deutlich länger wegen der Trocknung.')) + '</section>',
 cta()])
S['wartung'] = ('Wartung & Notdienst · WARMHERZ (Demo)', 'Jährliche Wartung der Wärmepumpe und Notdienst rund um die Uhr.', 'u5', 'k9', [
 hero('u5', None, 'Wartung & Notdienst', 'Einmal im Jahr. Und nachts, wenn es sein muss.', 'Wir erinnern Sie an die Wartung. Und wenn es um zwei Uhr nachts kalt wird, sind wir da.', 'k9'),
 '''<section class="u-teil"><h2 class="rein">Was wir bei der Wartung prüfen.</h2><ol class="schritte">
<li><h3>Außengerät</h3><p>Lamellen, Ventilator, Kondensatablauf, freie Luftwege.</p></li>
<li><h3>Hydraulik</h3><p>Druck, Filter, Luft im System, Pumpen.</p></li>
<li><h3>Regelung</h3><p>Heizkurve, Fehlerspeicher, Software-Stand.</p></li>
<li><h3>Daten</h3><p>Stromverbrauch und Wärme: Wie gut lief das Jahr?</p></li></ol></section>''',
 cta('Notdienst anrufen', 'tel:+495210000000')])
S['jobs'] = ('Jobs & Ausbildung · WARMHERZ (Demo)', 'Ausbildung zum Anlagenmechaniker SHK, Monteur/in, Quereinstieg, Kundendienst. Bewerben in 60 Sekunden.', 'b8', 'k8', [
 hero('b8', 'b8t', 'Jobs & Ausbildung', 'Hier fehlt noch jemand.', 'Fünf Leute, ein Transporter, jeden Tag ein anderes Haus. Und abends ist es bei den Kunden warm.', 'k8', '<a class="btn" href="#bewerbung">Bewerben in 60 Sekunden</a>'),
 '''<section class="u-teil"><div class="kinetik"><span>Ausbildung</span><span>Feste Crew</span><span>Dienstwagen</span><span>Ab 3.400 €*</span><small>* Beispielwert dieser Demo, echter Betrieb nennt sein Gehalt offen.</small></div></section>''',
 '''<section class="u-teil"><h2 class="rein">Offene Stellen.</h2><div class="raster">
<div class="s6 glas"><h3>Ausbildung Anlagenmechaniker/in SHK</h3><p>3,5 Jahre, Start 1. August. Du lernst Wärmepumpen, Bäder, Hydraulik und Kältetechnik.</p><a class="mehr" href="?stelle=azubi#bewerbung">Bewerben →</a></div>
<div class="s6 glas"><h3>Monteur/in Heizung &amp; Wärmepumpe</h3><p>Feste Crew, eigener Transporter, Weiterbildung Kältetechnik bezahlt.</p><a class="mehr" href="?stelle=monteur#bewerbung">Bewerben →</a></div>
<div class="s6 glas"><h3>Quereinstieg</h3><p>Du kannst anpacken und willst ein Handwerk mit Zukunft? Wir lernen dich an.</p><a class="mehr" href="?stelle=quereinstieg#bewerbung">Bewerben →</a></div>
<div class="s6 glas"><h3>Kundendienst</h3><p>Wartung, Fehlersuche, Notdienst im Wechsel. Tablet statt Papier.</p><a class="mehr" href="?stelle=kundendienst#bewerbung">Bewerben →</a></div></div></section>''',
 '''<section class="u-teil"><h2 class="rein">Ausbildung: was du bekommst.</h2><div class="glas" style="max-width:720px"><div class="balken">
<div class="b"><span>1. Jahr</span><span class="s"><i data-w="71%"></i></span><em>724 €</em></div>
<div class="b"><span>2. Jahr</span><span class="s"><i data-w="84%"></i></span><em>854 €</em></div>
<div class="b"><span>3. Jahr</span><span class="s"><i data-w="96%"></i></span><em>977 €</em></div>
<div class="b"><span>4. Jahr</span><span class="s"><i data-w="100%"></i></span><em>1.014 €</em></div></div>
<p class="quelle" style="margin-top:12px">Gesetzliche Mindestausbildungsvergütung 2026 (BBiG). Der SHK-Tarif NRW liegt darüber und steigt ab 01.03.2026 um 2,95 % (IG Metall NRW).</p></div>
<div class="bildzeile"><figure>{{imgtag:u4:Auszubildende beim Hartlöten an der Übungswand}}<figcaption>Lehrjahr 1: Rohre verbinden an der Übungswand.</figcaption></figure></div></section>''',
 '''<section class="u-teil" id="bewerbung-teil"><h2 class="rein">Bewerben in 60 Sekunden.</h2><div class="glas bewerbung" id="bewerbung">
<div style="display:flex;justify-content:space-between;align-items:center"><b>Drei Fragen, kein Anschreiben</b><span class="uhr">60 s</span></div>
<div class="schritt an"><span>Was willst du machen?</span><div class="wahl"><button data-stelle="azubi">Ausbildung</button><button data-stelle="monteur">Monteur/in</button><button data-stelle="quereinstieg">Quereinstieg</button><button data-stelle="kundendienst">Kundendienst</button></div></div>
<div class="schritt"><span>Erfahrung?</span><div class="wahl"><button data-erf="0">keine</button><button data-erf="1">1–3 Jahre</button><button data-erf="2">mehr</button></div></div>
<div class="schritt"><form style="display:grid;gap:10px"><input type="text" required placeholder="Vorname" aria-label="Vorname"><input type="tel" required placeholder="Handynummer" aria-label="Handynummer"><button class="btn">Abschicken</button></form></div>
<div class="schritt"><b class="gelb">Danke. Geschafft in <span id="bw-zeit"></span>.</b><span>Wir rufen dich innerhalb von 24 Stunden zurück. (Demo: nichts wurde gesendet, im echten Betrieb landet es als Akte in der Werkakte-App.)</span></div></div></section>'''])
S['foto-check'] = ('Foto-Check · WARMHERZ (Demo)', 'Drei bis fünf Fotos schicken, Einschätzung am nächsten Werktag bekommen.', None, 'k9', [
 hero(None, None, 'Foto-Check', 'Foto schicken. Angebot bekommen.', 'Ohne Termin, ohne Formular-Marathon. Fünf Fotos und ein Satz reichen für die erste Einschätzung.', 'k9'),
 '''<section class="u-teil"><div class="raster" style="align-items:start"><div class="s7 glas" id="fotocheck"><form style="display:grid;gap:16px">
<div class="feld"><label>Ihre Fotos (<span id="fc-zahl">0</span> von 5)</label><div class="fotos">
<label style="position:relative"><input type="file" accept="image/*"><span>Heiz-<br>keller</span></label>
<label style="position:relative"><input type="file" accept="image/*"><span>Typen-<br>schild</span></label>
<label style="position:relative"><input type="file" accept="image/*"><span>Heiz-<br>körper</span></label>
<label style="position:relative"><input type="file" accept="image/*"><span>Haus<br>außen</span></label>
<label style="position:relative"><input type="file" accept="image/*"><span>frei</span></label></div></div>
<div class="feld"><label for="fc-text">Was sollen wir wissen?</label><textarea id="fc-text" placeholder="z. B. Ölheizung von 1998, 140 m², Fußbodenheizung im Bad"></textarea></div>
<div class="feld"><label for="fc-tel">Telefon oder E-Mail</label><input id="fc-tel" type="text" required></div>
<button class="btn">Foto-Check senden</button>
<p class="quelle">Demo: Fotos bleiben in Ihrem Browser, nichts wird gesendet. Im echten Betrieb landet die Anfrage als Akte in der Werkakte-App.</p></form>
<div class="fc-danke" hidden><h3 class="gelb">Angekommen.</h3><p>Wir melden uns am nächsten Werktag mit einer ersten Einschätzung und den nächsten Schritten.</p></div></div>
<div class="s5" style="display:grid;gap:14px"><h3>Was wir daraus lesen</h3><div class="fakt"><b>Typenschild</b><span>Alter, Leistung und Art des Kessels.</span></div><div class="fakt"><b>Keller</b><span>Platz für Speicher und Innenmodul, Leitungswege.</span></div><div class="fakt"><b>Heizkörper</b><span>Größe und Bauart, erste Idee zur Vorlauftemperatur.</span></div><div class="fakt"><b>Außen</b><span>Standort fürs Außengerät, Abstand zum Nachbarn.</span></div></div></div></section>'''])
S['impressum'] = ('Impressum · WARMHERZ (Demo)', 'Impressum der Demo-Webseite.', None, 'k1', [
 hero(None, None, 'Impressum', 'Demo-Webseite', 'WARMHERZ ist ein fiktiver Betrieb. Diese Seite ist eine Demo von PROJEKT EX und zeigt, wie die Webseite eines Heizungsbetriebs aussehen kann. Ein echter Betrieb trägt hier Anbieter, Anschrift, Vertretung, Register, Kammer und Aufsichtsbehörde ein.', 'k1')])
S['datenschutz'] = ('Datenschutz · WARMHERZ (Demo)', 'Datenschutzhinweise der Demo-Webseite.', None, 'k1', [
 hero(None, None, 'Datenschutz', 'Was diese Demo speichert.', 'Nichts. Formulare und Foto-Check laufen nur in Ihrem Browser, es wird nichts gesendet. Schriften liegen auf diesem Server. Für die Außentemperatur fragt die Seite open-meteo.com nach dem Wetter in Bielefeld, dabei wird Ihre IP-Adresse an open-meteo übertragen.', 'k1')])

for name, (title, desc, pre, zur, teile) in S.items():
    fm = f'---\ntitle: {title}\ndesc: {desc}\n' + (f'preload: {pre}\n' if pre else '') + 'bodyclass: unter\n---\n'
    open(os.path.join(P, name + '.html'), 'w').write(fm + '<main>\n' + '\n'.join(teile) + '\n</main>\n')
print(len(S), 'Unterseiten-Quellen geschrieben')
