# Test bench report

81190 graded prop sides (both sides of every prop): 53900 NBA, 27290 NFL; 2026-09-13 to 2026-12-07. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | one half only | 51.9% | 50.3% | +1.6% (+0.0% to +3.2%) | +3.3% / +0.3% | -2.0% (n=3168) | 3495 | 245 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.2% | +0.9% (-0.3% to +2.2%) | +1.9% / +0.2% | -3.3% (n=9021) | 10011 | 245 |
| NBA assists unders | no edge | 50.6% | 50.6% | -0.0% (-1.4% to +1.4%) | +1.9% / -1.6% | -6.6% (n=2393) | 2716 | 245 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.2% to +1.7%) | +1.3% / +0.2% | -3.8% (n=24164) | 26950 | 245 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.7% | 50.2% | +1.5% (-1.5% to +4.6%) | +2.1% / +0.7% | -6.1% (n=800) | 4137 | 155 |
| NFL receiving-yards overs | no edge | 51.8% | 50.0% | +1.8% (-0.4% to +4.1%) | +1.5% / +2.3% | +0.7% (n=855) | 4170 | 155 |
| Favourites 65%+ (both leagues) | no edge | 68.6% | 67.8% | +0.8% (-2.6% to +4.2%) | +0.7% / +0.8% | +0.9% (n=147) | 471 | 220 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 63 | 22.2% | 23.8% |
| 30%–40% | 2089 | 35.8% | 37.1% |
| 40%–45% | 5436 | 41.3% | 42.9% |
| 45%–50% | 28515 | 48.1% | 48.4% |
| 50%–55% | 37485 | 51.5% | 51.2% |
| 55%–60% | 5444 | 58.6% | 57.1% |
| 60%–70% | 2095 | 64.2% | 62.8% |
| 70%–100% | 63 | 77.8% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1662 | 25 | 1593 | 49.0% | 50.3% | -8.5% |
| r15_combo_under | 3618 | 25 | 3478 | 50.5% | 50.1% | -4.6% |
| r15_pra_under | 1764 | 25 | 1698 | 50.7% | 50.3% | -4.5% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
