# pdc-darts-web-app

**Darts-Zentrale**: inoffizielle Fan-App auf Deutsch zu PDC und PDC Europe, ohne Verbindung zu den Verbänden.

Sie zeigt Spiele der letzten 2 und nächsten 7 Tage, Live-Stände, TV-Zeiten, Termine mit Ort, Ticketpreisen und Bestelllink, Preisgelder je Runde, Turnierbäume laufender Events mit möglichen Paarungen, Ranglisten, Spielerstatistiken, News sowie Favoriten.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `index.html` | Die ganze App: HTML, CSS und JavaScript ohne Build-Schritt |
| `daten/feed/` | Datenstand vom 25.12.2026: Spiele, Events, Termine und Tickets, Ranglisten, News |
| `daten/players/` | 70 Spielerprofile |
| `icon.js` | Erzeugt `icon.svg`, `icon*.png` und `thumb.png` (`node icon.js`, braucht Playwright) |
| `test/test.js` | Browsertest mit simulierter Datenbank und Websuche (`node test/test.js`, braucht Playwright) |
| `test/rangliste.js` | Prüft, welche Ranglisten beim Aktualisieren übernommen werden |
| `test/live.js` | Prüft den Live-Reiter und den Schutz vor verwechselten Partien |
| `test/preisgeld.js` | Prüft die Preisgeldseite |
| `test/reload.js` | Prüft Aktualisieren-Knopf und Herunterziehen |
| `test/menue.js` | Prüft Leiste unten, „Mehr“ und obere Leiste |
| `test/baum.js` | Prüft den Turnierbaum: Aufstieg der Sieger, mögliche Gegner, Aktualisieren |
| `test/zeiten.js` | Prüft, dass ein Session-Beginn keine Einzelzeiten überschreibt |
| `werkzeuge/` | Einmal-Skripte, mit denen der Datenstand entstand |

## Betrieb

Die App läuft als Artefakt auf claude.ai und nutzt dort Datenbank (`db`), Websuche (`sample`), Nutzerkennung (`user`) und Desktop-Icon (`desktop`). Direkt im Browser oder auf GitHub Pages geöffnet erscheint nur die Oberfläche ohne Daten; die JSON-Dateien liest sie nicht selbst ein.

Die laufenden Daten liegen in der Datenbank des Artefakts, `daten/` ist nur ein Ausgangsstand. Favoriten speichert die App je Profil im Browser des Geräts (`localStorage`). Benachrichtigungen gibt es nur für den Eigentümer des Artefakts; sind sie in einem Profil an, liegt eine Kopie der Spielernamen privat in seinem Konto. Die Benachrichtigungen verschickt eine geplante Aufgabe in Claude, nicht dieser Code.

## Skripte in `werkzeuge/`

- `termine-auslesen.py` liest gespeicherte Turnierseiten der PDC Europe (`e-*.html`) im aktuellen Ordner und schreibt `../cal.json`.
- `daten-bauen.py` braucht gespeicherte Seiten in `raw/`, die Einzelaufstellungen in `bd.json` und einen Ordner `db/`. Diese Rohdaten sind nicht enthalten. Spielplan, TV-Zeiten und News stehen fest im Skript.

## Quellen

dartsrankings.com, pdc-europe.tv und Websuche; die Quellen stehen jeweils in den JSON-Dateien. Alle Angaben ohne Gewähr.
