"""The clock: fires the day's timed jobs at the right minute, because GitHub's own cron
schedules run hours late or not at all (2 Nov: the 2:25 pm price request ran at 8:42 pm,
and none of the 28 evening collector slots produced a close snapshot).

One long-running job in this public repo (Actions minutes are free here) sleeps until each
job is due and dispatches it:

  14:05 ET  ev-data pipeline (fresh board before the price request)
  14:25 ET  dk-odds auto-request (lock prices for the necessary game-markets)
  14:45 ET  ev-data pipeline (the screener reads the fresh lock prices and logs shadow bets)
  16:15 ET  ev-data pipeline (fresh board and statuses before the 4:45 pm Claude run)
  tip - 12  dk-odds collector, once per cluster of tips (close snapshots, inside its
            30-minute close window; tips up to 28 minutes later share the same call)
  start - 12  dk-odds closes.yml, once per cluster of NBA/NFL/soccer starts not already covered by a
            collector call: the free closing snapshots (closing.py: ESPN + Action Network, no key,
            no credits). Start times come from ESPN's public scoreboards (same leagues as closing.py),
            with the published screens as a fallback. Jake chose this fix on 9 Nov (TEST_PLAN R3:
            GitHub's 15-minute cron gave closes for only 13 of 62 games on 7-8 Nov).
  OPS_JOBS  every free dk-odds job that used to rely on GitHub's cron (Jake, 9 Nov: none of dk-odds'
            scheduled runs fired from 3:43 am to 4:25 pm ET): box scores 5:20, lab 6:10 and 2:35, the
            NBA full-board screen 10:40 and 4:20, the NFL/soccer screen (6:45 Sat/Sun, 10:30 Sun,
            10:40 Tue/Wed, 4:15 Sun/Mon/Thu) and the 6:10 pm late-news re-screen. Their own crons stay
            as backups. The screens and the lab are free; late-news and auto may spend credits, and
            dk-odds autorequest.py counts what each mode already requested today, so a second run of
            either never spends past one run's budget.

  news      R48 (21 Dec): newswatch.py looks at ESPN's injury lists, NHL goalies and soccer line-ups for the public
            card's games every 5-10 minutes and starts a re-check only on a change; and one re-check about 40 minutes
            before each group of late starts the fixed ones don't cover.
  ops.yml   MINUTES_PLAN (14 Dec 2026, Jake: "i shouldn't have to pay for anything"): dk-odds is private, so its
            Actions minutes count against the account's free 2,000 a month; this repo's are free. dk-odds' free
            jobs move here one at a time: clock/ops.json lists the ones that run in this repo's ops.yml now (it
            clones dk-odds and runs dk-odds' ops/<job>.sh); since 15 Dec the keyed ones too (odds = the collector,
            sharp-links, sgo-links, recheck), with the keys in this repo's secrets. The clock dispatches ops.yml for their timed runs, and
            starts the ones dk-odds started on a push: about once a minute it fetches dk-odds' newest commit (shallow
            and blobless: trees only, never file contents) and dispatches each job whose push paths changed.

It never calls the Odds API itself and needs no API key. Dispatching dk-odds needs the
DK_ODDS_DISPATCH secret: a fine-grained token on dk-odds only, with Actions read/write (dispatches) and Contents
read/write (ops.yml clones and pushes dk-odds; the push watch reads it).
Without it, the ev-data refreshes still run and the dk-odds jobs are logged as skipped.

What it did is recorded in clock/<ET date>.json, so a restarted clock never repeats a job.
A run stops before GitHub's 6-hour limit and dispatches a fresh copy of itself. With --chain (what
clock.yml runs) it never stops for the night: it sleeps through to the next day's first job and keeps
handing over, so the day no longer depends on one of GitHub's cron starts landing (on 9 Nov none of
the five did). The crons in clock.yml are now only backups to restart a broken chain.

Usage: python3 -I pipeline/clock.py [--once] [--dry-run] [--chain]
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ET, ROOT  # noqa: E402
import newswatch as NW  # noqa: E402

UTC = dt.timezone.utc
CLOSE_LEAD_MIN = 12       # fire the collector this long before the earliest tip in a cluster
CLUSTER_MIN = 28          # later tips inside this span share the call (collector window is 30)
LAST_CALL_MIN = 3         # too close to the tip to bother
RUN_BUDGET = dt.timedelta(hours=5, minutes=35)  # GitHub kills jobs at 6 h
MAX_NAP = 600             # wake at least every 10 minutes to refresh the plan
FREE_LEAD_MIN = 12        # fire the free closes this long before the first start: lands ~10-12 min out (a "tight" close)
FREE_REACH_MIN = 20       # starts up to this long after the fire share the call (closing.py's window is 25)
COLLECTOR_REACH_MIN = 20  # a collector call only counts as covering starts this close to its fire time
SCOREBOARD_TTL = dt.timedelta(minutes=30)
SCOREBOARD_RETRY = dt.timedelta(minutes=5)  # after a failed fetch
SCOREBOARDS = {  # sport -> ESPN (sport, league) pairs; the same leagues closing.py snapshots
    "nba": [("basketball", "nba")],
    "nfl": [("football", "nfl")],
    "soccer": [("soccer", "eng.1"), ("soccer", "uefa.champions"), ("soccer", "esp.1"), ("soccer", "ger.1"),
               ("soccer", "ita.1")],
}
SITE = "https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/scoreboard?dates={d}"
RETRY_SEC = (20, 60)       # a timed job's failed dispatch is tried again after this long (15 Dec: 3 tries inside 14 s all
                           # hit one GitHub HTTP 500, and the 6:40 am record never ran)
HANDOVER_TRIES = 3        # a failed hand-over dispatch is retried, 30 s apart, before giving up to the crons
DAY_JOBS = [  # (key, ET time, action)
    ("board_1405", (14, 5), "board"),
    ("auto_1425", (14, 25), "auto"),
    ("board_1445", (14, 45), "board"),
    ("board_1615", (16, 15), "board"),
]
ALL = (0, 1, 2, 3, 4, 5, 6)   # weekday() numbers, Monday = 0
SAT_SUN, SUN, TUE_WED, SUN_MON_THU = (5, 6), (6,), (1, 2), (6, 0, 3)
OPS_JOBS = [  # (key, ET time, action, weekdays, minutes it is still worth firing late); all free, no credits
    ("box_0520", (5, 20), "boxscores", ALL, 120),    # ev-data: yesterday's box scores (the lab grades from them)
    ("lab_0610", (6, 10), "lab", ALL, 240),
    ("record_0640", (6, 40), "record", ALL, 240),        # dk-odds record.py: last night graded (after the 5:20 box scores)
    ("mscreen_0645", (6, 45), "mscreen", SAT_SUN, 90),   # soccer, before the 7:59 am run
    ("mscreen_1030", (10, 30), "mscreen", SUN, 55),       # NFL, before the 11:29 am run
    ("escreen_1040", (10, 40), "escreen", ALL, 45),       # NBA full board, before the 11:29 am run
    ("mscreen_1040", (10, 40), "mscreen", TUE_WED, 45),   # Champions League
    ("lab_1435", (14, 35), "lab", ALL, 240),
    ("mscreen_1615", (16, 15), "mscreen", SUN_MON_THU, 25),  # NFL night games, for the 4:45 pm run
    ("escreen_1620", (16, 20), "escreen", ALL, 20),        # after the 4:15 pm board, for the 4:45 pm run
    ("news_1810", (18, 10), "latenews", ALL, 25),          # NBA nights only. 6:10 pm (was 6:40): on 9 Nov the late-news reply
                                                           # reached Jake at 6:55, after he had bet at 6:45. dk-odds keeps its own 6:40 cron.    # 17 Nov: these dk-odds jobs ran on GitHub's cron, which fired them 5-7 hours late on 16 Nov (the 3:50 pm boosts
    # at 10:12 pm, the 4:05 pm college screen at 10:28 pm, the 5:40 pm price check at 11:47 pm), so the 4:45 pm card
    # and the pre-tip check missed them. The clock fires them on time; their crons stay only as a backup.
    ("cbbscreen_1005", (10, 5), "cbbscreen", SAT_SUN, 45),  # college lines for the 11:29 am weekend early card
    ("boosts_1040", (10, 40), "boosts", ALL, 60),          # FanDuel's public boosts (boosts.py)
    ("sgo_1045", (10, 45), "sgo", ALL, 45),                # free DraftKings/FanDuel bet-slip links (sgo_links.py)
    ("recheck_1155", (11, 55), "recheck", SAT_SUN, 20),    # pre-tip price check + phone alert, weekend early games
    ("boosts_1550", (15, 50), "boosts", ALL, 40),
    ("cbbscreen_1605", (16, 5), "cbbscreen", ALL, 30),     # college lines for the 4:45 pm card
    ("sgo_1620", (16, 20), "sgo", ALL, 20),
    ("recheck_1740", (17, 40), "recheck", ALL, 25),        # pre-tip price check + phone alert (GitHub app)
    ("recheck_1820", (18, 20), "recheck", ALL, 20),
    ("recheck_1852", (18, 52), "recheck", ALL, 6),         # last look before 7:00 tips
    # 15 Dec: after the NFL inactives (90 minutes before kickoff): 4:05 and 4:25 pm games, and the 8:15-8:20 pm one
    ("recheck_1457", (14, 57), "recheck", SAT_SUN, 15),
    ("recheck_1525", (15, 25), "recheck", SAT_SUN, 20),
    ("recheck_1905", (19, 5), "recheck", SUN_MON_THU, 30),
    # 21 Dec (R47, Jake: "Sure"): the card built by code. Claude's runs post at about 11:36 am and 4:52-5:06 pm; when one
    # hasn't, this posts the card, otherwise it only logs what it would have listed (dk-odds ops/autocard.sh)
    ("autocard_1150", (11, 50), "autocard_early", ALL, 20),
    ("autocard_1712", (17, 12), "autocard_night", ALL, 40),
]
ACTIONS = {  # action -> (repo, workflow file, inputs, token env var)
    "board": ("jdarby00/ev-data", "nba.yml", {"boxscores": "true"}, "GITHUB_TOKEN"),
    "auto": ("jdarby00/dk-odds", "auto.yml", {}, "DK_ODDS_DISPATCH"),
    "close": ("jdarby00/dk-odds", "odds.yml", {}, "DK_ODDS_DISPATCH"),
    "freeclose": ("jdarby00/dk-odds", "closes.yml", {}, "DK_ODDS_DISPATCH"),
    "boxscores": ("jdarby00/ev-data", "nba.yml", {"boxscores": "true"}, "GITHUB_TOKEN"),
    "lab": ("jdarby00/dk-odds", "lab.yml", {}, "DK_ODDS_DISPATCH"),
    "escreen": ("jdarby00/dk-odds", "espn-screen.yml", {}, "DK_ODDS_DISPATCH"),
    "mscreen": ("jdarby00/dk-odds", "market-screen.yml", {}, "DK_ODDS_DISPATCH"),
    # late-news re-screens for free and may price up to 3 flagged spreads (1 credit each); autorequest subtracts
    # the late-news spreads already requested today, so a second run (its own cron firing late) spends nothing more.
    "latenews": ("jdarby00/dk-odds", "late-news.yml", {}, "DK_ODDS_DISPATCH"),
    "boosts": ("jdarby00/dk-odds", "boosts.yml", {}, "DK_ODDS_DISPATCH"),
    "sgo": ("jdarby00/dk-odds", "sgo-links.yml", {}, "DK_ODDS_DISPATCH"),
    "cbbscreen": ("jdarby00/dk-odds", "market-screen.yml", {"sport": "cbb"}, "DK_ODDS_DISPATCH"),
    "recheck": ("jdarby00/dk-odds", "recheck.yml", {}, "DK_ODDS_DISPATCH"),
    "record": ("jdarby00/dk-odds", "record.yml", {}, "DK_ODDS_DISPATCH"),
    "autocard_early": ("jdarby00/ev-data", "ops.yml", {"job": "autocard", "mode": "early"}, "GITHUB_TOKEN"),
    "autocard_night": ("jdarby00/ev-data", "ops.yml", {"job": "autocard", "mode": "night"}, "GITHUB_TOKEN"),
    "self": ("jdarby00/ev-data", "clock.yml", {}, "GITHUB_TOKEN"),
    # Token check: a dk-odds job that does nothing when its data is already there (no credits).
    "check": ("jdarby00/dk-odds", "fetch-espn.yml", {}, "DK_ODDS_DISPATCH"),
}

# MINUTES_PLAN: the dk-odds jobs that run in this repo's ops.yml now. A missing file means none; a broken one keeps
# the last good list (write {"jobs": []} to send every job back to dk-odds, then switch its dk-odds workflow on).
OPS_CONFIG = os.path.join("clock", "ops.json")
OPS_JOB_NAMES = ("espn-screen", "market-screen", "boosts", "record", "ledger-import", "research", "closes", "lab",
                 "tests", "sharp-links", "sgo-links", "odds", "recheck", "autocard")
MOVE_ACTIONS = {  # clock action -> (ops.yml job, mode), once clock/ops.json lists the job
    "escreen": ("espn-screen", ""),
    "mscreen": ("market-screen", ""),
    "cbbscreen": ("market-screen", "cbb"),
    "boosts": ("boosts", ""),
    "record": ("record", ""),
    "lab": ("lab", ""),
    "freeclose": ("closes", ""),
    "sgo": ("sgo-links", ""),
    "recheck": ("recheck", ""),
    # The collector's close snapshots cost Odds API credits and have been off since 14 Dec (dk-odds skipped them), which
    # left the tips they cover with no close at all: take the free closes there. ("odds", "") brings the paid ones back.
    "close": ("closes", ""),
}
# The dk-odds push paths each job's workflow started on, for the jobs that run here: (paths, paths that don't count,
# ops.yml job, mode). Commits made by the jobs themselves count too (record's settled tickets in inbox/ start
# ledger-import, as its workflow_run did), except ledger-import's own state file.
PUSH_RULES = [
    (("data-requests/espn_screen.txt",), (), "espn-screen", ""),
    (("data-requests/market_screen.txt",), (), "market-screen", "request"),
    (("data-requests/boosts.txt", "requests/boosts.txt"), (), "boosts", ""),
    (("data-requests/lab.txt",), (), "lab", ""),
    (("inbox/**",), ("inbox/imported.json",), "ledger-import", ""),
    (("data-requests/sharp_links.txt", "requests/sharp_links.txt"), (), "sharp-links", "request"),
    (("data-requests/sgo_links.txt",), (), "sgo-links", "request"),
    (("requests/**",), (), "odds", ""),  # before research: its run waits for a collector already started
    (("research/20*.json", "research/sent/**"), (), "research", ""),
    # 21 Dec (R49): Jake sent a boost from his phone (dk-odds boost_text.py): its play goes on the card that is up
    (("boosts/shot.json",), (), "autocard", "boosts"),
    (("**.py",), (), "tests", ""),  # main's code tests (dk-odds tests.yml still tests other branches)
]
WATCH_SEC = 60            # look for dk-odds pushes about this often while any job in PUSH_RULES runs here
WATCH_REPO = "jdarby00/dk-odds"
WATCH_DIR = os.path.join(tempfile.gettempdir(), "dk-odds-watch")
SAY_EVERY = dt.timedelta(minutes=10)  # while watching, repeat an unchanged "next:" line only this often


def parse_utc(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(UTC)


def iso(t):
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_json(p):
    try:
        with open(p) as fh:
            return json.load(fh)
    except (OSError, json.JSONDecodeError):
        return None


def slate_tips(slate):
    """Not-yet-final NBA tips from the ESPN slate, as aware UTC times."""
    out = []
    for g in (slate or {}).get("games", []):
        if g.get("state") == "post":
            continue
        try:
            t = dt.datetime.strptime(g["tip_et"], "%Y-%m-%d %H:%M").replace(tzinfo=ET)
        except (KeyError, ValueError, TypeError):
            continue
        out.append(t.astimezone(UTC))
    return out


def price_tips(prices):
    """(tips still needing a close, tips that already have one) from a published prices file."""
    need, have = [], []
    for g in (prices or {}).get("groups", {}).values():
        if not g.get("commence_time"):
            continue
        try:
            t = parse_utc(g["commence_time"])
        except (ValueError, TypeError, AttributeError):
            continue  # one bad entry must never stop the clock
        closed = any(s.get("kind") == "close" or s.get("also_close") for s in g.get("snapshots", []))
        (have if closed else need).append(t)
    return need, have


def scoreboard_starts(day, get=None):
    """Start times (aware UTC) of today's not-yet-started NBA, NFL and soccer games from ESPN's public
    scoreboards. Returns (starts, ok): ok is False if any scoreboard failed, so the caller keeps its cache."""
    if get is None:
        from common import get_json

        def get(url):  # one quick try: a slow ESPN must never hold up due dispatches
            return get_json(url, tries=1, timeout=10)
    d = day.strftime("%Y%m%d")
    out, ok = [], True
    for pairs in SCOREBOARDS.values():
        for sport, league in pairs:
            sb = get(SITE.format(sport=sport, league=league, d=d))
            if sb is None:
                ok = False
                continue
            for ev in sb.get("events", []):
                state = ((ev.get("status") or {}).get("type") or {}).get("state")
                if state not in (None, "pre") or not ev.get("date"):
                    continue
                try:
                    out.append(parse_utc(ev["date"]))
                except ValueError:
                    continue
    return sorted(set(out)), ok


def screen_starts(root, day):
    """Fallback start times from the published NFL and soccer screens (NBA comes from the slate)."""
    out = []
    for rel in (f"board/nfl/{day.isoformat()}-screen.json", f"board/soccer/{day.isoformat()}-screen.json"):
        for g in (read_json(os.path.join(root, rel)) or {}).get("games", []):
            if g.get("state") in (None, "pre") and g.get("start_utc"):
                try:
                    out.append(parse_utc(g["start_utc"]))
                except ValueError:
                    pass
    return out


def ops_jobs(now, day, nba_tips, done):
    """The free dk-odds/ev-data jobs due today (OPS_JOBS), fired late only inside each job's window."""
    jobs = []
    for key, (h, m), action, days, late_min in OPS_JOBS:
        if key in done or day.weekday() not in days:
            continue
        if action in ("latenews", "escreen") and not nba_tips:
            continue  # the NBA screens are for NBA nights (and every run costs private-repo Actions minutes)
        at = dt.datetime.combine(day, dt.time(h, m), ET).astimezone(UTC)
        if now <= at + dt.timedelta(minutes=late_min):
            jobs.append((at, key, action, []))
    return jobs


