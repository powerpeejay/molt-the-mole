"""Baut aus ../play.html die englische Fassung.

  python portal/build.py

  portal/ho-ho-hop-itch.zip   zum Hochladen bei itch.io oder Newgrounds
  play-en.html                dieselbe Fassung für hopzy.de

play.html bleibt die einzige Quelle. Ändert sich dort ein Text, bricht der Bau ab
und nennt die Stelle, statt still einen deutschen Rest auszuliefern.
"""
import re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
quelle = (ROOT / 'play.html').read_text(encoding='utf-8')

TEXTE = [
    ('<html lang="de">', '<html lang="en">'),
    ('<title>Ho Ho Hop — jetzt spielen</title>', '<title>Ho Ho Hop: play now</title>'),
    ('content="Der Weihnachtsmann ist krank, der Osterhase springt ein. Kostenloses Browserspiel mit einem Knopf: Weich den Zuckerstangen aus, sammle Geschenke und fordere Freunde per Link heraus."',
     'content="Santa called in sick, so the Easter Bunny is covering his shift. Free one-button browser game: dodge candy canes, collect presents and challenge friends with a link."'),
    ('content="Ho Ho Hop: Schaffst du mehr als ich?"', 'content="Ho Ho Hop: can you beat me?"'),
    ('content="Der Weihnachtsmann ist krank. Der Osterhase springt ein. Ein Knopf, kein Download, sofort spielbar."',
     'content="Santa called in sick. The Easter Bunny is covering. One button, no download, play right away."'),
    ('content="de_DE"', 'content="en_US"'),
    ('aria-label="Spielfeld von Ho Ho Hop. Tippen, klicken oder Leertaste zum Hüpfen."', 'aria-label="Ho Ho Hop playing field. Tap, click or press space to hop."'),
    ('aria-label="Ton"', 'aria-label="Sound"'),
    ('Der Weihnachtsmann ist krank.<br>Der Osterhase springt ein.', 'Santa called in sick.<br>The Easter Bunny is covering.'),
    ('id="btn-play">Spielen<', 'id="btn-play">Play<'),
    ('aria-label="Figur wählen"', 'aria-label="Choose a character"'),
    ('aria-label="Seiten"', 'aria-label="Pages"'),
    ('aria-label="Ergebnis"', 'aria-label="Result"'),
    ('id="btn-nochmal">Nochmal<', 'id="btn-nochmal">Again<'),
    ('>Dein Name\n', '>Your name\n'),
    ('placeholder="HASE"', 'placeholder="BUNNY"'),
    ('id="btn-fordern">Freunde herausfordern<', 'id="btn-fordern">Challenge a friend<'),
    ('>Als Bild teilen<', '>Share as image<'),
    ('>Figur wechseln<', '>Change character<'),
    ('>Top 5 weltweit<', '>Top 5 worldwide<'),
    ('>Mich eintragen<', '>Add my score<'),
    ('aria-label="Rechtliches"', 'aria-label="Legal"'),
    ('<p>Kurze Pause</p>', '<p>Paused</p>'),
    ('id="btn-weiter">Weiter<', 'id="btn-weiter">Continue<'),
    ("|| 'JEMAND'", "|| 'SOMEONE'"),
    ("id: 'hase', name: 'Hase'", "id: 'hase', name: 'Bunny'"),
    ("id: 'rudi', name: 'Rudi'", "id: 'rudi', name: 'Rudy'"),
    ("id: 'pingu', name: 'Pingu'", "id: 'pingu', name: 'Waddles'"),
    ("id: 'lebi', name: 'Lebi'", "id: 'lebi', name: 'Ginger'"),
    ("`Türchen ${heute.getDate()}` : 'Strecke des Tages'", "`Advent day ${heute.getDate()}` : 'Daily track'"),
    ("'Fehlzustellung'", "'Lost in the mail'"), ("'Praktikant am Nordpol'", "'North Pole intern'"),
    ("'Geschenke-Azubi'", "'Gift trainee'"), ("'Schornstein-Profi'", "'Chimney pro'"),
    ("'Rentierflüsterer'", "'Reindeer whisperer'"), ("'Vize-Weihnachtsmann'", "'Deputy Santa'"),
    ("'Christkind persönlich'", "'Better than Santa'"),
    ("'Null Punkte. Der Weihnachtsmann hustet vor Lachen.', 'Das ging schneller als ein Adventskalender am 1. Dezember.'",
     "'Zero points. Santa is coughing with laughter.', 'That was over faster than a box of chocolates.'"),
    ("'Zustellung nicht möglich. Nächster Versuch: sofort.'", "'Delivery failed. Next attempt: right now.'"),
    ("'Wir haben Sie leider nicht angetroffen. Die Zuckerstange schon.'", "'Sorry we missed you. The candy cane did not.'"),
    ("'Ihr Paket wurde beim Nachbarn abgegeben. In Einzelteilen.'", "'Your parcel was left with a neighbour. In pieces.'"),
    ("'Vorsicht, zerbrechlich. Zu spät.'", "'Fragile, handle with care. Too late.'"),
    ("'Jetzt braucht die Vertretung auch einen Krankenschein.'", "'Now the stand-in needs a sick note too.'"),
    ("'Zuckerstange geküsst. Sie war nicht interessiert.'", "'Kissed a candy cane. It was not interested.'"),
    ("'Weich gelandet. Trotzdem vorbei.'", "'Soft landing. Still over.'"),
    ("'Der Schnee war tiefer als gedacht.'", "'The snow was deeper than it looked.'"),
    ("'Notlandung im Vorgarten. Paket liegt hinter der Tonne.'", "'Emergency landing. Parcel is behind the bins.'"),
    ("'Schneeengel: 10 von 10. Zustellung: 0 von 10.'", "'Snow angel: 10 out of 10. Delivery: 0 out of 10.'"),
    ('`+1  ${sim.streak}er-Serie`', '`+1  ${sim.streak} in a row`'),
    ("'Unaufhaltsam!'", "'Unstoppable!'"), ("popup('Knapp!'", "popup('Close!'"), ("'Neuer Rekord!'", "'New record!'"),
    ("`${geist.name === 'DU' ? 'Tagesbestwert' : geist.name} überholt!`", "`Passed ${geist.name === 'DU' ? 'your best' : geist.name}!`"),
    ("'Tippen zum Hüpfen' : 'Leertaste oder Klick'", "'Tap to hop' : 'Space or click'"),
    ("'Dein Bestwert'", "'Your best'"),
    ("`Neue Figur freigeschaltet: ${frei.name}! ${frei.id === 'molt' ? 'Das Original, mit dem hier alles anfing.' : 'Wartet unter „Figur wechseln“.'}`",
     "`New character unlocked: ${frei.name}! ${frei.id === 'molt' ? 'The original who started it all.' : 'Find it under “Change character”.'}`"),
    ("'Revanche verschicken' : 'Freunde herausfordern'", "'Send a rematch' : 'Challenge a friend'"),
    ('`Neuer Rekord, vorher ${altRekord}.`', '`New record, was ${altRekord}.`'), ('`Dein Rekord: ${store.best}.`', '`Your record: ${store.best}.`'),
    ('`${erst} Noch ${n[0] - punkte} bis „${n[1]}“.`', '`${erst} “${n[1]}” in ${n[0] - punkte} more.`'),
    ("'dein Tagesbestwert'", "'your best today'"),
    ('`Neuer Tagesbestwert, ${diff} mehr als vorher.` : `Gewonnen! Du ${punkte}, ${wer} ${geist.score}.`', '`New best today, up by ${diff}.` : `You win! You ${punkte}, ${wer} ${geist.score}.`'),
    ("`Gleichstand mit ${geist.name === 'DU' ? 'deinem Tagesbestwert' : wer}. Das schreit nach noch einem Versuch.`", "`A tie with ${wer}. That calls for another go.`"),
    ('`Noch ${-diff} bis zu deinem Tagesbestwert.` : `${wer} liegt ${-diff} vorn. Gleiche Strecke, neuer Versuch?`', '`${-diff} short of your best today.` : `${wer} is ${-diff} ahead. Same track, another go?`'),
    ("|| 'HASE'", "|| 'BUNNY'"),
    # Insiderwitz für die Familie, außerhalb unverständlich
    ("  if (name.includes('96')) { setze('name-fehler', 'Liebe Bittners, das ist in diesem Spiel eine verbotene Zahl :-)'); $('name').focus(); return null; }\n", ''),
    ('`Rekord ${store.best}. `', '`Record ${store.best}. `'),
    ('`${rek}Noch ${n.ab - store.geschenke} Geschenke bis zur nächsten Figur.` : `${rek}Alle Figuren gefunden.`',
     "`${rek}${n.ab - store.geschenke} more ${n.ab - store.geschenke === 1 ? 'present' : 'presents'} to the next character.` : `${rek}All characters found.`"),
    ('`Gesperrt, ab ${f.ab} Geschenken`', '`Locked, needs ${f.ab} presents`'),
    ('`Diese Figur gibt es ab ${f.ab} Geschenken. Du hast ${store.geschenke}.`', '`Unlocks at ${f.ab} presents. You have ${store.geschenke}.`'),
    ('`${duell.name} fordert dich heraus`', '`${duell.name} challenges you`'),
    ('`${duell.score} Punkte zu schlagen. Gleiche Strecke, und der Geist von ${duell.name} fliegt mit.`', '`Score to beat: ${duell.score}. Same track, with ${duell.name} flying along as a ghost.`'),
    ("duell ? 'Annehmen' : 'Spielen'", "duell ? 'Accept' : 'Play'"), ("'Lieber frei spielen'", "'Play solo instead'"),
    ('`Revanche, ${duell.name}! 🐰🎅 Du ${duell.score}, ich ${p}. Mein Geist wartet auf dich:`', '`Rematch, ${duell.name}! 🐰🎅 You ${duell.score}, me ${p}. My ghost is waiting:`'),
    ('`🎄 ${TAG_NAME} bei Ho Ho Hop: ${p} Punkte, Rang „${rangVon(p)}“. Schaffst du mehr? Mein Geist fliegt mit:`', '`🎄 ${TAG_NAME} in Ho Ho Hop: ${p} points, rank “${rangVon(p)}”. Can you beat it? Race my ghost:`'),
    ('`🐰🎅 Der Weihnachtsmann ist krank, ich spring ein: ${p} Punkte bei Ho Ho Hop. Schaffst du mehr? Mein Geist fliegt mit:`', '`🐰🎅 Santa called in sick, so I am covering: ${p} points in Ho Ho Hop. Can you beat it? Race my ghost:`'),
    ("'Kopiert. Jetzt in WhatsApp oder eine Mail einfügen.' : 'Kopieren hat nicht geklappt. Versuch es mit „Als Bild teilen“.'", "'Copied. Now paste it into a chat.' : 'Copying failed. Try “Share as image” instead.'"),
    ('`${name}: Schaffst du mehr?`', '`${name}: beat this!`'),
    ("'Bild gespeichert.'", "'Image saved.'"), ("'Eingetragen.'", "'Score added.'"),
    ('`${name} steht schon mit ${schon.score} in der Liste.`', '`${name} is already listed with ${schon.score}.`'),
    ("'Die Bestenliste antwortet gerade nicht. Bitte später nochmal.'", "'The leaderboard is not responding. Please try again later.'"),
    ("'Dieser Herausforderungs-Link ist unvollständig. Frei spielen geht trotzdem.'", "'This challenge link is incomplete. You can still play solo.'"),
]
MENUE_LINKS = '<a href="impressum.html">Impressum</a>\n    <a href="datenschutz.html">Datenschutz</a>'

