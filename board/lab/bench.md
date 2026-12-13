# Test bench report

86646 graded prop sides (both sides of every prop): 59154 NBA, 27492 NFL; 2026-09-13 to 2026-12-12. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | one half only | 52.0% | 50.3% | +1.7% (+0.2% to +3.2%) | +2.8% / +0.9% | -1.8% (n=3507) | 3834 | 269 |
| NBA combo unders PR/RA/PRA | no edge | 51.3% | 50.2% | +1.0% (-0.1% to +2.2%) | +2.1% / +0.1% | -3.1% (n=9995) | 10985 | 269 |
| NBA assists unders | no edge | 50.9% | 50.6% | +0.3% (-1.1% to +1.7%) | +1.6% / -0.9% | -6.0% (n=2674) | 2997 | 269 |
| NBA all unders | no edge | 51.5% | 50.6% | +0.8% (-0.0% to +1.7%) | +1.3% / +0.4% | -3.6% (n=26791) | 29577 | 269 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 52.0% | 50.2% | +1.8% (-1.1% to +4.9%) | +2.5% / +0.8% | -5.1% (n=809) | 4165 | 156 |
| NFL receiving-yards overs | no edge | 51.9% | 50.0% | +1.9% (-0.3% to +4.2%) | +1.9% / +1.9% | +0.9% (n=864) | 4197 | 156 |
| Favourites 65%+ (both leagues) | no edge | 69.2% | 67.8% | +1.3% (-2.1% to +4.7%) | -1.4% / +5.8% | +2.0% (n=155) | 483 | 229 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 66 | 21.2% | 23.8% |
| 30%–40% | 2203 | 35.4% | 37.2% |
| 40%–45% | 5853 | 41.3% | 42.9% |
| 45%–50% | 30676 | 48.1% | 48.4% |
| 50%–55% | 39712 | 51.5% | 51.2% |
| 55%–60% | 5861 | 58.7% | 57.1% |
| 60%–70% | 2209 | 64.5% | 62.8% |
| 70%–100% | 66 | 78.8% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1898 | 28 | 1849 | 49.8% | 50.3% | -6.9% |
| r15_combo_under | 4121 | 28 | 4022 | 51.0% | 50.1% | -3.7% |
| r15_pra_under | 1999 | 28 | 1950 | 50.9% | 50.2% | -4.1% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
