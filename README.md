# Easter Hop 🐣

A little browser game where you guide an Easter bunny through a spring meadow — hopping between white picket fences, dodging gaps, watching the world bloom from spring to summer.

**Play it → [hopzy.de](https://hopzy.de)**

---

Built in vanilla HTML5 Canvas with no frameworks, no build tools, no dependencies. Just one HTML file and a lot of `ctx.fillRect()`.

Features a global top-3 leaderboard (via Supabase), fireworks every 10 fences, and a world that slowly transitions from spring pastels to golden summer as your score climbs.

Originally started as "Molt the Mole" — a robot mole navigating server racks underground. Easter 2026 seemed like a good reason to redecorate.

---

## Status

Das Spiel ist fertig und läuft. Es gibt keine Werbung, kein Tracking, keine Analyse-Tools — die Seiten laden nur HTML, CSS und lokale Schriften.

**August 2026:** Der Versuch, die Seite über Google AdSense zu monetarisieren, ist eingestellt. Nach zwei Ablehnungen wegen „Low value content“ war die Seite zwar inhaltlich deutlich besser aufgestellt (Rechtsseiten, komplett deutsch, vier technische Deep-Dives), aber die Rechnung ging nicht auf: ohne nennenswerten Traffic hätten Anzeigen nie mehr als ein paar Euro gebracht — bei erheblichem Restaufwand. Die Begründung steht ausfuehrlich im [Devlog](https://www.hopzy.de/devlog.html).

Dabei entfernt: AdSense-Skript, `ads.txt`, Consent-Management (Google Privacy & Messaging) samt Cookie-Einstellungen im Footer, AdSense- und Consent-Abschnitte der Datenschutzerklärung. Außerdem zwei echte Bugs behoben — fehlender Impressum-Link auf `play.html` und 2,9 MB Audio-Preload bei jedem Spielaufruf (`bgMusic.preload = 'none'`).

### Was bleibt

- Impressum und Datenschutzerklärung (unabhängig von Werbung nötig)
- `robots.txt` und `sitemap.xml`
- Vier technische Artikel + Pillar-Artikel, Devlog, Tipps, Technik-Seite
- Search-Console-Property `hopzy.de` — der TXT-Eintrag bei checkdomain muss bestehen bleiben, solange die Property genutzt wird

### Offen, aber unverbindlich

- Artikel 5 „Pixel-Art ohne Bilddateien: Sprites als Zeichen-Arrays rendern“
- Artikel 6 „Browser-Game kostenlos hosten: GitHub Pages, Custom Domain, Stolperfallen“

Kein Zeitplan, keine Checkliste — wird geschrieben, wenn Lust da ist.

### Bekanntes Ärgernis

GitHub-Pages-Build hängt gelegentlich bei „building“. Fix:

```bash
gh api -X POST repos/powerpeejay/molt-the-mole/pages/builds
```

---

*A product guy experimenting with Claude Code. Pure fun.*
