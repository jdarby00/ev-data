# Test bench report

126510 graded prop sides (both sides of every prop): 83960 NBA, 42550 NFL; 2026-09-13 to 2026-12-26. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | edge (both halves agree) | 52.0% | 50.3% | +1.7% (+0.4% to +3.0%) | +1.4% / +1.9% | -2.0% (n=5241) | 5568 | 371 |
| NBA combo unders PR/RA/PRA | edge (both halves agree) | 51.6% | 50.2% | +1.4% (+0.3% to +2.4%) | +1.1% / +1.6% | -2.7% (n=14815) | 15805 | 371 |
| NBA assists unders | no edge | 50.5% | 50.6% | -0.1% (-1.3% to +1.2%) | +0.5% / -0.6% | -6.7% (n=3842) | 4165 | 371 |
| NBA all unders | one half only | 51.6% | 50.6% | +1.0% (+0.2% to +1.8%) | +0.8% / +1.1% | -3.4% (n=39194) | 41980 | 371 |
| NFL rushing unders (yds, rush+rec, att) | edge (both halves agree) | 56.0% | 50.2% | +5.8% (+3.6% to +8.1%) | +6.2% / +5.4% | +5.9% (n=1384) | 6737 | 192 |
| NFL receiving-yards overs | edge (both halves agree) | 46.7% | 49.9% | -3.3% (-5.2% to -1.4%) | -2.3% / -4.2% | -11.9% (n=1454) | 6757 | 192 |
| Favourites 65%+ (both leagues) | no edge | 69.0% | 68.3% | +0.6% (-2.1% to +3.4%) | -0.3% / +1.6% | -6.8% (n=258) | 715 | 318 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 134 | 25.4% | 23.6% |
| 30%–40% | 3136 | 35.5% | 37.2% |
| 40%–45% | 8199 | 41.3% | 42.9% |
| 45%–50% | 45037 | 47.9% | 48.4% |
| 50%–55% | 58513 | 51.6% | 51.2% |
| 55%–60% | 8212 | 58.6% | 57.1% |
| 60%–70% | 3145 | 64.5% | 62.8% |
| 70%–100% | 134 | 74.6% | 76.4% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
