# FML-Racekalender – Projektgedächtnis

Motorsport-Rennkalender als Web-App (PWA) für Flo. **Vor jeder Arbeit diese Datei und `README.md` lesen.**
Am Ende jeder Arbeitssitzung diese Datei aktualisieren (Stand, Entscheidungen, offene Punkte) und mit committen.

- Repo: `langflo163/FML-Racekalender` – **öffentlich** (bewusst, wegen GitHub Pages)
- Live: https://langflo163.github.io/FML-Racekalender/ (GitHub Pages, Branch `main`, Ordner `/`)
- Läuft auf iPhone, iPad, Android, PC; als App auf dem Home-Bildschirm installiert

## Feste Regeln

- Antworten auf Deutsch, kurz und klar. **Nicht raten** – nur eintragen, was eine Quelle belegt; Unsicheres als `note`.
- **Repo ist öffentlich:** nie echte E-Mail-Adressen, private Daten oder Inhalte aus dem privaten Repo `FML-Github` hier ablegen.
  Commits immer mit `Florian Lang <langflo163@users.noreply.github.com>` (Historie wurde am 10.10.2026 bereinigt).
- **Keine Logos/fremden Bilder** von Serien, Sendern oder Strecken (rechtlich). Nur Namen, Termine, eigene Farben.
  Eigenes FML-Branding ist erlaubt: rote F-M-L-Kacheln (aus FML-ScreenView) im Header, App-Icon = roter Kalender mit „FML“ + Zielflaggen-Streifen.
