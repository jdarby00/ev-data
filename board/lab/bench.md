# Test bench report

84990 graded prop sides (both sides of every prop): 57498 NBA, 27492 NFL; 2026-09-13 to 2026-12-11. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | one half only | 52.0% | 50.3% | +1.7% (+0.2% to +3.3%) | +2.7% / +0.9% | -1.8% (n=3398) | 3725 | 261 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.2% | +1.0% (-0.2% to +2.3%) | +2.1% / +0.1% | -3.2% (n=9678) | 10668 | 261 |
| NBA assists unders | no edge | 50.9% | 50.6% | +0.3% (-1.1% to +1.7%) | +1.9% / -1.1% | -6.0% (n=2580) | 2903 | 261 |
| NBA all unders | no edge | 51.4% | 50.6% | +0.8% (-0.1% to +1.8%) | +1.3% / +0.4% | -3.6% (n=25963) | 28749 | 261 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 52.0% | 50.2% | +1.8% (-1.1% to +4.9%) | +2.5% / +0.8% | -5.1% (n=809) | 4165 | 156 |
| NFL receiving-yards overs | no edge | 51.9% | 50.0% | +1.9% (-0.3% to +4.2%) | +1.9% / +1.9% | +0.9% (n=864) | 4197 | 156 |
| Favourites 65%+ (both leagues) | no edge | 69.1% | 67.8% | +1.2% (-2.1% to +4.6%) | -1.4% / +5.6% | +1.7% (n=154) | 482 | 228 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 66 | 21.2% | 23.8% |
| 30%–40% | 2179 | 35.5% | 37.2% |
| 40%–45% | 5735 | 41.3% | 42.9% |
| 45%–50% | 29992 | 48.1% | 48.4% |
| 50%–55% | 39024 | 51.5% | 51.2% |
| 55%–60% | 5743 | 58.7% | 57.1% |
| 60%–70% | 2185 | 64.4% | 62.8% |
| 70%–100% | 66 | 78.8% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1820 | 27 | 1773 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 3959 | 27 | 3864 | 50.8% | 50.1% | -4.1% |
| r15_pra_under | 1926 | 27 | 1879 | 50.8% | 50.2% | -4.2% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
