# Ho Ho Hop 🎅🐰

Santa is sick. The Easter bunny is filling in.

A one-button browser game: hop between candy canes, grab presents, smash through everything with a star, and watch dusk turn into northern lights and Christmas morning.

**Play it → [hopzy.de](https://hopzy.de)** (the Easter edition lives on at [/ostern.html](https://www.hopzy.de/ostern.html))

---

Vanilla HTML5 Canvas. No frameworks, no build tools, no dependencies, one HTML file. Sprites are character arrays, the music is three public-domain carols synthesised in the browser.

**The fun part:** every run can be shared as a link, and your friend races your ghost on the same track. There is no server involved. The simulation is deterministic, so a seed plus the frame numbers of your taps is enough to replay a whole flight. That fits into about a hundred characters after the `#`. If you change physics or track generation in the `core` script of `play.html`, bump `REPLAY_VERSION`, otherwise old links replay wrongly.

Originally started as "Molt the Mole", a robot mole navigating server racks underground (tag `v1-original-mole`). He is still in there. You need 100 presents to wake him up.

---

## Status

Das Spiel ist fertig und läuft. Es gibt keine Werbung, kein Tracking, keine Analyse-Tools — die Seiten laden nur HTML, CSS und lokale Schriften.

**August 2026:** Der Versuch, die Seite über Google AdSense zu monetarisieren, ist eingestellt. Nach zwei Ablehnungen wegen „Low value content“ war die Seite zwar inhaltlich deutlich besser aufgestellt (Rechtsseiten, komplett deutsch, vier technische Deep-Dives), aber die Rechnung ging nicht auf: ohne nennenswerten Traffic hätten Anzeigen nie mehr als ein paar Euro gebracht — bei erheblichem Restaufwand. Die Begründung steht ausfuehrlich im [Devlog](https://www.hopzy.de/devlog.html).

Dabei entfernt: AdSense-Skript, `ads.txt`, Consent-Management (Google Privacy & Messaging) samt Cookie-Einstellungen im Footer, AdSense- und Consent-Abschnitte der Datenschutzerklärung. Außerdem zwei echte Bugs behoben — fehlender Impressum-Link auf `play.html` und 2,9 MB Audio-Preload bei jedem Spielaufruf (`bgMusic.preload = 'none'`).

### Was bleibt

- Impressum und Datenschutzerklärung (unabhängig von Werbung nötig)
- `robots.txt` und `sitemap.xml`
- Vier technische Artikel + Pillar-Artikel, Devlog, Tipps, Technik-Seite (die Artikel beschreiben den Code der Osterversion in `ostern.html`)
- Search-Console-Property `hopzy.de` — der TXT-Eintrag bei checkdomain muss bestehen bleiben, solange die Property genutzt wird

### Offen, aber unverbindlich

- Artikel 5 „Pixel-Art ohne Bilddateien: Sprites als Zeichen-Arrays rendern“
- Artikel 6 „Browser-Game kostenlos hosten: GitHub Pages, Custom Domain, Stolperfallen“

Kein Zeitplan, keine Checkliste — wird geschrieben, wenn Lust da ist.

### Bestenliste

Das Spiel zeigt die Bestenliste nur, wenn die Supabase-Datenbank antwortet. Am 24.12.2026 war das Projekt nicht erreichbar (Hostname existiert nicht mehr, vermutlich wegen Inaktivität pausiert). Im Supabase-Dashboard reaktivieren, dann erscheint sie von selbst wieder. Gewertet werden Einträge ab dem 15. November der laufenden Saison.

### Bekanntes Ärgernis

GitHub-Pages-Build hängt gelegentlich bei „building“. Fix:

```bash
gh api -X POST repos/powerpeejay/molt-the-mole/pages/builds
```

---

*A product guy experimenting with Claude Code. Pure fun.*