- Optik: flach, Rot/Weiß/Schwarz (#d71920), Hell/Dunkel-Modus, keine Verläufe.
- Nach Änderungen an `index.html`/Icons: `CACHE`-Version in `sw.js` hochzählen (aktuell `rk-v13`), sonst sehen Geräte die alte Version.
- Vor dem Push lokal testen (Playwright/Chromium im Container, `python3 -m http.server`).

## Inhalt / Entscheidungen

- **Serien:** F1, Formel E, DTM, NLS, 24h Nürburgring (ab 2027 „ADAC 24h Nürburgring Serie“), WEC, ELMS, IMSA,
  GT World Challenge Europe, Intercontinental GT, 24H Series, IndyCar, NASCAR Cup (nur Cup), MotoGP, Moto2, Moto3,
  Superbike-WM, Truck-EM (ETRC), eNASCAR (Coca-Cola iRacing Series – Sim-Rennen, Di-Nacht; dt. Kommentar auf YouTube @BSCOMPETITION, Hinweis von Flo),
  FIA GT World Cup Macau (`macau`, seit 21.11.2026 – Einzelevent im November, live auf ORF Sport+ mit dt. Kommentar laut tv.ORF.at).
- **Aufnahmekriterium:** nur Serien/Sessions, die **live mit deutschem Kommentar** laufen.
  Bewusst nicht aufgenommen: Supercars (kein dt. Kommentar gefunden), IDM (nicht belegt).
  Bei ELMS, IGTC, 24H Series ist dt. Kommentar nicht belegt (eher Englisch) – Flo kann sie in der App ausschalten.
- **Pro Termin:** Datum, Uhrzeit in deutscher Zeit, wo auf Deutsch zu sehen. Qualifyings und Sprints immer mit dabei
  (auch bei Langstrecken-/24h-Rennen), **kein** Schalter dafür.
- **Sender von Flo** (`k: "mine"`, grün): SRF (SRF zwei / SRF info), ORF, ServusTV/ServusTV On, Sportdigital1+, Motorvision TV/Motorvision+.
  Danach kostenlos inkl. YouTube mit dt. Kommentar und DF1 (`free`, blau), dann Abo (`pay`, grau).
  **Sky immer als letzte Option** (Flo 13.10.): läuft eine Serie/Session bei Sky/WOW, wird Sky eingetragen; App (`tvRank` in `index.html`) und Instagram (`tv_names`) sortieren Sky automatisch ganz ans Ende. Laut sky.de 2026: F1, MotoGP/Moto2/Moto3, IndyCar, GTWC Europe (nur ausgewählte Rennen, u. a. 24h Spa). F1 schaut er bei SRF oder ORF/ServusTV.
- **Ansichten:** Nächste (Countdown), Wochenende (Heute | Wochenende, Zeitstrahl, LIVE-Markierung, Überschneidungs-Hinweis),
  Kalender (Monat), Serien (Schalter zum Ausblenden je Serie, pro Gerät gespeichert).
- **Detailansicht** beim Antippen eines Termins: alle Sessions des Wochenendes, Sender mit Direktlinks (`LINKS` in `index.html`),
  Meisterschaftsstand aus `data/standings.json`. Normale Serien komplette Tabelle; Multiclass nur Top 5 der vier höchsten Klassen.
- **Dauer** eines Termins mit Uhrzeit (25.10.): `dur` am Termin → Quali/Sprint 1 h → Richtwert `dur` der Serie (F1 2, FE 1, DTM 1, NLS 4, IMSA 2,75, WEC 6, ELMS 4, GTWC 3/Sprint 1, IGTC 6, 24H Series 12, IndyCar 2, NASCAR 3,5, MotoGP/Moto2/Moto3/WorldSBK/Truck 0,75, eNASCAR 2) → 2,5 h. Langstrecken mit eigener Länge (24h, 12h, 10h, Indy 500, Coca-Cola 600 …) haben `dur` am Termin. Gleiche Logik in `make_post.py` (`dur_h`).
- **F1-Trainings** (Flo 30.10.): `"type": "fp"`, `"n"`: 1–3, Dauer 1 h. Nur in der App; `collect()` in `make_post.py` überspringt `fp` → nicht auf Instagram/Facebook. 2026 ab Mexiko eingetragen (Quelle f1calendar.com), Sender nur Sky / WOW (Free-TV der Trainings nicht geprüft). Montags-Update pflegt Trainings für die nächsten 4 Wochen.
- **„Läuft gerade“** (25.10.): oben in „Nächste“ alle laufenden Termine (mit „bis ca.“), darunter Countdown zum nächsten noch nicht gestarteten Termin.
- Von Flo **abgelehnt** (nicht bauen): Kalender-Abo .ics (vorerst), Termine merken/Stern, Ergebnisse vergangener Rennen,
  Sender-Filter, Suche, Streckeninfo, Push direkt aus der App.

## Statistik

- GoatCounter (cookielos, keine IPs), Account `fml-rennkalender` → Statistik unter https://fml-rennkalender.goatcounter.com (Login nur Flo).
  Zählt Seitenaufrufe + Tab-Wechsel als Events. Datenschutzhinweis per Link im Footer (`openInfo()` in `index.html`).

## Instagram @fmlrennkalender (aktiv seit 12.10.2026)

- Montag 9:00 Karussell Wochenübersicht (Mo–So), Montag 18:00 dieselbe Übersicht als **Reel** (Modus `weekreel`, Flo-Wunsch 13.10.), Freitag 12:00 **Reel** Wochenende (Fr–So, 9:16, ohne Ton),
  täglich 8:00 **Story** „Heute live“ (nur an Renntagen; bereits beendete Sessions weg, Nachtrennen vor 8:00 des Folgetags
  stehen schon in der Story des Vortags mit „Nacht auf …“ – Flo-Wunsch). Voll automatisch, Design von Flo freigegeben.
- Tests am 12.10.: Karussell, Reel, Story erfolgreich gepostet (Creator-Konto reicht auch für Storys).
- Info-Post „So läuft's hier“ am 12.10. gepostet (`insta/info_post.py`, Ordner `posts/info-zeiten`). Fertigen Ordner posten: test.json {"mode": "existing", "folder": "posts/…", "publish": true}.
- **Bonus-Storys an rennfreien Tagen um 11:40** (Flo-Wunsch 13.10.; eigener Modus `bonus`, Cron 9:40/10:40 UTC; nur wenn heute kein Renntag inkl. Nachtrennen; `story` läuft nur 8:00–11:40) (`insta/free_story.py`, Zeit/Schalter `bonus` in `insta/config.json`, **aktiv seit 12.10.2026**, Entwürfe von Flo freigegeben):
  max. 1 Story/Tag (Renntag = nur „Heute live“), max. 2 Bonus-Storys/Woche. Priorität: Titel entschieden (nur am 1. Werktag Mo–Fr nach
  Entscheidung, sonst entfällt; zählt nicht zum Wochenlimit) → Neu im Kalender (neue Saison einer Serie erkannt, Warteschlange in
  `insta/state.json`) → Saisonfinale/-start, Zeitumstellung → Heimrennen (DE/AT), Doppel-Wochenende, neue Strecke (`"new": true` am Termin),
  Winterpause (≥10 Serien 30 Tage ohne Rennen, max. alle 21 Tage) → Countdown zu Highlights (`insta/highlights.json`). Countdown/Saisonstart: **jede Veranstaltung max. 1× (Key `event:sid:datum`), höchstens 14 Tage vorher** (Flo-Wunsch, nicht übertreiben)
  → „Serie fehlt?“ (alle 14 Tage). Titel braucht `standings[sid].champion = {name, title, team?, date}` (pflegen die Claude-Updates).
- **Sonntag 20:00 Saisonkalender** (Flo 08.11.): je Sonntag EIN Karussell mit dem kompletten Kalender einer Serie (nur Datum/Wochentag/Strecke; `insta/season_post.py`, Modus `season`, Cron 18:05/19:05 UTC So). Nur Serien mit `"complete": [Jahr]` an der Serie in `races.json` (setzt das Montags-Update erst, wenn der offizielle Kalender vollständig ist – nicht raten); bereits gepostete in `insta/state.json` `season_posted`. Reihenfolge nach Größe (`TAG_SERIES`). Ist keine Serie komplett → Sonntag ohne Post. Erster Post: NASCAR 2027 am 08.11. von Hand (`posts/saison-nas-2027`, von Flo freigegeben).
- **Hashtags** (13.10., Flo: max. Reichweite): Instagram erlaubt seit Dez. 2025 nur 5 → `#motorsport #racing` + 3 größte Serien im Post (`TAG_SERIES` in `make_post.py`, Reihenfolge = Größe), sonst Auffüller. Storys haben keine Hashtags (API kann keine Sticker).
- **Bildunterschrift** (Karussell/Reels, von Flo freigegeben 13.10.): Frage unter dem Titel („Welches Rennen schaust du …? 👇“) + „Mit dabei:“ max. 2 offizielle Accounts (`HANDLES` in `make_post.py`, nur über offizielle Website belegt; DTM/WorldSBK nicht belegt → keine Erwähnung).
- **Alt-Text** je Karussell-Bild (`alt.json`, `post.py` postet ohne, falls API ablehnt).
- Testpost auslösen: `insta/test.json` ändern und pushen ({"mode": week|weekend|story, "date", "publish": true}).
- Umsetzung **ohne Claude-Läufe**: GitHub Action `.github/workflows/instagram.yml` → `insta/gate.py` (Zeitplan, `insta/config.json`,
  `enabled`) → `insta/make_post.py` (Bilder 1080×1350 JPEG + `caption.txt` aus `races.json`, Playwright) → Commit nach `posts/`
  → `insta/post.py` (offizielle Instagram API mit Instagram Login, Bilder per raw.githubusercontent.com-URL).
- Secret im Repo: `IG_TOKEN` (von Flo eingetragen; nie ausgeben/loggen). Konto-ID holt `post.py` selbst über `/me` (`IG_USER_ID` war falsch, wird nicht genutzt). `GH_PAT` (fine-grained, nur dieses Repo, Secrets read/write; von Flo am 12.10. eingetragen, läuft nach max. 1 Jahr ab → dann erneuern) für automatisches Speichern
  eines erneuerten Tokens. Token-Verlängerung mittwochs per Workflow (60-Tage-Token).
- Meta-App: Typ Business, Produkt Instagram, Standard Access (eigener Account, kein App Review). Instagram-Account ist Creator-Konto.
- Manuell testen: Actions → „Instagram-Posts“ → Run workflow (mode week/weekend, publish false = nur Bilder).

## Facebook-Seite „FML Rennkalender“ (seit 22.10.2026)

- Seite angelegt und mit @fmlrennkalender verknüpft (liegt in einem Business-Portfolio → Token braucht `business_management`).
- Meta-App „FML Rennkalender Poster“ hat zusätzlich „API-Einrichtung mit Facebook-Login“. Secrets: `FB_APP_ID`, `FB_APP_SECRET`,
  `FB_USER_TOKEN` (60 Tage, Verlängerung noch bauen), `FB_PAGE_TOKEN` (läuft nicht ab), `FB_PAGE_ID`, `FB_IG_ID`.
  Neu holen: Graph API Explorer → User Token mit pages_show_list, pages_read_engagement, pages_manage_posts, instagram_basic,
  instagram_manage_insights, business_management → Secret `FB_SHORT_TOKEN` → `insta/fb_setup.json` ändern/pushen (`fb-setup.yml`).
- `fb-check.yml` (nur lesend, `insta/fb_check.json`): Seiten-Token + Business Discovery am 22.10. erfolgreich getestet (@nascar, @fiawec_official).
- Geplant (Flo 21./22.10.): Insta-Posts auch auf Facebook; Threads; täglicher Like-/Kommentar-Spickzettel (Business Discovery,
  Kommentarvorschläge, nicht im öffentlichen Repo). TikTok/YouTube Shorts erst manuell testen (API ohne Audit nur privat).
  Automatisches Liken abgelehnt (gegen Instagram-Regeln, Sperrrisiko).
- **TikTok pausiert** (Flo 30.10.): Schritt „Reel für TikTok bereitlegen“ in `instagram.yml` mit `if: false` aus; `insta/tiktok_page.py` + `posts/neu/` bleiben für später.

## Automatische Updates (geplante Aufgaben in Claude, ohne Rückfragen, mit Push)

| Aufgabe | Wann | Was |
|---|---|---|
| „Rennkalender aktualisieren“ | Montag 5:48 | Tabellen aller Rennen seit Freitag inkl. Nacht auf Montag + neue/geänderte Saisonkalender + Startzeiten/Sessions/Sender der nächsten 4 Wochen |
| „Rennkalender Tages-Check“ | Di–So 5:50 | Nur Tabellen der Serien, deren Rennen seit dem letzten Lauf (gestern 5:50) **zu Ende** ging – auch Nachtrennen vor 5:50 (Rennende = start + dur/2,5 h/1 h; Flo-Wunsch 14.10.); fehlt `asof` noch (Ergebnis nicht veröffentlicht), holt der nächste Lauf es nach (bis 3 Tage). Ohne beendete Rennen sofort Ende ohne Websuche |

Sparsam ausgelegt (Flo-Wunsch 11.10.): kein kompletter Neu-Abgleich aller Serien mehr. Kurzfristige Zeitänderungen innerhalb der Woche
werden erst am nächsten Montag erkannt.

Beide ändern nur `data/races.json` und `data/standings.json`. Bei neuen Serien/Regeln die Prompts beider Aufgaben mit anpassen.

## Stand 14.11.2026 – Heimserver als Taktgeber

- **Heimserver startet die Posts zur exakten Uhrzeit** (Flo 14.11., läuft seit 14.11. 21:04, Testlauf ok): systemd-Timer `rennkalender-start.timer` auf dem Heimserver
  ruft `rennkalender-takt.py starten` → `workflow_dispatch` von `instagram.yml` mit `mode` leer + `quelle=Heimserver`
  (= wie ein geplanter Lauf, gate.py entscheidet). Termine = config.json, je +15 min zweiter Versuch. Bilder/Posten bleiben bei GitHub,
  **GitHub-Crons bleiben als Reserve**. Skript + Einrichtung im privaten Repo `FML-Github/FML-Heimserver/skripte/` (Skript 18).
  Token: fine-grained PAT nur dieses Repo, **Actions: Read and write** (+ Metadata read), liegt nur auf dem Server (`/etc/rennkalender/github-token`).
- **Doppel-Posts ausgeschlossen:** concurrency `instagram` (nur ein Lauf gleichzeitig) + Checkout jetzt `ref: main` (wartender Lauf sieht
  den Commit des vorherigen) + Merkliste `posts/<datum>-<modus>` in gate.py.
- Fix: manueller Lauf mit `publish=false` schreibt jetzt nach `posts/test-…` (blockierte vorher den echten Post des Tages).
- Status für spätere Dashboard-Kachel: `/srv/heimserver/rennkalender/status.json` (letzter Post, nächster Termin, letzter Start), alle 10 min.
- **App wird nicht mehr beworben** (Flo 14.11.): bleibt online (GitHub Pages), aber kein App-Link/-Hinweis mehr in Bildunterschriften, Bildern, Storys, Saisonkalender und Facebook. Profile (Insta-Bio, FB-Website, TikTok) passt Flo selbst an. Alter Info-Post (12.10., angepinnt) erwähnt die App noch → **neuer Info-Post** `posts/info-zeiten-2` (von Flo freigegeben) geht **So 15.11. 8:00** raus (bei Renntag 11:30) über `once` in `insta/config.json` (gate.py `once_due()`, erledigt → state.json `once_done`). Am 15.11. 8:00 gepostet; Flo hat ihn angepinnt und den alten gelöst (17.11.).

## Stand 04.12.2026

- **Keine leeren Posts** (Flo 04.12.): Wochen-Karussell, Wochen-Reel und Wochenend-Reel entfallen, wenn im Zeitraum keine Termine sind
  (`period_empty()` in gate.py, zusätzlich Abbruch in make_post.py). Winterpause 2026/27: entfällt 7.12.–3.1. (Wochen) bzw. 11.12.–1.1. (Wochenend-Reels).
  Weiter laufen Saisonkalender (So 20:00: MotoGP, Formel E, IMSA, DTM bereit), Bonus-Storys und „Heute live“ an Renntagen.

## Stand 21.11.2026

- **FIA GT World Cup Macau** neu als Serie `macau` (Einzelevent, Flo: nur das GT3-Rennen, nicht der Formel-GP). Sender ORF Sport+ (mine) + Motorsport Television Deutschland (YouTube, Hinweis Flo).
- **Nachtrag-Post Macau** (`insta/macau_post.py`, `posts/nachtrag-macau-2026`, von Flo freigegeben) über `once` am 21.11. 19:45;
  GitHub startete die Zeitpläne 19:45/19:55 nicht → um ca. 20:00 per test.json von Hand ausgelöst; Einmal-Cron wieder entfernt. Lehre: Einmal-Posts zu Zeiten ohne Heimserver-Termin besser über den Heimserver starten.

## Stand 11.11.2026

- GitHub startete geplante Läufe stark verspätet/gar nicht → Story 08.11. (großer Renntag) fiel aus, am 05./10.11. evtl. Bonus-Storys (nicht geprüft).
  Behoben (Flo 11.11.): Cron jetzt alle 20 Min im jeweiligen Fenster (`5,25,45`), Story-Nachholen stündlich bis 21:00
  (`fallback_until` in `insta/config.json`, nur wenn heute noch Sessions anstehen – `story_left()` in `gate.py`, ohne Playwright).
  Story-Läufe an rennfreien Tagen enden jetzt schon im Gate (kein Tool-Install).

## Stand 30.10.2026

- 26.–30.10.: Karussell + Wochen-Reel (Mo) und Wochenend-Reel (Fr) fielen aus – `alt_texts` brach bei Terminen ohne Uhrzeit ab (TypeError). Behoben 30.10., Wochenend-Reel 19:04 nachgepostet (Ordner `posts/test-20261030-1904-weekend`). Montagsposts 26.10. nicht nachgeholt (Woche schon halb vorbei).

## Stand 13.10.2026

- 13.10.: Story 8:00 scheiterte – `git add -A posts insta/state.json` brach ab, weil `state.json` fehlte → Bild nie im Repo. Workflow fixt das (getrennte `git add`). Story nachgepostet.

## Stand 11.10.2026

- App fertig und live. Sonderlauf 11.10. abends: Meisterschaftstabellen für 15 Serien eingetragen.
  Noch ohne Tabelle: NLS, Intercontinental GT, 24H Series (24h Nürburgring = Einzelevent, keine Tabelle);
  IMSA nur GTP-Klasse mit Punkten, Truck-EM nur Top 6 (komplette Liste nicht gefunden).
- Offen: Startzeiten 2027 (kommen per Update), NLS 2027 + Truck-EM 2027 Kalender noch nicht veröffentlicht,
  Sender bei IMSA/NLS noch „noch zu prüfen“, MotoGP Katar 2026 Absage nur gemeldet, Motorvision+ ohne geprüften Link.
