# Test bench report

132918 graded prop sides (both sides of every prop): 86766 NBA, 46152 NFL; 2026-09-13 to 2026-12-27. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | edge (both halves agree) | 52.0% | 50.3% | +1.7% (+0.5% to +3.0%) | +1.7% / +1.7% | -2.1% (n=5441) | 5768 | 383 |
| NBA combo unders PR/RA/PRA | edge (both halves agree) | 51.6% | 50.2% | +1.3% (+0.3% to +2.3%) | +1.2% / +1.4% | -2.7% (n=15378) | 16368 | 383 |
| NBA assists unders | no edge | 50.5% | 50.6% | -0.1% (-1.3% to +1.1%) | +0.6% / -0.7% | -6.7% (n=3959) | 4282 | 383 |
| NBA all unders | one half only | 51.6% | 50.6% | +1.0% (+0.2% to +1.8%) | +0.9% / +1.0% | -3.4% (n=40597) | 43383 | 383 |
| NFL rushing unders (yds, rush+rec, att) | edge (both halves agree) | 56.3% | 50.2% | +6.2% (+4.0% to +8.3%) | +6.2% / +6.1% | +6.1% (n=1510) | 7345 | 201 |
| NFL receiving-yards overs | edge (both halves agree) | 45.9% | 49.9% | -4.0% (-5.7% to -2.3%) | -2.7% / -5.0% | -13.9% (n=1584) | 7336 | 201 |
| Favourites 65%+ (both leagues) | no edge | 68.2% | 68.3% | -0.1% (-2.8% to +2.6%) | -0.3% / +0.1% | -6.4% (n=272) | 760 | 332 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 140 | 25.7% | 23.7% |
| 30%–40% | 3263 | 35.5% | 37.2% |
| 40%–45% | 8514 | 41.3% | 42.9% |
| 45%–50% | 47179 | 47.8% | 48.4% |
| 50%–55% | 61883 | 51.7% | 51.2% |
| 55%–60% | 8526 | 58.6% | 57.1% |
| 60%–70% | 3273 | 64.4% | 62.8% |
| 70%–100% | 140 | 74.3% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
