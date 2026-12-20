# Test bench report

103786 graded prop sides (both sides of every prop): 71530 NBA, 32256 NFL; 2026-09-13 to 2026-12-19. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | one half only | 51.7% | 50.3% | +1.4% (+0.0% to +2.8%) | +2.8% / +0.3% | -2.6% (n=4364) | 4691 | 320 |
| NBA combo unders PR/RA/PRA | one half only | 51.4% | 50.2% | +1.2% (+0.1% to +2.3%) | +2.0% / +0.6% | -2.9% (n=12369) | 13359 | 320 |
| NBA assists unders | no edge | 50.5% | 50.6% | -0.1% (-1.4% to +1.2%) | +1.5% / -1.5% | -6.8% (n=3270) | 3593 | 320 |
| NBA all unders | one half only | 51.5% | 50.6% | +0.9% (+0.0% to +1.7%) | +1.4% / +0.4% | -3.6% (n=32979) | 35765 | 320 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.6% | 50.2% | +1.4% (-1.3% to +4.2%) | +3.0% / -1.0% | -4.7% (n=959) | 4944 | 173 |
| NFL receiving-yards overs | edge (both halves agree) | 52.9% | 50.0% | +2.9% (+0.9% to +4.9%) | +1.1% / +5.4% | +2.5% (n=1025) | 4977 | 173 |
| Favourites 65%+ (both leagues) | no edge | 68.3% | 68.0% | +0.3% (-2.7% to +3.5%) | -1.6% / +2.7% | -3.1% (n=196) | 565 | 269 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 89 | 25.8% | 23.9% |
| 30%–40% | 2605 | 35.4% | 37.2% |
| 40%–45% | 6932 | 40.9% | 42.9% |
| 45%–50% | 36970 | 47.9% | 48.4% |
| 50%–55% | 47546 | 51.6% | 51.2% |
| 55%–60% | 6943 | 59.0% | 57.1% |
| 60%–70% | 2612 | 64.5% | 62.8% |
| 70%–100% | 89 | 74.2% | 76.1% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1947 | 30 | 1897 | 49.7% | 50.3% | -7.1% |
| r15_combo_under | 4213 | 30 | 4113 | 51.0% | 50.1% | -3.8% |
| r15_pra_under | 2044 | 30 | 1995 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
