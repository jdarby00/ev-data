# Test bench report

99146 graded prop sides (both sides of every prop): 67456 NBA, 31690 NFL; 2026-09-13 to 2026-12-17. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.6% | 50.3% | +1.3% (-0.1% to +2.8%) | +2.9% / +0.0% | -2.7% (n=4072) | 4399 | 304 |
| NBA combo unders PR/RA/PRA | no edge | 51.3% | 50.2% | +1.1% (-0.0% to +2.2%) | +2.1% / +0.3% | -3.1% (n=11566) | 12556 | 304 |
| NBA assists unders | no edge | 50.9% | 50.6% | +0.3% (-1.0% to +1.7%) | +1.6% / -0.9% | -6.0% (n=3081) | 3404 | 304 |
| NBA all unders | no edge | 51.4% | 50.6% | +0.8% (-0.1% to +1.7%) | +1.4% / +0.4% | -3.6% (n=30942) | 33728 | 304 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.6% | 50.2% | +1.4% (-1.3% to +4.3%) | +2.6% / +0.1% | -5.0% (n=935) | 4850 | 171 |
| NFL receiving-yards overs | edge (both halves agree) | 52.6% | 50.0% | +2.6% (+0.6% to +4.7%) | +1.6% / +3.6% | +1.6% (n=999) | 4874 | 171 |
| Favourites 65%+ (both leagues) | no edge | 69.1% | 67.9% | +1.2% (-1.9% to +4.4%) | -1.4% / +4.8% | -0.0% (n=179) | 538 | 257 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 80 | 25.0% | 23.8% |
| 30%–40% | 2502 | 35.3% | 37.2% |
| 40%–45% | 6623 | 40.8% | 42.9% |
| 45%–50% | 35139 | 48.0% | 48.4% |
| 50%–55% | 45582 | 51.6% | 51.2% |
| 55%–60% | 6631 | 59.2% | 57.1% |
| 60%–70% | 2509 | 64.6% | 62.8% |
| 70%–100% | 80 | 75.0% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1936 | 29 | 1886 | 49.7% | 50.3% | -6.9% |
| r15_combo_under | 4192 | 29 | 4092 | 51.0% | 50.1% | -3.8% |
| r15_pra_under | 2031 | 29 | 1982 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
