# Test bench report

74196 graded prop sides (both sides of every prop): 50194 NBA, 24002 NFL; 2026-09-13 to 2026-12-03. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.8% | 50.3% | +1.5% (-0.1% to +3.1%) | +4.4% / -0.4% | -2.2% (n=2924) | 3251 | 230 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.3% | +0.9% (-0.4% to +2.2%) | +3.0% / -0.5% | -3.4% (n=8326) | 9316 | 230 |
| NBA assists unders | no edge | 50.7% | 50.7% | +0.1% (-1.4% to +1.5%) | +2.4% / -1.7% | -6.5% (n=2211) | 2534 | 230 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.3% to +1.6%) | +1.8% / -0.2% | -3.9% (n=22311) | 25097 | 230 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.7% | 50.2% | +1.5% (-1.5% to +4.9%) | +2.1% / +1.0% | -6.1% (n=662) | 3613 | 142 |
| NFL receiving-yards overs | no edge | 51.0% | 50.0% | +1.0% (-1.2% to +3.4%) | +3.0% / -0.7% | -0.8% (n=706) | 3640 | 142 |
| Favourites 65%+ (both leagues) | no edge | 68.3% | 67.8% | +0.5% (-3.1% to +4.1%) | +0.8% / +0.1% | +2.1% (n=130) | 435 | 199 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 57 | 24.6% | 23.9% |
| 30%–40% | 1940 | 36.0% | 37.2% |
| 40%–45% | 5005 | 41.4% | 42.9% |
| 45%–50% | 26108 | 47.9% | 48.4% |
| 50%–55% | 34072 | 51.6% | 51.2% |
| 55%–60% | 5012 | 58.5% | 57.1% |
| 60%–70% | 1945 | 63.9% | 62.8% |
| 70%–100% | 57 | 75.4% | 76.1% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1499 | 20 | 1457 | 48.9% | 50.4% | -8.7% |
| r15_combo_under | 3244 | 20 | 3159 | 50.5% | 50.1% | -4.8% |
| r15_pra_under | 1593 | 20 | 1551 | 50.5% | 50.3% | -4.9% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
