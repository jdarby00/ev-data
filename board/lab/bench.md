# Test bench report

140864 graded prop sides (both sides of every prop): 93774 NBA, 47090 NFL; 2026-09-13 to 2026-12-31. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | edge (both halves agree) | 51.9% | 50.3% | +1.6% (+0.3% to +2.8%) | +1.6% / +1.6% | -2.3% (n=5943) | 6270 | 411 |
| NBA combo unders PR/RA/PRA | edge (both halves agree) | 51.5% | 50.2% | +1.3% (+0.3% to +2.3%) | +1.0% / +1.5% | -2.9% (n=16774) | 17764 | 411 |
| NBA assists unders | no edge | 50.5% | 50.6% | -0.1% (-1.3% to +1.1%) | +0.0% / -0.3% | -6.7% (n=4283) | 4606 | 411 |
| NBA all unders | one half only | 51.5% | 50.6% | +0.9% (+0.1% to +1.7%) | +0.8% / +1.1% | -3.6% (n=44101) | 46887 | 411 |
| NFL rushing unders (yds, rush+rec, att) | edge (both halves agree) | 56.6% | 50.2% | +6.4% (+4.2% to +8.6%) | +6.4% / +6.4% | +6.8% (n=1541) | 7512 | 203 |
| NFL receiving-yards overs | edge (both halves agree) | 46.1% | 49.9% | -3.8% (-5.5% to -2.0%) | -2.8% / -4.6% | -13.5% (n=1613) | 7483 | 203 |
| Favourites 65%+ (both leagues) | no edge | 68.2% | 68.3% | -0.1% (-2.8% to +2.7%) | -0.1% / -0.1% | -5.0% (n=295) | 793 | 348 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 148 | 28.4% | 23.7% |
| 30%–40% | 3414 | 35.6% | 37.2% |
| 40%–45% | 8992 | 41.4% | 42.9% |
| 45%–50% | 50369 | 47.8% | 48.4% |
| 50%–55% | 65364 | 51.7% | 51.2% |
| 55%–60% | 9005 | 58.6% | 57.1% |
| 60%–70% | 3424 | 64.4% | 62.8% |
| 70%–100% | 148 | 71.6% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
