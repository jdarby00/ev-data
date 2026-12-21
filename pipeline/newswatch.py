"""The news watch (R48, 21 Dec 2026, Jake: "Proceed"): looks every few minutes and starts a re-check only on a change.

The clock already wakes once a minute, so this needs no job of its own. While games on today's public card
(docs/card.json, "watch": [[sport, league, event id, start, player], ...]) are still to start, look() reads ESPN's public
pages for those players and games and keeps a short sign for each. A sign that differs from the last look means a dk-odds
re-check is worth starting; that job decides what it means and does the alerting. Nothing here prints a name.
  NBA, NFL players: their line on ESPN's injury list (status, and the designation in its comment)
  NHL games: the name of each side's goalie;  soccer: whether the line-ups are out (from 75 minutes before kickoff)
late_checks(): one re-check about 40 minutes before each group of starts the fixed re-checks don't cover. Until 21 Dec
the last was at 6:52 or 7:05 pm: 2,533 of 4,574 evening strong legs of 4-20 Dec started 45+ minutes after it.
"""
import datetime as dt
import hashlib
import re

SITE = "https://site.api.espn.com/apis/site/v2/sports"
INJ = {"nba": f"{SITE}/basketball/nba/injuries", "nfl": f"{SITE}/football/nfl/injuries"}
EVERY = {"nba": 5, "nhl": 5, "soccer": 5, "nfl": 10}   # minutes between looks; the NFL list is 8 MB
FROM_MIN = 6 * 60       # start looking this long before a leg's game
XI_FROM = 75
GAP = dt.timedelta(minutes=8)       # never two news re-checks closer than this: a later change waits for the next look
LATE_LEAD, SHARE = 40, 25           # minutes: a late re-check this long before the first start; starts this close share it
COVER = (15, 75)                    # a re-check this many minutes before a start already covers it
WORDS = re.compile(r"\b(out|doubtful|questionable|probable|available|inactive|ruled out|will play|won't play)\b")


def key(s):
    return " ".join(re.sub(r"[.'’]", "", str(s or "")).lower().split())


def parse(t):
    try:
        x = dt.datetime.fromisoformat(str(t).replace("Z", "+00:00"))
        return x if x.tzinfo else None
    except ValueError:
        return None


def legs(card, day, now):
    """The card's legs whose games start within FROM_MIN: [(sport, league, event, start, player)]."""
    if not isinstance(card, dict) or card.get("date") != day.isoformat():
        return []
    out = []
    for x in card.get("watch") or []:
        if not isinstance(x, list) or len(x) != 5:
            continue
        t = parse(x[3])
        if t and now < t <= now + dt.timedelta(minutes=FROM_MIN):
            out.append((x[0], x[1], str(x[2]), t, x[4]))
    return out


def sign(row):
    c = str(row.get("shortComment") or row.get("longComment") or "").lower()
    return f"{row.get('status')}|{'/'.join(sorted(set(WORDS.findall(c))))}"


def look(want, now, get, due):
    """{key: sign} for the sports in due; a page that can't be read, or comes back empty, adds nothing."""
    out = {}
    for sp in ("nba", "nfl"):
        who = {key(p) for s, _, _, _, p in want if s == sp and p}
        if sp not in due or not who:
            continue
        page = get(INJ[sp])
        rows = [i for t in (page or {}).get("injuries") or [] for i in t.get("injuries") or []]
        if not rows:
            continue
        on = {key((i.get("athlete") or {}).get("displayName")): sign(i) for i in rows}
        out.update({f"{sp}|{w}": on.get(w, "") for w in who})
    if "nhl" in due:
        evs = {(e, t) for s, _, e, t, _ in want if s == "nhl" and e}
        for d in {(t - dt.timedelta(hours=5)).strftime("%Y%m%d") for _, t in evs}:
            for ev in (get(f"{SITE}/hockey/nhl/scoreboard?dates={d}") or {}).get("events") or []:
                if str(ev.get("id")) not in {e for e, _ in evs}:
                    continue
                names = [(p.get("athlete") or {}).get("displayName") or "" for c in (ev.get("competitions") or [{}])[0].get("competitors") or []
                         for p in c.get("probables") or []]
                if names:
                    out[f"nhl|{ev['id']}"] = "|".join(names)
    if "soccer" in due:
        for lg, e in {(lg, e) for s, lg, e, t, _ in want if s == "soccer" and lg and e and t - now <= dt.timedelta(minutes=XI_FROM)}:
            r = (get(f"{SITE}/soccer/{lg}/summary?event={e}") or {}).get("rosters") or []
            full = len(r) == 2 and all(sum(bool(p.get("starter")) for p in x.get("roster") or []) == 11 for x in r)
            out[f"soccer|{e}"] = "out" if full else ""
    return out


def short(k, v):
    """Kept in clock/<date>.json, which is public: a hash, never a name."""
    return hashlib.sha256(f"{k}={v}".encode()).hexdigest()[:10]


def watch(state, want, now, get):
    """One look. Returns how many signs changed since the last look at each (0 on the first). state["news"] is updated."""
    news = state.setdefault("news", {})
    at, seen = news.setdefault("at", {}), news.setdefault("seen", {})
    due = {s for s in {x[0] for x in want} & set(EVERY) if not parse(at.get(s)) or now - parse(at[s]) >= dt.timedelta(minutes=EVERY[s], seconds=-20)}
    if not due:
        return 0
    for s in due:
        at[s] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    n = 0
    for k, v in look(want, now, get, due).items():
        kh, vh = short(k, ""), short(k, v)
        if kh in seen and seen[kh] != vh:
            n += 1
        elif kh not in seen and k.startswith("soccer|") and v == "out":   # already out at the first look
            n += 1
        seen[kh] = vh
    return n


def late_checks(card, day, fixed, now):
    """[fire time] of the extra re-checks: LATE_LEAD minutes before each group of starts that no re-check in fixed (aware
    times) already precedes by COVER minutes. Soccer, football, NBA, NHL and college alike: whatever is on the card."""
    if not isinstance(card, dict) or card.get("date") != day.isoformat():
        return []
    starts = sorted({parse(x[3]) for x in card.get("watch") or [] if isinstance(x, list) and len(x) == 5 and parse(x[3])})
    lo, hi = (dt.timedelta(minutes=m) for m in COVER)
    out, i = [], 0
    starts = [t for t in starts if not any(lo <= t - f <= hi for f in fixed)]
    while i < len(starts):
        out.append(starts[i] - dt.timedelta(minutes=LATE_LEAD))
        j = i
        while j < len(starts) and starts[j] <= starts[i] + dt.timedelta(minutes=SHARE):
            j += 1
        i = j
    return [t for t in out if t > now - dt.timedelta(minutes=10)]
