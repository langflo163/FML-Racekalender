#!/usr/bin/env python3
"""Entscheidet, ob jetzt gepostet wird. Gibt mode=…, date=…, out=…, publish=… für GitHub Actions aus.
Zeitplan in deutscher Zeit (insta/config.json); GitHub-cron läuft in UTC, daher zwei Läufe je Termin.
Testposts: Push einer geänderten insta/test.json ({"mode": "...", "date": "YYYY-MM-DD", "publish": true})."""
import json, os
from datetime import datetime, date
from zoneinfo import ZoneInfo
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(root, "insta", "config.json")))
now = datetime.now(ZoneInfo("Europe/Berlin"))
mode, d, publish, out = "none", now.date(), "true", ""

def story_left():
    """Gibt es heute noch nicht beendete Sessions? (billig, ohne Playwright)
    Verspätete GitHub-Läufe holen die Story so bis fallback_until nach (Flo 11.11.)."""
    try:
        import sys
        sys.path.insert(0, os.path.join(root, "insta"))
        import make_post
        return bool(make_post.build_story(now.date())[0])
    except Exception as e:   # im Zweifel wie früher versuchen
        import sys
        print(f"story_left: {e}", file=sys.stderr)
        return True
def raceday():
    """Sind heute Sessions (auch schon beendete)?"""
    try:
        import sys
        sys.path.insert(0, os.path.join(root, "insta"))
        import make_post
        return bool(make_post.build_story(now.date(), drop_ended=False)[0])
    except Exception:
        return True

def period_empty(m):
    """Keine Termine in der Woche bzw. am Wochenende? (ohne Playwright)"""
    try:
        import sys
        sys.path.insert(0, os.path.join(root, "insta"))
        import make_post
        slides, _ = make_post.build("week" if m == "weekreel" else m, now.date())
        return len(slides) <= 1 and "Keine Rennen in diesem Zeitraum" in slides[0]
    except Exception:
        return False

def once_due():
    """Einmalige Posts: config.json "once": [{"folder", "at", "at_raceday"?}] – fertiger Ordner wird zur Zeit gepostet.
    at_raceday = abweichende Uhrzeit, falls an dem Tag Rennen sind. Erledigte stehen in state.json "once_done"."""
    sp = os.path.join(root, "insta", "state.json")
    st = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else {}
    for o in cfg.get("once", []):
        if o["folder"] in st.get("once_done", []) or not os.path.isdir(os.path.join(root, o["folder"])):
            continue
        at = datetime.fromisoformat(o["at"]).replace(tzinfo=now.tzinfo)
        if at.date() != now.date():
            continue
        if o.get("at_raceday") and raceday():
            at = datetime.fromisoformat(o["at_raceday"]).replace(tzinfo=now.tzinfo)
        if at <= now:
            st.setdefault("once_done", []).append(o["folder"])   # wird im Schritt „Bilder ins Repo“ mit committet
            json.dump(st, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            return o["folder"]
    return None

ev = os.environ.get("EVENT", "")
force = os.environ.get("FORCE_MODE", "")
if ev == "push":
    t = json.load(open(os.path.join(root, "insta", "test.json")))
    mode = t["mode"]
    d = date.fromisoformat(t["date"]) if t.get("date") else now.date()
    publish = "true" if t.get("publish") else "false"
    out = t["folder"] if mode == "existing" else f"posts/test-{now:%Y%m%d-%H%M}-{mode}"
elif force in ("week", "weekreel", "weekend", "story", "season", "bonus"):
    mode = force
    publish = os.environ.get("FORCE_PUBLISH", "false")
    if publish != "true":   # Probelauf: eigener Ordner, sonst blockiert er den echten Post des Tages
        out = f"posts/test-{now:%Y%m%d-%H%M}-{mode}"
elif cfg.get("enabled") and (once := once_due()):
    mode, out = "existing", once
elif cfg.get("enabled"):
    hm = (now.hour, now.minute)
    done = lambda m: os.path.exists(os.path.join(root, "posts", f"{now.date()}-{m}"))
    for m in ("week", "weekreel", "weekend", "story", "season", "bonus"):
        c = cfg.get(m)
        if not isinstance(c, dict):
            continue
        if c.get("weekday") is not None and now.weekday() != c["weekday"]:
            continue
        if hm < (c["hour"], c.get("minute", 0)):
            continue
        late = "until" in c and hm >= tuple(c["until"])
        if late and not ("fallback_until" in c and hm < tuple(c["fallback_until"])):
            continue
        if m == "story" and not done(m) and not story_left():
            continue   # kein Renntag bzw. alle Sessions heute schon vorbei → nichts nachzuholen
        if m == "bonus" and done("story"):   # Renntag: schon „Heute live“ gepostet
            continue
        if m in ("week", "weekreel", "weekend") and not done(m) and period_empty(m):
            continue   # leere Woche/leeres Wochenende → kein Post (Flo 04.12.)
        if not done(m):
            mode = m; break
out = out or f"posts/{d}-{mode}"
print(f"mode={mode}")
print(f"date={d}")
print(f"out={out}")
print(f"publish={publish}")
