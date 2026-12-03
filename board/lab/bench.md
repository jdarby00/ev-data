# Test bench report

73238 graded prop sides (both sides of every prop): 49496 NBA, 23742 NFL; 2026-09-13 to 2026-12-02. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.9% | 50.3% | +1.6% (-0.0% to +3.3%) | +4.5% / -0.1% | -2.0% (n=2878) | 3205 | 227 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.3% | +0.9% (-0.4% to +2.3%) | +3.3% / -0.5% | -3.3% (n=8191) | 9181 | 227 |
| NBA assists unders | no edge | 50.6% | 50.6% | -0.0% (-1.4% to +1.5%) | +3.2% / -2.1% | -6.6% (n=2175) | 2498 | 227 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.3% to +1.7%) | +2.0% / -0.2% | -3.9% (n=21962) | 24748 | 227 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.8% | 50.2% | +1.6% (-1.5% to +5.0%) | +2.1% / +1.2% | -6.1% (n=650) | 3578 | 141 |
| NFL receiving-yards overs | no edge | 50.9% | 50.0% | +0.9% (-1.4% to +3.3%) | +3.0% / -1.0% | -1.2% (n=690) | 3592 | 141 |
| Favourites 65%+ (both leagues) | no edge | 69.0% | 67.7% | +1.3% (-2.1% to +4.9%) | +0.7% / +2.1% | +3.1% (n=126) | 426 | 196 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 54 | 22.2% | 23.7% |
| 30%–40% | 1910 | 36.0% | 37.2% |
| 40%–45% | 4949 | 41.5% | 42.9% |
| 45%–50% | 25748 | 47.9% | 48.4% |
| 50%–55% | 33652 | 51.6% | 51.2% |
| 55%–60% | 4956 | 58.5% | 57.1% |
| 60%–70% | 1915 | 64.0% | 62.8% |
| 70%–100% | 54 | 77.8% | 76.3% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1464 | 19 | 1422 | 48.7% | 50.3% | -9.0% |
| r15_combo_under | 3169 | 19 | 3084 | 50.5% | 50.1% | -4.7% |
| r15_pra_under | 1555 | 19 | 1513 | 50.6% | 50.3% | -4.7% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
