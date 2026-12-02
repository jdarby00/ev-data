# Test bench report

70848 graded prop sides (both sides of every prop): 47106 NBA, 23742 NFL; 2026-09-13 to 2026-12-01. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | one half only | 52.2% | 50.3% | +1.9% (+0.2% to +3.6%) | +4.5% / +0.2% | -1.4% (n=2712) | 3039 | 216 |
| NBA combo unders PR/RA/PRA | no edge | 51.4% | 50.3% | +1.2% (-0.2% to +2.4%) | +3.3% / -0.3% | -2.8% (n=7732) | 8722 | 216 |
| NBA assists unders | no edge | 50.7% | 50.7% | +0.0% (-1.5% to +1.6%) | +3.2% / -2.2% | -6.6% (n=2056) | 2379 | 216 |
| NBA all unders | no edge | 51.5% | 50.6% | +0.8% (-0.2% to +1.9%) | +2.0% / +0.0% | -3.5% (n=20767) | 23553 | 216 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.8% | 50.2% | +1.6% (-1.5% to +5.0%) | +2.1% / +1.2% | -6.1% (n=650) | 3578 | 141 |
| NFL receiving-yards overs | no edge | 50.9% | 50.0% | +0.9% (-1.4% to +3.3%) | +3.0% / -1.0% | -1.2% (n=690) | 3592 | 141 |
| Favourites 65%+ (both leagues) | no edge | 68.9% | 67.7% | +1.2% (-2.1% to +4.8%) | +0.7% / +2.0% | +2.8% (n=125) | 425 | 195 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 54 | 22.2% | 23.7% |
| 30%–40% | 1866 | 36.1% | 37.2% |
| 40%–45% | 4769 | 41.3% | 42.9% |
| 45%–50% | 24779 | 47.9% | 48.4% |
| 50%–55% | 32679 | 51.6% | 51.2% |
| 55%–60% | 4776 | 58.6% | 57.1% |
| 60%–70% | 1871 | 63.8% | 62.8% |
| 70%–100% | 54 | 77.8% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1347 | 18 | 1311 | 48.7% | 50.3% | -9.0% |
| r15_combo_under | 2911 | 18 | 2839 | 50.7% | 50.1% | -4.5% |
| r15_pra_under | 1428 | 18 | 1393 | 51.1% | 50.3% | -3.7% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