def tausche(t, alt, neu, anzahl=1):
    if t.count(alt) != anzahl:
        raise SystemExit(f'{t.count(alt)}x statt {anzahl}x gefunden: {alt[:100]}')
    return t.replace(alt, neu)

def uebersetze(t):
    for alt, neu in TEXTE:
        t = tausche(t, alt, neu)
    t = tausche(t, MENUE_LINKS, '<a href="impressum.html">Legal notice</a>\n    <a href="datenschutz.html">Privacy</a>', 2)
    return t.replace("'DU'", "'YOU'")

def fuer_hopzy(t):
    return t.replace('https://www.hopzy.de/play.html', 'https://www.hopzy.de/play-en.html')

def fuer_portal(t):
    # Kopfdaten für Suchmaschinen und App-Symbol gehören zu hopzy.de, nicht in den Rahmen eines Portals
    t = re.sub(r'<(?:link rel="(?:canonical|manifest|apple-touch-icon)"|meta (?:property="og:|name="twitter:))[^>]*>\n', '', t)
    t = re.sub(r'<a href="((?:index|impressum|datenschutz)\.html)">', r'<a href="https://www.hopzy.de/\1" target="_blank" rel="noopener">', t)
    # Im Rahmen zeigt location auf den Dateiserver des Portals: Duelle laufen deshalb immer auf hopzy.de
    t = tausche(t, "  const basis = location.protocol === 'file:' ? 'https://www.hopzy.de/play.html' : location.origin + location.pathname;\n  return `${basis}#d=", "  return `${duellSeite}#d=")
    t = tausche(t, 'function duellLink(name) {', """let duellSeite = 'https://www.hopzy.de/play.html';
// Englische Seite nehmen, sobald es sie auf hopzy.de gibt
fetch('https://www.hopzy.de/play-en.html', { method: 'HEAD' }).then(r => { if (r.ok) duellSeite = r.url; }).catch(() => {});
function duellLink(name) {""")
    # Portale können Teilen und Zwischenablage sperren. Dann den Text zum Selbstkopieren zeigen
    t = tausche(t, "  toast(await kopiere(text) ?", """  const ok = await kopiere(text);
  zeigeZumKopieren(ok ? '' : text);
  toast(ok ?""")
    t = tausche(t, "'Copying failed. Try “Share as image” instead.'", "'Please copy the link by hand.'")
    return tausche(t, 'async function fordereHeraus() {', """function zeigeZumKopieren(text) {
  let feld = $('kopierfeld');
  if (!feld) {
    feld = document.createElement('textarea');
    feld.id = 'kopierfeld'; feld.readOnly = true; feld.rows = 4;
    feld.setAttribute('aria-label', 'Challenge text to copy');
    feld.style.cssText = 'width:100%;margin-top:10px;padding:8px;font:inherit;font-size:13px;border:3px solid var(--nacht);border-radius:0;user-select:text;-webkit-user-select:text';
    $('teilen').append(feld);
  }
  feld.hidden = !text; feld.value = text;
  if (text) { feld.focus(); feld.select(); }
}
async function fordereHeraus() {""")

