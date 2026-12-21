"""One-off check (21 Dec 2026): which free, keyless public feeds answer from a GitHub runner, and what they carry.
Public data only: no prices from paid feeds, no bets, no keys."""
import json, time, urllib.request, datetime as dt, collections, re
UA = {"User-Agent": "Mozilla/5.0 (ev-data feed check)"}
def get(u, raw=False, hdr=None):
    t = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=dict(UA, **(hdr or {}))), timeout=30)
        b = r.read(); print(f"  {r.status} {len(b)//1024} KB {time.time()-t:.1f}s  {u[:120]}")
        return b if raw else json.loads(b)
    except Exception as e:
        print("  FAIL", type(e).__name__, getattr(e, "code", ""), str(e)[:90], u[:120]); return None
def part(n, f):
    print("\n##", n)
    try: f()
    except Exception as e: print("  parse error", type(e).__name__, str(e)[:150])
S = "https://site.api.espn.com/apis/site/v2/sports"
def espn_inj():
    for lg in ("hockey/nhl", "basketball/mens-college-basketball", "football/college-football", "soccer/eng.1", "soccer/esp.1", "basketball/nba", "football/nfl"):
        j = get(f"{S}/{lg}/injuries")
        if j: print("   ", lg, "teams", len(j.get("injuries", [])), "players", sum(len(t.get("injuries", [])) for t in j.get("injuries", [])), "timestamp", j.get("timestamp"))
def nhl():
    for d in ("20261221", "20261222", "20261220"):
        j = get(f"{S}/hockey/nhl/scoreboard?dates={d}")
        for e in (j or {}).get("events", [])[:16]:
            c = e["competitions"][0]
            print("   ", d, e["shortName"], [[(p.get("athlete") or {}).get("displayName"), (p.get("status") or {}).get("name") or p.get("displayName")] for t in c["competitors"] for p in t.get("probables", [])])
def soccer():
    for lg in ("eng.1", "esp.1"):
        for d in ("20261220", "20261219"):
            j = get(f"{S}/soccer/{lg}/scoreboard?dates={d}")
            for e in (j or {}).get("events", [])[:1]:
                s = get(f"{S}/soccer/{lg}/summary?event={e['id']}")
                print("   ", e["shortName"], [(r.get("homeAway"), r.get("formation"), sum(bool(x.get("starter")) for x in r.get("roster", []))) for r in (s or {}).get("rosters", [])])
def fpl():
    j = get("https://fantasy.premierleague.com/api/bootstrap-static/")
    if j:
        n = [e for e in j["elements"] if e.get("news")]
        print("    players", len(j["elements"]), "with news", len(n)); 
        for e in sorted(n, key=lambda e: e.get("news_added") or "", reverse=True)[:5]: print("     ", e["web_name"], e["status"], e.get("chance_of_playing_next_round"), "|", e["news"][:80], "|", e.get("news_added"))
def nba_pdf():
    now = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=5)
    for back in (0, 15, 30, 45, 360, 435):
        t = now - dt.timedelta(minutes=back); t = t.replace(minute=t.minute // 15 * 15)
        for f in (t.strftime("%Y-%m-%d_%I_%M%p"),):
            b = get(f"https://ak-static.cms.nba.com/referee/injury/Injury-Report_{f}.pdf", raw=True)
            if b:
                import io, pypdf
                x = "\n".join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(b)).pages)
                print("     statuses", dict(collections.Counter(re.findall(r"\b(Out|Questionable|Probable|Doubtful|Available)\b", x))), "not yet submitted", x.upper().count("NOT YET SUBMITTED")); return
def sleeper():
    for sp in ("nfl", "nba"):
        j = get(f"https://api.sleeper.app/v1/players/{sp}")
        if j:
            v = [p for p in j.values() if p.get("team")]
            print("    on teams", len(v), "injury_status", dict(collections.Counter(p.get("injury_status") for p in v)), "depth charts", sum(p.get("depth_chart_order") is not None for p in v))
            up = [p.get("news_updated") for p in v if p.get("news_updated")]
            if up: print("    newest news", dt.datetime.fromtimestamp(max(up) / 1000, dt.timezone.utc).isoformat())
            if sp == "nfl": print("    QB1s", len([p for p in v if p.get("position") == "QB" and p.get("depth_chart_order") == 1]))
def kalshi():
    for h in ("https://external-api.kalshi.com/trade-api/v2", "https://api.elections.kalshi.com/trade-api/v2"):
        j = get(f"{h}/series?category=Sports")
        if not j: continue
        ser = [s["ticker"] for s in j.get("series") or []]
        want = [s for s in ser if re.match(r"KX(NBA|NFL|NCAAMB|NHL|EPL|NCAAF)", s)]
        print("    sports series", len(ser), "ours", len(want)); print("     ", sorted(want)[:140])
        for t in ("KXNBAGAME", "KXNBASPREAD", "KXNBATOTAL", "KXNBAPTS", "KXNBAREB", "KXNBAAST", "KXNFLGAME", "KXNFLRECYDS", "KXNFLRSHYDS", "KXNFLPASSYDS", "KXNCAAMBGAME", "KXNHLGAME", "KXEPLGAME"):
            m = get(f"{h}/markets?series_ticker={t}&status=open&limit=200")
            ms = (m or {}).get("markets") or []
            sp = []
            for x in ms:
                try: b, a = float(x.get("yes_bid_dollars") or x.get("yes_bid", 0) / 100), float(x.get("yes_ask_dollars") or x.get("yes_ask", 0) / 100)
                except Exception: continue
                if 0 < b < a < 1: sp.append(a - b)
            sp.sort(); print("     ", t, "open", len(ms), "two-sided", len(sp), "median gap", round(sp[len(sp) // 2], 3) if sp else None, (ms[0].get("title") if ms else ""), (ms[0].get("close_time") if ms else ""))
        return
def wx():
    j = get("https://api.open-meteo.com/v1/forecast?latitude=41.5&longitude=-81.7&hourly=precipitation,wind_gusts_10m,temperature_2m&forecast_days=2")
    print("    open-meteo hours", len(j["hourly"]["time"]) if j else None)
    j = get("https://api.weather.gov/points/41.5061,-81.6995")
    if j:
        f = get(j["properties"]["forecastHourly"]); print("    nws hours", len(f["properties"]["periods"]), f["properties"]["periods"][0]["shortForecast"], f["properties"].get("updateTime"))
for n, f in (("ESPN injury lists", espn_inj), ("ESPN NHL goalies", nhl), ("ESPN soccer lineups", soccer), ("Fantasy Premier League", fpl), ("NBA official injury report", nba_pdf), ("Sleeper", sleeper), ("Kalshi", kalshi), ("Weather", wx)): part(n, f)
