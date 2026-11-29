# Test bench report

62192 graded prop sides (both sides of every prop): 41416 NBA, 20776 NFL; 2026-09-13 to 2026-11-28. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 52.0% | 50.3% | +1.7% (-0.2% to +3.5%) | +5.3% / -0.4% | -1.7% (n=2332) | 2659 | 191 |
| NBA combo unders PR/RA/PRA | no edge | 51.5% | 50.3% | +1.2% (-0.3% to +2.7%) | +3.7% / -0.3% | -2.6% (n=6673) | 7663 | 191 |
| NBA assists unders | no edge | 51.0% | 50.7% | +0.3% (-1.4% to +2.0%) | +3.7% / -1.9% | -6.2% (n=1765) | 2088 | 191 |
| NBA all unders | no edge | 51.6% | 50.6% | +0.9% (-0.2% to +2.1%) | +2.4% / -0.0% | -3.3% (n=17922) | 20708 | 191 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 53.2% | 50.2% | +3.0% (-0.4% to +6.6%) | +2.1% / +4.2% | -2.1% (n=529) | 3102 | 130 |
| NFL receiving-yards overs | no edge | 50.5% | 50.0% | +0.5% (-1.9% to +2.9%) | +3.0% / -2.3% | -2.8% (n=569) | 3116 | 130 |
| Favourites 65%+ (both leagues) | no edge | 68.0% | 67.7% | +0.2% (-3.5% to +3.8%) | +0.6% / -0.4% | +2.0% (n=100) | 387 | 175 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 47 | 23.4% | 23.7% |
| 30%–40% | 1691 | 36.7% | 37.1% |
| 40%–45% | 4241 | 41.4% | 42.9% |
| 45%–50% | 21663 | 47.8% | 48.4% |
| 50%–55% | 28560 | 51.7% | 51.2% |
| 55%–60% | 4247 | 58.6% | 57.1% |
| 60%–70% | 1696 | 63.2% | 62.9% |
| 70%–100% | 47 | 76.6% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1130 | 15 | 1101 | 48.6% | 50.4% | -9.1% |
| r15_combo_under | 2454 | 15 | 2394 | 50.5% | 50.2% | -4.9% |
| r15_pra_under | 1211 | 15 | 1182 | 50.2% | 50.3% | -5.5% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
