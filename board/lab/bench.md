# Test bench report

91558 graded prop sides (both sides of every prop): 60358 NBA, 31200 NFL; 2026-09-13 to 2026-12-13. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.8% | 50.3% | +1.5% (-0.0% to +3.0%) | +2.8% / +0.4% | -2.4% (n=3584) | 3911 | 275 |
| NBA combo unders PR/RA/PRA | no edge | 51.2% | 50.2% | +0.9% (-0.3% to +2.1%) | +2.1% / -0.0% | -3.4% (n=10209) | 11199 | 275 |
| NBA assists unders | no edge | 50.8% | 50.6% | +0.2% (-1.1% to +1.6%) | +1.6% / -1.0% | -6.2% (n=2740) | 3063 | 275 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.2% to +1.6%) | +1.3% / +0.2% | -3.8% (n=27393) | 30179 | 275 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.3% | 50.2% | +1.1% (-1.5% to +4.0%) | +2.5% / -0.3% | -5.4% (n=913) | 4776 | 169 |
| NFL receiving-yards overs | edge (both halves agree) | 52.3% | 50.0% | +2.4% (+0.4% to +4.4%) | +1.9% / +2.9% | +1.1% (n=978) | 4793 | 169 |
| Favourites 65%+ (both leagues) | no edge | 69.5% | 68.0% | +1.5% (-1.8% to +4.7%) | -1.4% / +5.9% | +2.7% (n=162) | 518 | 243 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 77 | 23.4% | 23.8% |
| 30%–40% | 2322 | 35.1% | 37.2% |
| 40%–45% | 6102 | 41.2% | 42.9% |
| 45%–50% | 32119 | 48.1% | 48.4% |
| 50%–55% | 42423 | 51.5% | 51.2% |
| 55%–60% | 6110 | 58.8% | 57.1% |
| 60%–70% | 2328 | 64.8% | 62.8% |
| 70%–100% | 77 | 76.6% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1936 | 29 | 1886 | 49.7% | 50.3% | -6.9% |
| r15_combo_under | 4192 | 29 | 4092 | 51.0% | 50.1% | -3.8% |
| r15_pra_under | 2031 | 29 | 1982 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