def late_jobs(now, day, card, done):
    """The extra re-checks before late starts (R48, 21 Dec; newswatch.late_checks)."""
    fixed = [dt.datetime.combine(day, dt.time(h, m), ET).astimezone(UTC) for _, (h, m), a, days, _ in OPS_JOBS
             if a == "recheck" and day.weekday() in days]
    # a late check that has run covers its starts too, so a rebuilt card never brings it back a few minutes later
    fixed += [parse_utc(k.split("@", 1)[1]) for k in done if k.startswith("lcheck@")]
    return [(t, f"lcheck@{iso(t)}", "ops:recheck:late", []) for t in NW.late_checks(card, day, fixed, now)
            if f"lcheck@{iso(t)}" not in done]


def plan(now, day, slate, prices, done, starts=(), card=None):
    """Jobs still to fire today: a sorted list of (fire_at UTC, key, action, covers).
    starts: every NBA/NFL/soccer start time today (for the free closes); tips a collector call covers are skipped."""
    nba_tips = slate_tips(slate)
    jobs = ops_jobs(now, day, nba_tips, done) + late_jobs(now, day, card, done)
    first_tip = min(nba_tips) if nba_tips else None
    if nba_tips:
        for key, (h, m), action in DAY_JOBS:
            if key in done:
                continue
            at = dt.datetime.combine(day, dt.time(h, m), ET).astimezone(UTC)
            # Late is still useful until the slate starts (board) or an hour before the last tip (auto).
            useful_until = first_tip if action == "board" else max(nba_tips) - dt.timedelta(minutes=60)
            if now < useful_until:
                jobs.append((at, key, action, []))
    need, have = price_tips(prices)
    if prices is None:  # nothing published yet: fall back to the NBA slate
        need = nba_tips
    have_keys = {iso(t) for t in have}
    tips = sorted({t for t in need if iso(t) not in have_keys and f"close:{iso(t)}" not in done
                   and t - now > dt.timedelta(minutes=LAST_CALL_MIN)})
    while tips:
        first = tips[0]
        fire = first - dt.timedelta(minutes=CLOSE_LEAD_MIN)
        cover = [t for t in tips if t <= fire + dt.timedelta(minutes=CLUSTER_MIN)]
        jobs.append((fire, f"close@{iso(fire)}", "close", cover))
        tips = [t for t in tips if t not in cover]
    collector = {iso(t) for f, _, a, cov in jobs if a == "close" for t in cov
                 if t <= f + dt.timedelta(minutes=COLLECTOR_REACH_MIN)}
    collector |= {k.split(":", 1)[1] for k in done if k.startswith("close:")}
    collector -= {k.split(":", 1)[1] for k in done if k.startswith("closefail:")}  # collector call gave up
    collector |= have_keys  # tips the collector already closed
    free = sorted({t for t in starts if iso(t) not in collector and f"fclose:{iso(t)}" not in done
                   and t - now > dt.timedelta(minutes=LAST_CALL_MIN)})
    while free:
        fire = free[0] - dt.timedelta(minutes=FREE_LEAD_MIN)
        cover = [t for t in free if t <= fire + dt.timedelta(minutes=FREE_REACH_MIN)]
        jobs.append((fire, f"fclose@{iso(fire)}", "freeclose", cover))
        free = [t for t in free if t not in cover]
    return sorted(jobs, key=lambda j: (j[0], j[1]))


