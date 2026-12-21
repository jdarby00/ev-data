# Test bench report

109770 graded prop sides (both sides of every prop): 73858 NBA, 35912 NFL; 2026-09-13 to 2026-12-20. Built by dk-odds backtest/bench.py.

Residual = how often the side won minus the fair chance the books gave it. The range is a game-clustered 90% range. An idea counts only when the range excludes zero AND each half of the dates (earlier, later) shows at least 1 point in the same direction.

## Ideas under test

| Idea | Verdict | Won | Fair | Residual (90% range) | Halves | ROI at price | Sides | Games |
|---|---|---|---|---|---|---|---|---|
| NBA PRA unders (R15) | no edge | 51.5% | 50.3% | +1.2% (-0.1% to +2.6%) | +2.1% / +0.4% | -3.0% (n=4521) | 4848 | 330 |
| NBA combo unders PR/RA/PRA | no edge | 51.3% | 50.2% | +1.0% (-0.1% to +2.1%) | +1.5% / +0.6% | -3.3% (n=12819) | 13809 | 330 |
| NBA assists unders | no edge | 50.6% | 50.6% | -0.0% (-1.4% to +1.3%) | +1.0% / -0.9% | -6.6% (n=3377) | 3700 | 330 |
| NBA all unders | no edge | 51.3% | 50.6% | +0.7% (-0.1% to +1.5%) | +1.1% / +0.4% | -4.0% (n=34143) | 36929 | 330 |
| NFL rushing unders (yds, rush+rec, att) | no edge | 51.0% | 50.2% | +0.8% (-1.7% to +3.3%) | +3.0% / -1.6% | -5.3% (n=1101) | 5529 | 185 |
| NFL receiving-yards overs | edge (both halves agree) | 52.6% | 50.0% | +2.6% (+0.6% to +4.6%) | +1.1% / +4.2% | +2.1% (n=1161) | 5584 | 185 |
| Favourites 65%+ (both leagues) | no edge | 68.5% | 68.1% | +0.3% (-2.7% to +3.5%) | -1.1% / +2.0% | -5.3% (n=208) | 606 | 285 |

## Calibration: do the books' chances come true?

| Fair chance | Sides | Won | Fair |
|---|---|---|---|
| 0%–30% | 103 | 26.2% | 23.8% |
| 30%–40% | 2740 | 35.4% | 37.2% |
| 40%–45% | 7239 | 40.9% | 42.9% |
| 45%–50% | 39020 | 47.9% | 48.4% |
| 50%–55% | 50568 | 51.6% | 51.2% |
| 55%–60% | 7250 | 59.0% | 57.1% |
| 60%–70% | 2747 | 64.5% | 62.8% |
| 70%–100% | 103 | 73.8% | 76.2% |

## R15 forward test (paper, ev-data ledger)

| Contestant | Rows | Nights | Graded | Won | Fair | ROI |
|---|---|---|---|---|---|---|
| r15_ast_under | 1961 | 31 | 1911 | 49.6% | 50.3% | -7.2% |
| r15_combo_under | 4258 | 31 | 4157 | 50.9% | 50.1% | -3.9% |
| r15_pra_under | 2064 | 31 | 2015 | 51.0% | 50.2% | -4.0% |

Pass mark (pre-registered): 15+ nights and 500+ r15_pra_under rows, ROI > 0, day-resampled 5% bound above -2%.
