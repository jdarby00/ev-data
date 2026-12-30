# Test bench report

136676 graded prop sides (both sides of every prop): 90094 NBA, 46582 NFL; 2026-09-13 to 2026-12-29. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | edge (both halves agree) | 51.9% | 50.3% | +1.6% (+0.4% to +2.9%) | +1.7% / +1.5% | -2.3% (n=5676) | 6003 | 396 |
| NBA combo unders PR/RA/PRA | edge (both halves agree) | 51.5% | 50.2% | +1.2% (+0.2% to +2.3%) | +1.2% / +1.2% | -3.0% (n=16048) | 17038 | 396 |
| NBA assists unders | no edge | 50.3% | 50.6% | -0.3% (-1.5% to +0.9%) | +0.3% / -0.8% | -7.0% (n=4111) | 4434 | 396 |
| NBA all unders | one half only | 51.5% | 50.6% | +0.9% (+0.1% to +1.7%) | +0.9% / +0.9% | -3.6% (n=42261) | 45047 | 396 |
| NFL rushing unders (yds, rush+rec, att) | edge (both halves agree) | 56.6% | 50.2% | +6.4% (+4.2% to +8.6%) | +6.2% / +6.6% | +6.6% (n=1521) | 7427 | 202 |
| NFL receiving-yards overs | edge (both halves agree) | 45.9% | 49.9% | -4.0% (-5.7% to -2.2%) | -2.7% / -5.1% | -14.0% (n=1596) | 7403 | 202 |
| Favourites 65%+ (both leagues) | no edge | 68.0% | 68.3% | -0.4% (-3.2% to +2.6%) | -0.1% / -0.6% | -5.3% (n=284) | 777 | 340 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 146 | 28.8% | 23.7% |
| 30%–40% | 3327 | 35.6% | 37.2% |
| 40%–45% | 8743 | 41.4% | 42.9% |
| 45%–50% | 48678 | 47.8% | 48.4% |
| 50%–55% | 63543 | 51.7% | 51.2% |
| 55%–60% | 8756 | 58.6% | 57.1% |
| 60%–70% | 3337 | 64.3% | 62.8% |
| 70%–100% | 146 | 71.2% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
