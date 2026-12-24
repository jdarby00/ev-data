# Test bench report

117232 graded prop sides (both sides of every prop): 81022 NBA, 36210 NFL; 2026-09-13 to 2026-12-23. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | edge (both halves agree) | 51.9% | 50.3% | +1.6% (+0.3% to +3.0%) | +1.7% / +1.6% | -2.2% (n=5039) | 5366 | 358 |
| NBA combo unders PR/RA/PRA | edge (both halves agree) | 51.6% | 50.2% | +1.3% (+0.3% to +2.4%) | +1.3% / +1.4% | -2.7% (n=14242) | 15232 | 358 |
| NBA assists unders | no edge | 50.4% | 50.6% | -0.1% (-1.4% to +1.2%) | +0.7% / -0.8% | -6.7% (n=3709) | 4032 | 358 |
| NBA all unders | one half only | 51.5% | 50.6% | +0.9% (+0.1% to +1.7%) | +0.9% / +0.9% | -3.6% (n=37725) | 40511 | 358 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 50.9% | 50.2% | +0.7% (-1.9% to +3.2%) | +2.9% / -1.8% | -5.7% (n=1110) | 5566 | 186 |
| NFL receiving-yards overs | edge (both halves agree) | 52.6% | 50.0% | +2.6% (+0.7% to +4.6%) | +1.1% / +4.3% | +2.1% (n=1174) | 5642 | 186 |
| Favourites 65%+ (both leagues) | no edge | 68.3% | 68.2% | +0.2% (-2.7% to +3.1%) | -1.0% / +1.4% | -5.7% (n=234) | 635 | 304 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 109 | 25.7% | 23.5% |
| 30%–40% | 2897 | 35.5% | 37.2% |
| 40%–45% | 7725 | 41.1% | 42.9% |
| 45%–50% | 42063 | 47.8% | 48.4% |
| 50%–55% | 53686 | 51.7% | 51.2% |
| 55%–60% | 7737 | 58.8% | 57.1% |
| 60%–70% | 2906 | 64.5% | 62.8% |
| 70%–100% | 109 | 74.3% | 76.5% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
