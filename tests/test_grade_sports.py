"""15 Dec 2026: the NBA grader leaves other sports' legs for their own settle (Jake's 14 Dec mixed ticket: Oilers +1.5 came
back void, so a lost ticket read as won). Run: python3 -I tests/test_grade_sports.py"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pipeline"))
import grade as G  # noqa: E402

D = "2026-12-14"
BOX = ({}, {(D, "WSH"): {"opp": "BOS", "event": "1", "pts": 90}, (D, "BOS"): {"opp": "WSH", "event": "1", "pts": 110},
            (D, "TOR"): {"opp": "NYK", "event": "2", "pts": 90}, (D, "NYK"): {"opp": "TOR", "event": "2", "pts": 99}})
BOS = {"market": "moneyline", "side": "BOS", "game": "WSH@BOS", "price": -277, "league": "nbal"}
EDM = {"market": "spread", "side": "EDM", "game": "EDM@MTL", "line": 1.5, "price": -250, "league": "nhl"}


def grade(legs=None, amends=(), **kw):
    b = {"id": "x", "date": D, "contestant": "jake", "price_source": "slip", "price": 156, "stake": 5, "sport": "other", "game": "PARLAY",
         "market": "other", "side": "parlay", "source": "chat; MIX", **kw}
    if legs:
        b["legs"] = legs
    return G.grade_bet(b, list(amends), BOX, {D}, {}, {}, {})


class Sports(unittest.TestCase):
    def test_another_sports_leg_waits(self):
        r = grade([BOS, EDM])
        self.assertEqual(r["status"], "pending")
        self.assertIn("own settle", r["reason"])

    def test_same_letters_in_the_nba_is_not_its_game(self):
        r = grade([BOS, {"market": "moneyline", "side": "TOR", "game": "TOR@NYK", "price": 120, "league": "nhl"}])
        self.assertEqual(r["status"], "pending")

    def test_an_nba_loss_settles_it_and_a_hand_settle_wins(self):
        self.assertEqual(grade([dict(BOS, side="WSH"), EDM])["result"], "loss")
        self.assertEqual(grade([BOS, EDM], [{"action": "settle", "result": "loss"}])["profit"], -5)

    def test_no_league_on_the_leg(self):
        bare = {k: v for k, v in EDM.items() if k != "league"}
        self.assertEqual(grade([BOS, bare])["status"], "pending")
        self.assertEqual(grade([bare], source="card; CBB")["status"], "pending")
        self.assertEqual(grade(sport="nfl", market="total", side="under", line=37.5, game="PIT@JAX", source="chat")["status"], "pending")

    def test_nba_is_as_before(self):
        self.assertEqual(grade([BOS], sport="nba")["result"], "win")
        self.assertEqual(grade([BOS, {"market": "points", "side": "over", "line": 9.5, "player": "Out Player", "game": "WSH@BOS", "price": -200}],
                               sport="nba")["legs"], ["win", "void"])       # an NBA player who didn't play is still void


if __name__ == "__main__":
    unittest.main()
