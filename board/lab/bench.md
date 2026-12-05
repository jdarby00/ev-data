# Test bench report

74688 graded prop sides (both sides of every prop): 50686 NBA, 24002 NFL; 2026-09-13 to 2026-12-04. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.8% | 50.3% | +1.5% (-0.2% to +3.1%) | +4.4% / -0.5% | -2.3% (n=2956) | 3283 | 232 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.3% | +0.9% (-0.4% to +2.2%) | +3.0% / -0.5% | -3.4% (n=8421) | 9411 | 232 |
| NBA assists unders | no edge | 50.8% | 50.6% | +0.1% (-1.2% to +1.6%) | +2.4% / -1.5% | -6.3% (n=2235) | 2558 | 232 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.3% to +1.7%) | +1.8% / -0.1% | -3.8% (n=22557) | 25343 | 232 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.7% | 50.2% | +1.5% (-1.5% to +4.9%) | +2.1% / +1.0% | -6.1% (n=662) | 3613 | 142 |
| NFL receiving-yards overs | no edge | 51.0% | 50.0% | +1.0% (-1.2% to +3.4%) | +3.0% / -0.7% | -0.8% (n=706) | 3640 | 142 |
| Favourites 65%+ (both leagues) | no edge | 68.4% | 67.8% | +0.7% (-2.9% to +4.2%) | +0.8% / +0.5% | +2.8% (n=132) | 437 | 201 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 57 | 24.6% | 23.9% |
| 30%–40% | 1953 | 36.0% | 37.2% |
| 40%–45% | 5041 | 41.4% | 42.9% |
| 45%–50% | 26304 | 47.9% | 48.4% |
| 50%–55% | 34269 | 51.6% | 51.2% |
| 55%–60% | 5049 | 58.5% | 57.1% |
| 60%–70% | 1958 | 63.9% | 62.8% |
| 70%–100% | 57 | 75.4% | 76.1% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1519 | 21 | 1477 | 49.0% | 50.3% | -8.5% |
| r15_combo_under | 3294 | 21 | 3209 | 50.5% | 50.1% | -4.7% |
| r15_pra_under | 1615 | 21 | 1573 | 50.4% | 50.3% | -5.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
