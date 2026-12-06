# Test bench report

75218 graded prop sides (both sides of every prop): 51216 NBA, 24002 NFL; 2026-09-13 to 2026-12-05. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.8% | 50.3% | +1.5% (-0.1% to +3.1%) | +3.4% / +0.1% | -2.2% (n=2992) | 3319 | 234 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.3% | +0.9% (-0.4% to +2.2%) | +2.0% / +0.1% | -3.3% (n=8526) | 9516 | 234 |
| NBA assists unders | no edge | 50.7% | 50.6% | +0.1% (-1.3% to +1.5%) | +2.4% / -1.8% | -6.4% (n=2261) | 2584 | 234 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.3% to +1.6%) | +1.3% / +0.1% | -3.9% (n=22822) | 25608 | 234 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.7% | 50.2% | +1.5% (-1.5% to +4.9%) | +2.1% / +1.0% | -6.1% (n=662) | 3613 | 142 |
| NFL receiving-yards overs | no edge | 51.0% | 50.0% | +1.0% (-1.2% to +3.4%) | +3.0% / -0.7% | -0.8% (n=706) | 3640 | 142 |
| Favourites 65%+ (both leagues) | no edge | 68.4% | 67.8% | +0.7% (-2.9% to +4.2%) | +0.8% / +0.5% | +2.8% (n=132) | 437 | 201 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 57 | 24.6% | 23.9% |
| 30%–40% | 1958 | 36.0% | 37.2% |
| 40%–45% | 5089 | 41.4% | 42.9% |
| 45%–50% | 26516 | 47.9% | 48.4% |
| 50%–55% | 34481 | 51.6% | 51.2% |
| 55%–60% | 5097 | 58.6% | 57.1% |
| 60%–70% | 1963 | 64.0% | 62.8% |
| 70%–100% | 57 | 75.4% | 76.1% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1538 | 22 | 1496 | 48.9% | 50.3% | -8.5% |
| r15_combo_under | 3341 | 22 | 3256 | 50.6% | 50.1% | -4.6% |
| r15_pra_under | 1636 | 22 | 1594 | 50.4% | 50.3% | -5.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
