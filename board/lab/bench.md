# Test bench report

113466 graded prop sides (both sides of every prop): 77256 NBA, 36210 NFL; 2026-09-13 to 2026-12-22. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | edge (both halves agree) | 51.6% | 50.3% | +1.3% (+0.1% to +2.7%) | +1.7% / +1.0% | -2.7% (n=4769) | 5096 | 343 |
| NBA combo unders PR/RA/PRA | one half only | 51.3% | 50.2% | +1.1% (+0.1% to +2.1%) | +1.3% / +1.0% | -3.1% (n=13497) | 14487 | 343 |
| NBA assists unders | no edge | 50.6% | 50.6% | -0.0% (-1.3% to +1.3%) | +0.7% / -0.7% | -6.5% (n=3532) | 3855 | 343 |
| NBA all unders | no edge | 51.4% | 50.6% | +0.8% (-0.1% to +1.6%) | +0.9% / +0.7% | -3.9% (n=35842) | 38628 | 343 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 50.9% | 50.2% | +0.7% (-1.9% to +3.2%) | +2.9% / -1.8% | -5.7% (n=1110) | 5566 | 186 |
| NFL receiving-yards overs | edge (both halves agree) | 52.6% | 50.0% | +2.6% (+0.7% to +4.6%) | +1.1% / +4.3% | +2.1% (n=1174) | 5642 | 186 |
| Favourites 65%+ (both leagues) | no edge | 68.3% | 68.2% | +0.1% (-2.9% to +3.2%) | -1.0% / +1.3% | -6.0% (n=220) | 621 | 293 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 106 | 25.5% | 23.6% |
| 30%–40% | 2811 | 35.5% | 37.2% |
| 40%–45% | 7474 | 40.9% | 42.9% |
| 45%–50% | 40523 | 47.9% | 48.4% |
| 50%–55% | 52142 | 51.7% | 51.2% |
| 55%–60% | 7485 | 59.0% | 57.1% |
| 60%–70% | 2819 | 64.4% | 62.8% |
| 70%–100% | 106 | 74.5% | 76.4% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