def moved_jobs(root):
    """The dk-odds jobs clock/ops.json says run in this repo's ops.yml: a frozenset, empty if the file is missing,
    None if it can't be read (the caller keeps its last good list)."""
    p = os.path.join(root, OPS_CONFIG)
    if not os.path.exists(p):
        return frozenset()
    d = read_json(p)
    jobs = d.get("jobs") if isinstance(d, dict) else None
    if not isinstance(jobs, list):
        return None
    return frozenset(j for j in jobs if j in OPS_JOB_NAMES)


def route(action, moved):
    """What to dispatch for a clock action: "ops:<job>:<mode>" (this repo's ops.yml) once its dk-odds job runs here."""
    job = MOVE_ACTIONS.get(action)
    return f"ops:{job[0]}:{job[1]}" if job and job[0] in moved else action


def target(action):
    """(repo, workflow file, inputs, token env var) for an ACTIONS key or an "ops:<job>:<mode>" dispatch."""
    if action.startswith("ops:"):
        _, job, mode = (action.split(":", 2) + ["", ""])[:3]
        return ("jdarby00/ev-data", "ops.yml", {"job": job, "mode": mode}, "GITHUB_TOKEN")
    return ACTIONS[action]


def glob_re(pattern):
    """A GitHub Actions paths pattern as a regex: ** is anything, * and ? anything but a slash."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] in "*?":
            out, i = out + ("[^/]*" if pattern[i] == "*" else "[^/]"), i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + r"\Z")


def push_jobs(files, rules):
    """(job, mode) of every rule whose push paths the changed files touch: each once, in rule order."""
    out = []
    for paths, skip, job, mode in rules:
        pats = [glob_re(p) for p in paths]
        if (job, mode) not in out and any(f not in skip and any(p.match(f) for p in pats) for f in files):
            out.append((job, mode))
    return out


def watch_git(*args):
    """git in the dk-odds watch copy: (exit code, stdout). Output is captured, never printed (the remote URL holds the
    token)."""
    try:
        r = subprocess.run(["git", "-C", WATCH_DIR, *args], capture_output=True, text=True, timeout=90)
        return r.returncode, r.stdout
    except (subprocess.TimeoutExpired, OSError):
        return 1, ""


def dk_changes(last, git=watch_git):
    """(dk-odds' newest commit, the files changed since commit `last`). files is None when the change can't be listed
    (no `last`, or it can't be fetched); head is None when dk-odds can't be read (no token, no Contents read, network).
    Uses a shallow, blobless copy of dk-odds in WATCH_DIR: commit trees only, never file contents."""
    token = os.environ.get("DK_ODDS_DISPATCH", "")
    if not token:
        return None, None
    if git("rev-parse", "--git-dir")[0] != 0:  # this run's first look: make the copy
        os.makedirs(WATCH_DIR, exist_ok=True)
        for args in (("init", "-q"), ("config", "gc.auto", "0"),
                     ("remote", "add", "origin", f"https://x-access-token:{token}@github.com/{WATCH_REPO}")):
            if git(*args)[0] != 0:
                return None, None
    if git("fetch", "-q", "--depth=1", "--filter=blob:none", "origin", "+main:refs/remotes/origin/main")[0] != 0:
        return None, None
    rc, out = git("rev-parse", "refs/remotes/origin/main")
    head = out.strip() if rc == 0 else ""
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        return None, None
    if not last or last == head:
        return head, ([] if last == head else None)
    if git("cat-file", "-e", f"{last}^{{commit}}")[0] != 0 and \
            git("fetch", "-q", "--depth=1", "--filter=blob:none", "origin", last)[0] != 0:
        return head, None
    rc, out = git("diff", "--name-only", "--no-renames", last, head)
    return head, ([f for f in out.splitlines() if f] if rc == 0 else None)


def watch_pushes(ctx, state, rules, now, changes):
    """New dk-odds pushes for the jobs in `rules`: the (job, mode) list to start, plus a note for the log (or None).
    Keeps the newest commit seen in ctx and state["watch"]."""
    last = ctx.get("watch") or state.get("watch")
    head, files = changes(last)
    if not head:
        if not ctx.get("watch_failed"):
            ctx["watch_failed"] = True
            return [], "could not read dk-odds (the push watch needs DK_ODDS_DISPATCH with Contents read); retrying"
        return [], None
    ctx["watch_failed"] = False
    ctx["watch"] = state["watch"] = head
    if files is not None:
        return push_jobs(files, rules), None
    if not last:
        return [], f"watching dk-odds pushes from {head[:7]}"
    # the change since `last` can't be listed: start each watched job once (never re-run an old request file)
    due = list(dict.fromkeys((j, m) for _, _, j, m in rules if m != "request"))
    return due, f"could not list dk-odds' changes since {last[:7]}; starting each watched job once"


def dispatch(action, dry_run=False):
    """POST a workflow_dispatch. Returns (ok, note). Never prints a token."""
    repo, wf, inputs, env = target(action)
    if wf == "ops.yml":
        wf = f"ops.yml {inputs['job']}" + (f" ({inputs['mode']})" if inputs.get("mode") else "")
    token = os.environ.get(env, "")
    if not token:
        return False, f"skipped: {env} not set"
    if dry_run:
        return True, f"dry run: would dispatch {repo} {wf}"
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/workflows/{wf.split()[0]}/dispatches",
        data=json.dumps({"ref": "main", "inputs": inputs}).encode(), method="POST",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ev-data-clock"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 204, f"dispatched {repo} {wf} (HTTP {r.status})"
    except urllib.error.HTTPError as e:
        return False, f"{repo} {wf} dispatch failed: HTTP {e.code}"
    except Exception as e:  # network trouble; try again next loop
        return False, f"{repo} {wf} dispatch failed: {type(e).__name__}"


def git(*args):
    try:
        return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, timeout=90)
    except subprocess.TimeoutExpired:  # a hung git must never run the job past its time limit
        return subprocess.CompletedProcess(args, 1, "", "timeout")


def save_state(path_, state, msg, tries=3):
    with open(path_, "w") as fh:
        json.dump(state, fh, indent=1, sort_keys=True)
        fh.write("\n")
    git("add", os.path.relpath(path_, ROOT))
    if git("diff", "--cached", "--quiet").returncode == 0:
        return True
    git("-c", "user.name=ev-data clock", "-c", "user.email=ev-data@users.noreply.github.com",
        "commit", "-q", "-m", msg)
    for _ in range(tries):
        if git("pull", "-q", "--rebase", "origin", "main").returncode == 0 and git("push", "-q").returncode == 0:
            return True
        time.sleep(5)
    print("  could not push clock state; it will be retried next save")
    return False


def next_day_start(day):
    """00:01 ET on the day after `day`, in UTC."""
    return dt.datetime.combine(day + dt.timedelta(days=1), dt.time(0, 1), ET).astimezone(UTC)


def hand_over(state, state_path, day, now, dry_run, sleep):
    """Push the state first (so the fresh run never repeats a job), then dispatch a fresh clock run
    (retried). Returns True if a fresh run was started."""
    line = f"{iso(now)} hand-over to a fresh clock run"
    print(line)
    state["log"].append(line)
    if not dry_run:
        save_state(state_path, state, f"clock: hand-over {day.isoformat()}", tries=3)  # ~9 min worst case, inside the 15-min margin
    ok, note = False, ""
    for i in range(HANDOVER_TRIES):
        ok, note = dispatch("self", dry_run)
        if ok:
            break
        if i + 1 < HANDOVER_TRIES:
            sleep(30)
    print(f"  {note}")
    return ok


def run(once=False, dry_run=False, now_fn=lambda: dt.datetime.now(UTC), sleep=time.sleep, get=None, chain=False,
        changes=None):
    """Fire today's jobs. chain=True: also roll into the next ET day and keep handing over, never stopping;
    an unexpected error is logged and the loop carries on; after 5 in one run it stops without a hand-over,
    so a persistent bug can never turn into a loop of fresh runs (the backup crons restart it).
    changes: dk_changes, or a fake in tests."""
    if not chain:
        return _run(once, dry_run, now_fn, sleep, get, chain, changes=changes)
    errors = 0
    ctx = {}
    while True:
        try:
            return _run(once, dry_run, now_fn, sleep, get, chain, ctx, changes)
        except Exception as e:  # keep the chain alive: never die without a hand-over
            errors += 1
            print(f"{iso(now_fn())} clock error ({errors}): {type(e).__name__}: {e}")
            st = ctx.get("state") or {"log": [], "done": {}}
            if errors >= 5:  # a persistent error: stop without a hand-over (no restart loop); a backup cron restarts
                print("  5 errors in this run: stopping; the next backup cron restarts the clock")
                return st
            if now_fn() >= ctx.get("started", now_fn()) + RUN_BUDGET:
                d = ctx.get("day") or now_fn().astimezone(ET).date()
                path_ = ctx.get("state_path") or os.path.join(ROOT, "clock", f"{d.isoformat()}.json")
                hand_over(st, path_, d, now_fn(), dry_run, sleep)
                return st
            sleep(60)


def log(state, line):
    print(line)
    state["log"].append(line)


def watch_and_start(ctx, state, rules, now, dry_run, changes):
    """The push watch (MINUTES_PLAN): start, in ops.yml, every watched job a new dk-odds push touched; a failed
    dispatch is retried at the next look, 3 tries in all. Returns True if anything was dispatched."""
    due = ctx.setdefault("push_due", {})  # (job, mode) -> dispatch tries so far
    try:
        found, note = watch_pushes(ctx, state, rules, now, changes)
        ctx.pop("watch_error", None)
    except Exception as e:  # the watch must never stop the clock; say each new error once
        err = f"error: {type(e).__name__}"
        found, note = [], (None if ctx.get("watch_error") == err else err)
        ctx["watch_error"] = err
    if note:
        log(state, f"{iso(now)} push watch: {note}")
    for jm in found:
        due.setdefault(jm, 0)
    sent = False
    for job, mode in list(due):
        ok, note = dispatch(f"ops:{job}:{mode}", dry_run)
        due[(job, mode)] += 1
        log(state, f"{iso(now)} push {job}{f' ({mode})' if mode else ''}: {note}")
        sent = True
        if ok or note.startswith("skipped") or due[(job, mode)] >= 3:
            del due[(job, mode)]
    return sent


def news_look(ctx, state, card, day, now, get, dry_run):
    """The news watch (newswatch.py): start a re-check when something on the card changed, at most one every NW.GAP. The
    signs are saved with the state's next push. It must never stop the clock."""
    if get is None:
        from common import get_json  # noqa: E402
        get = lambda u: get_json(u, tries=2, timeout=15)  # noqa: E731 - the next look is minutes away
    try:
        want = NW.legs(card, day, now)
        if want:
            ctx["news_due"] = ctx.get("news_due", 0) + NW.watch(state, want, now, get)
        ctx.pop("news_error", None)
    except Exception as e:  # noqa: BLE001 - say each new error once
        err = f"error: {type(e).__name__}"
        if ctx.get("news_error") != err:
            log(state, f"{iso(now)} news watch: {err}")
        ctx["news_error"] = err
        return
    last = state.get("news", {}).get("fired")
    if not ctx.get("news_due") or (last and now - parse_utc(last) < NW.GAP):
        return
    ok, note = dispatch("ops:recheck:news", dry_run)
    log(state, f"{iso(now)} news watch: {ctx['news_due']} changed; {note}")
    if ok or note.startswith("skipped"):
        ctx["news_due"] = 0
        state["news"]["fired"] = iso(now)
        if not dry_run:
            save_state(ctx["state_path"], state, f"clock: news watch {day.isoformat()}")


def _run(once, dry_run, now_fn, sleep, get, chain, ctx=None, changes=None):
    ctx = {} if ctx is None else ctx
    changes = changes or dk_changes
    started = ctx.setdefault("started", now_fn())
    tries = ctx.setdefault("tries", {})
    board = ctx.get("board") or {"at": None, "ok": True, "starts": [], "day": None}  # scoreboard cache
    day, state_path, state = ctx.get("day"), ctx.get("state_path"), ctx.get("state")
    while True:
        now = now_fn()
        today = now.astimezone(ET).date()
        if day != today:
            if day is not None and not chain:
                print("past midnight ET; done for the day")
                return state
            day = today
            state_path = os.path.join(ROOT, "clock", f"{day.isoformat()}.json")
            os.makedirs(os.path.dirname(state_path), exist_ok=True)
            state = read_json(state_path) or {"date": day.isoformat(), "done": {}, "log": []}
            if not state.get("watch"):  # carry the push watch over midnight: this run's, else yesterday's last save
                y = read_json(os.path.join(ROOT, "clock", f"{(day - dt.timedelta(days=1)).isoformat()}.json")) or {}
                if ctx.get("watch") or y.get("watch"):
                    state["watch"] = ctx.get("watch") or y.get("watch")
            board = {"at": None, "ok": True, "starts": [], "day": day}
            ctx.update(day=day, state_path=state_path, state=state, board=board)
        if not dry_run:
            git("pull", "-q", "--rebase", "origin", "main")
        on_disk = read_json(state_path) or {}
        state["done"].update(on_disk.get("done", {}))  # jobs another clock run recorded
        found = moved_jobs(ROOT)  # re-read every loop: moving a job back or forth needs no restart
        moved = ctx.get("moved", frozenset()) if found is None else found
        if moved != ctx.get("moved", frozenset()):
            log(state, f"{iso(now)} ops.yml runs: {', '.join(sorted(moved)) or 'nothing'} (clock/ops.json)")
        ctx["moved"] = moved
        rules = [r for r in PUSH_RULES if r[2] in moved]
        if not rules:  # nothing watched: forget the watch point, so a later start never replays old pushes
            ctx.pop("watch", None)
            state.pop("watch", None)
            ctx.pop("push_due", None)
        elif ctx.get("watch_at") is None or now - ctx["watch_at"] >= dt.timedelta(seconds=WATCH_SEC - 5):
            ctx["watch_at"] = now
            if watch_and_start(ctx, state, rules, now, dry_run, changes) and not dry_run:
                save_state(state_path, state, f"clock: push watch {day.isoformat()}")
        slate = read_json(os.path.join(ROOT, "data", "nba", "slate", f"{day.isoformat()}.json"))
        prices = read_json(os.path.join(ROOT, "prices", f"{day.isoformat()}.json"))
        if board["at"] is None or now - board["at"] >= (SCOREBOARD_TTL if board["ok"] else SCOREBOARD_RETRY):
            fetched, ok = scoreboard_starts(day, get)
            board["starts"] = sorted(set(board["starts"]) | set(fetched))  # merge: a failed league never drops games
            board["at"], board["ok"] = now, ok
        starts = sorted(set(board["starts"]) | set(screen_starts(ROOT, day)) | set(slate_tips(slate)))
        card = read_json(os.path.join(ROOT, "docs", "card.json"))
        if "recheck" in moved and not once:
            news_look(ctx, state, card, day, now, get, dry_run)
        jobs = plan(now, day, slate, prices, state["done"], starts, card if "recheck" in moved else None)
        if not jobs and not chain:
            print("nothing left today")
            return state
        if jobs:
            fire, key, action, cover = jobs[0]
        else:  # chain: nothing left today; wake for tomorrow's plan
            fire, key, action, cover = next_day_start(day), "next day", None, []
        if action and fire <= now:
            ok, note = dispatch(route(action, moved), dry_run)
            tries[key] = tries.get(key, 0) + 1
            line = f"{iso(now)} {key}: {note}"
            print(line)
            state["log"].append(line)
            if ok or note.startswith("skipped") or tries[key] >= 3:
                state["done"][key] = iso(now)
                for t in cover:
                    state["done"][f"{'fclose' if action == 'freeclose' else 'close'}:{iso(t)}"] = iso(now)
                    if action == "close" and not ok:
                        state["done"][f"closefail:{iso(t)}"] = iso(now)  # let the free closes cover it
            if not dry_run:
                save_state(state_path, state, f"clock: {key} {day.isoformat()}")
            if once:
                return state
            if key not in state["done"]:
                sleep(RETRY_SEC[min(tries[key], len(RETRY_SEC)) - 1])
            continue
        if once:
            return state
        if now >= started + RUN_BUDGET:
            hand_over(state, state_path, day, now, dry_run, sleep)
            return state
        nap = min((fire - now).total_seconds(), WATCH_SEC if rules else MAX_NAP,
                  (started + RUN_BUDGET - now).total_seconds())
        if not rules or ctx.get("said") != (key, fire) or now - ctx.get("said_at", now) >= SAY_EVERY:
            print(f"{iso(now)} next: {key} at {iso(fire)}; sleeping {int(nap)} s")
            ctx["said"], ctx["said_at"] = (key, fire), now
        sleep(max(nap, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true", help="fire anything due now, then stop")
    ap.add_argument("--dry-run", action="store_true", help="don't dispatch, commit or pull")
    ap.add_argument("--check-token", action="store_true", help="test DK_ODDS_DISPATCH with a no-op dk-odds job")
    ap.add_argument("--chain", action="store_true", help="never stop for the night: roll into the next day and hand over")
    args = ap.parse_args()
    if args.check_token:
        ok, note = dispatch("check")
        print(note)
        sys.exit(0 if ok else 1)
    run(once=args.once, dry_run=args.dry_run, chain=args.chain)


if __name__ == "__main__":
    main()
