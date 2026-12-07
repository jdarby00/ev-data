# Test bench report

79946 graded prop sides (both sides of every prop): 52888 NBA, 27058 NFL; 2026-09-13 to 2026-12-06. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.6% | 50.3% | +1.4% (-0.2% to +3.0%) | +3.4% / -0.1% | -2.5% (n=3100) | 3427 | 241 |
| NBA combo unders PR/RA/PRA | no edge | 51.0% | 50.2% | +0.8% (-0.4% to +2.1%) | +2.0% / -0.1% | -3.6% (n=8828) | 9818 | 241 |
| NBA assists unders | no edge | 50.5% | 50.6% | -0.1% (-1.5% to +1.4%) | +2.4% / -2.0% | -6.8% (n=2340) | 2663 | 241 |
| NBA all unders | no edge | 51.2% | 50.6% | +0.6% (-0.3% to +1.6%) | +1.3% / +0.0% | -4.1% (n=23658) | 26444 | 241 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.8% | 50.2% | +1.6% (-1.3% to +4.7%) | +2.1% / +0.9% | -5.9% (n=788) | 4097 | 154 |
| NFL receiving-yards overs | no edge | 51.7% | 50.0% | +1.7% (-0.5% to +3.9%) | +1.5% / +2.0% | +0.3% (n=845) | 4131 | 154 |
| Favourites 65%+ (both leagues) | no edge | 68.5% | 67.8% | +0.7% (-2.8% to +4.2%) | +0.7% / +0.7% | +1.1% (n=144) | 467 | 216 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 63 | 22.2% | 23.8% |
| 30%–40% | 2066 | 35.8% | 37.2% |
| 40%–45% | 5348 | 41.4% | 42.9% |
| 45%–50% | 28047 | 48.0% | 48.4% |
| 50%–55% | 36931 | 51.5% | 51.2% |
| 55%–60% | 5356 | 58.5% | 57.1% |
| 60%–70% | 2072 | 64.1% | 62.8% |
| 70%–100% | 63 | 77.8% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1594 | 23 | 1552 | 48.8% | 50.4% | -8.8% |
| r15_combo_under | 3478 | 23 | 3391 | 50.4% | 50.1% | -4.8% |
| r15_pra_under | 1699 | 23 | 1656 | 50.4% | 50.3% | -5.1% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
