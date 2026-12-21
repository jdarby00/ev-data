"""Offline tests for the news watch and the late re-checks. Run: python3 -I tests/test_newswatch.py"""
import datetime as dt
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pipeline"))
import clock as C  # noqa: E402
import newswatch as N  # noqa: E402

UTC, DAY = dt.timezone.utc, dt.date(2026, 12, 21)   # a Monday: fixed re-checks at 5:40, 6:20, 6:52 and 7:05 pm ET


def at(h, m=0, d=21):
    return dt.datetime(2026, 12, d, h, m, tzinfo=UTC)


CARD = {"date": "2026-12-21", "watch": [
    ["nba", "", "10", "2026-12-22T00:30Z", "Jalen Green"], ["nba", "", "11", "2026-12-22T03:00Z", "T.J. McConnell"],
    ["nhl", "", "20", "2026-12-22T03:10Z", ""], ["soccer", "eng.1", "30", "2026-12-21T20:00Z", ""]]}


class World:
    def __init__(self):
        self.inj, self.goalie, self.xi, self.calls = [], "A", 0, []

    def __call__(self, url):
        self.calls.append(url)
        if "basketball/nba/injuries" in url:
            return {"injuries": [{"injuries": [{"athlete": {"displayName": n}, "status": s, "shortComment": c} for n, s, c in self.inj]}]}
        if "hockey" in url:
            return {"events": [{"id": "20", "competitions": [{"competitors": [{"probables": [{"athlete": {"displayName": self.goalie}}]}]}]}]}
        if "summary" in url:
            return {"rosters": [{"roster": [{"starter": True}] * self.xi}] * 2}
        raise AssertionError(url)


OTHER = ("Somebody Else", "Out", "He is out.")


class Watch(unittest.TestCase):
    def test_only_a_change_for_someone_on_the_card_counts(self):
        w, s = World(), {}
        w.inj = [OTHER]
        go = lambda m: N.watch(s, N.legs(CARD, DAY, at(23, m)), at(23, m), w)  # noqa: E731
        self.assertEqual(go(0), 0)                        # the first look only remembers
        w.inj = [OTHER, ("Another Man", "Out", "")]
        self.assertEqual(go(5), 0)                        # nobody on the card
        w.inj.append(("TJ McConnell", "Day-To-Day", "McConnell (ankle) is questionable for Monday."))
        self.assertEqual(go(7), 0)                        # too soon to look again
        self.assertEqual(go(10), 1)
        self.assertEqual(go(15), 0)                       # said once
        w.goalie = "B"
        self.assertEqual(go(20), 1)
        self.assertNotIn("cconnell", json.dumps(s).lower())   # the state file is public

    def test_a_dead_or_empty_page_is_never_a_change(self):
        w, s = World(), {}
        w.inj = [("Jalen Green", "Out", "out"), OTHER]
        N.watch(s, N.legs(CARD, DAY, at(23)), at(23), w)
        w.inj = []
        self.assertEqual(N.watch(s, N.legs(CARD, DAY, at(23, 5)), at(23, 5), w), 0)
        self.assertEqual(N.watch(s, N.legs(CARD, DAY, at(23, 10)), at(23, 10), lambda u: None), 0)

    def test_line_ups_when_they_come_out(self):
        w, s = World(), {}
        w.inj = [OTHER]
        want = lambda t: N.legs(CARD, DAY, t)  # noqa: E731
        N.watch(s, want(at(18)), at(18), w)
        self.assertFalse([u for u in w.calls if "summary" in u], "two hours out: not looked for yet")
        self.assertEqual(N.watch(s, want(at(18, 50)), at(18, 50), w), 0)
        w.xi = 11
        self.assertEqual(N.watch(s, want(at(19)), at(19), w), 1)

    def test_nothing_to_look_at(self):
        w = World()
        self.assertEqual(N.legs(CARD, dt.date(2026, 12, 22), at(23)), [])       # yesterday's card
        self.assertEqual(N.legs(CARD, DAY, at(4, d=22)), [])                    # everything has started
        self.assertEqual(N.legs({"date": "2026-12-21"}, DAY, at(23)), [])        # a card from before the watch list
        self.assertEqual((N.watch({}, [], at(23), w), w.calls), (0, []))


class Late(unittest.TestCase):
    def late(self, now, done=None):
        return [(C.iso(f), a) for f, k, a, _ in C.plan(now, DAY, None, {"groups": {}}, done or {}, (), CARD) if k.startswith("lcheck")]

    def test_groups_the_fixed_checks_miss(self):
        # 3:00 pm ET kickoff and the 10:00/10:10 pm pair; 7:30 pm is covered by the 6:52 and 7:05 checks
        self.assertEqual(self.late(at(12)), [("2026-12-21T19:20:00Z", "ops:recheck:late"), ("2026-12-22T02:20:00Z", "ops:recheck:late")])
        self.assertEqual(self.late(at(3, d=22)), [])      # never after the start
        done = {"lcheck@2026-12-21T19:20:00Z": "x"}
        self.assertEqual([t for t, _ in self.late(at(19, 21), done)], ["2026-12-22T02:20:00Z"])
        self.assertEqual(C.target("ops:recheck:late")[2], {"job": "recheck", "mode": "late"})


class Loop(unittest.TestCase):
    def test_one_recheck_then_a_pause(self):
        w, ctx, state, sent = World(), {}, {"done": {}, "log": []}, []
        ctx["state_path"] = "x"
        w.inj = [OTHER]
        with mock.patch.object(C, "dispatch", lambda a, dry=False: (sent.append(a) or True, "dispatched")), mock.patch.object(C, "save_state", lambda *a: True):
            look = lambda m: C.news_look(ctx, state, CARD, DAY, at(23, m), w, False)  # noqa: E731
            look(0)
            w.goalie = "B"
            look(5)
            self.assertEqual(sent, ["ops:recheck:news"])
            w.goalie = "C"
            look(10)
            self.assertEqual(len(sent), 1)                # 5 minutes after the last one: waits
            look(13)
            self.assertEqual(len(sent), 2)                # and goes at the next look, change remembered
            C.news_look(ctx, state, CARD, DAY, at(23, 30), lambda u: 1 / 0, False)   # never raises
        self.assertIn("ZeroDivisionError", state["log"][-1])


if __name__ == "__main__":
    unittest.main()