def pruefe(t, name):
    ohne = re.sub(r'<style>.*?</style>|<!--.*?-->|/\*.*?\*/', '', t, flags=re.S)
    ohne = re.sub(r'(?m)(^|\s)//.*$', '', ohne)
    rest = [z.strip()[:140] for z in ohne.splitlines() if 'A-ZÄÖÜẞ0-9' not in z and re.search(r'[äöüßÄÖÜ„]|\b(Punkte|Spiel|Freunde|Geschenke?n?|Dein|Neue[rs]?|Rekord|und|nicht)\b', z)]
    if rest:
        raise SystemExit(f'Deutscher Rest in {name}:\n' + '\n'.join(rest))

englisch = uebersetze(quelle)
web, portal = fuer_hopzy(englisch), fuer_portal(englisch)
pruefe(web, 'play-en.html'); pruefe(portal, 'Portal')
if 'location.origin' in portal:
    raise SystemExit('Portal-Fassung baut noch Links aus der eigenen Adresse')

(ROOT / 'play-en.html').write_text(web, encoding='utf-8', newline='\n')
ziel = ROOT / 'portal' / 'ho-ho-hop-itch.zip'
dateien = sorted(set(re.findall(r'\./(assets/[\w./-]+)', portal)))
with zipfile.ZipFile(ziel, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('index.html', portal)
    for d in dateien:
        z.write(ROOT / d, d)
print(ziel.name, ziel.stat().st_size // 1024, 'KB:', ['index.html', *dateien])
