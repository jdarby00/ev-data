# Test bench report

68936 graded prop sides (both sides of every prop): 45194 NBA, 23742 NFL; 2026-09-13 to 2026-11-30. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | one half only | 52.1% | 50.3% | +1.8% (+0.0% to +3.5%) | +4.8% / -0.1% | -1.6% (n=2581) | 2908 | 208 |
| NBA combo unders PR/RA/PRA | no edge | 51.4% | 50.3% | +1.1% (-0.3% to +2.5%) | +3.3% / -0.3% | -2.9% (n=7366) | 8356 | 208 |
| NBA assists unders | no edge | 50.6% | 50.6% | -0.0% (-1.6% to +1.6%) | +3.6% / -2.5% | -6.9% (n=1955) | 2278 | 208 |
| NBA all unders | no edge | 51.5% | 50.6% | +0.9% (-0.2% to +1.9%) | +2.2% / -0.1% | -3.5% (n=19811) | 22597 | 208 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.8% | 50.2% | +1.6% (-1.5% to +5.0%) | +2.1% / +1.2% | -6.1% (n=650) | 3578 | 141 |
| NFL receiving-yards overs | no edge | 50.9% | 50.0% | +0.9% (-1.4% to +3.3%) | +3.0% / -1.0% | -1.2% (n=690) | 3592 | 141 |
| Favourites 65%+ (both leagues) | no edge | 68.7% | 67.8% | +1.0% (-2.5% to +4.5%) | +0.8% / +1.2% | +1.9% (n=119) | 419 | 191 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 54 | 22.2% | 23.7% |
| 30%–40% | 1833 | 36.1% | 37.1% |
| 40%–45% | 4636 | 41.2% | 42.9% |
| 45%–50% | 23989 | 47.9% | 48.4% |
| 50%–55% | 31890 | 51.6% | 51.2% |
| 55%–60% | 4642 | 58.8% | 57.1% |
| 60%–70% | 1838 | 63.8% | 62.9% |
| 70%–100% | 54 | 77.8% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1260 | 17 | 1226 | 48.6% | 50.3% | -9.1% |
| r15_combo_under | 2723 | 17 | 2655 | 50.5% | 50.2% | -4.7% |
| r15_pra_under | 1340 | 17 | 1307 | 51.0% | 50.2% | -3.8% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
