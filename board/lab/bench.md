# Test bench report

102082 graded prop sides (both sides of every prop): 70392 NBA, 31690 NFL; 2026-09-13 to 2026-12-18. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.6% | 50.3% | +1.3% (-0.1% to +2.8%) | +2.8% / +0.2% | -2.7% (n=4280) | 4607 | 316 |
| NBA combo unders PR/RA/PRA | one half only | 51.4% | 50.2% | +1.2% (+0.0% to +2.2%) | +2.0% / +0.5% | -3.0% (n=12143) | 13133 | 316 |
| NBA assists unders | no edge | 50.5% | 50.6% | -0.1% (-1.4% to +1.2%) | +1.5% / -1.5% | -6.8% (n=3214) | 3537 | 316 |
| NBA all unders | no edge | 51.4% | 50.6% | +0.8% (-0.0% to +1.7%) | +1.4% / +0.3% | -3.7% (n=32410) | 35196 | 316 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.6% | 50.2% | +1.4% (-1.3% to +4.3%) | +2.6% / +0.1% | -5.0% (n=935) | 4850 | 171 |
| NFL receiving-yards overs | edge (both halves agree) | 52.6% | 50.0% | +2.6% (+0.6% to +4.7%) | +1.6% / +3.6% | +1.6% (n=999) | 4874 | 171 |
| Favourites 65%+ (both leagues) | no edge | 68.7% | 67.9% | +0.7% (-2.4% to +3.9%) | -1.6% / +3.9% | -2.2% (n=190) | 549 | 264 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 81 | 24.7% | 23.7% |
| 30%–40% | 2562 | 35.5% | 37.2% |
| 40%–45% | 6824 | 40.8% | 42.9% |
| 45%–50% | 36342 | 48.0% | 48.4% |
| 50%–55% | 46791 | 51.6% | 51.2% |
| 55%–60% | 6832 | 59.1% | 57.1% |
| 60%–70% | 2569 | 64.4% | 62.8% |
| 70%–100% | 81 | 75.3% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1936 | 29 | 1886 | 49.7% | 50.3% | -6.9% |
| r15_combo_under | 4192 | 29 | 4092 | 51.0% | 50.1% | -3.8% |
| r15_pra_under | 2031 | 29 | 1982 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
