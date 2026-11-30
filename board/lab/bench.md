# Test bench report

67182 graded prop sides (both sides of every prop): 43620 NBA, 23562 NFL; 2026-09-13 to 2026-11-29. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.8% | 50.3% | +1.6% (-0.3% to +3.2%) | +4.8% / -0.6% | -2.1% (n=2470) | 2797 | 201 |
| NBA combo unders PR/RA/PRA | no edge | 51.3% | 50.3% | +1.0% (-0.4% to +2.4%) | +3.3% / -0.6% | -3.1% (n=7078) | 8068 | 201 |
| NBA assists unders | no edge | 50.7% | 50.7% | +0.0% (-1.6% to +1.6%) | +3.6% / -2.6% | -6.7% (n=1878) | 2201 | 201 |
| NBA all unders | no edge | 51.4% | 50.6% | +0.8% (-0.3% to +1.8%) | +2.2% / -0.3% | -3.7% (n=19024) | 21810 | 201 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.9% | 50.2% | +1.7% (-1.4% to +5.0%) | +2.1% / +1.4% | -5.6% (n=642) | 3557 | 140 |
| NFL receiving-yards overs | no edge | 50.7% | 50.0% | +0.7% (-1.6% to +3.1%) | +3.0% / -1.2% | -1.7% (n=680) | 3562 | 140 |
| Favourites 65%+ (both leagues) | no edge | 68.3% | 67.7% | +0.6% (-3.1% to +4.0%) | +0.8% / +0.1% | +0.3% (n=110) | 410 | 186 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 51 | 21.6% | 23.8% |
| 30%–40% | 1791 | 36.1% | 37.1% |
| 40%–45% | 4519 | 41.3% | 42.9% |
| 45%–50% | 23305 | 47.9% | 48.4% |
| 50%–55% | 31144 | 51.6% | 51.2% |
| 55%–60% | 4525 | 58.6% | 57.1% |
| 60%–70% | 1796 | 63.8% | 62.9% |
| 70%–100% | 51 | 78.4% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1193 | 16 | 1163 | 48.8% | 50.4% | -8.7% |
| r15_combo_under | 2583 | 16 | 2521 | 50.2% | 50.2% | -5.3% |
| r15_pra_under | 1270 | 16 | 1240 | 50.2% | 50.3% | -5.3% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
