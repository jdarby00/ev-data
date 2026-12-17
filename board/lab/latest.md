# Research lab report

Built 2026-12-17T19:36:55Z UTC from 21977 logged code candidates (20280 settled, 6864 with a close, 342 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 16948, ROI -5.1%; CLV n 3441 over 310 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 587, ROI -6.4%; CLV n 956 over 279 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2745, ROI +1.3%; CLV n 2467 over 246 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 20280, ROI -4.3%; CLV n 6385 over 249 games, -5.3%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 447 over 71 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 7128, ROI -5.0%; CLV n 2921 over 310 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 226, ROI +7.8%; CLV n 206 over 135 games, -2.0%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 9820, ROI -5.2%; CLV n 527 over 204 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 208, ROI -8.8%; CLV n 254 over 177 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2316, ROI -2.9%; CLV n 1146 over 242 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3121, ROI -6.4%; CLV n 2071 over 248 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3707, ROI -3.3%; CLV n 787 over 222 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3133, ROI -3.5%; CLV n 1178 over 241 games, -5.0%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 334, ROI +8.3%; CLV n 315 over 152 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI +6.7%; CLV n 88 over 58 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2438, ROI -3.6%; CLV n 452 over 187 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1442, ROI -6.9%; CLV n 102 over 72 games, -9.0%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1555, ROI -5.5%; CLV n 15 over 14 games, -19.0%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1935, ROI -6.3%; CLV n 33 over 25 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 117, ROI -13.0%; CLV n 141 over 100 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3951, ROI +1.8%; CLV n 3634 over 281 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 16121, ROI -5.8%; CLV n 2626 over 272 games, -7.7%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -3.4%; CLV n 114 over 79 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 17932, ROI -4.4%; CLV n 4282 over 286 games, -6.3%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2348, ROI -3.8%; CLV n 2582 over 309 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 12597, ROI -5.3%; CLV n 1356 over 300 games, -9.3%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1772, ROI +0.4%; CLV n 1540 over 243 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1466, ROI -2.1%; CLV n 1791 over 319 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4445, ROI -4.0%; CLV n 2177 over 253 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 10323, ROI -5.1%; CLV n 3312 over 292 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2021, ROI +1.1%; CLV n 1783 over 251 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 89, ROI -5.6%; CLV n 122 over 96 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 183 over 66 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 119 over 58 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6575, ROI -5.1%; CLV n 131 over 95 games, -7.4%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 16939, ROI -5.2%; CLV n 3430 over 309 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 522, ROI -7.0%; CLV n 620 over 252 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2751, ROI +1.4%; CLV n 2475 over 247 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 339 over 120 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2196, ROI -5.7%; CLV n 1094 over 196 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 12333, ROI -4.1%; CLV n 3377 over 286 games, -5.2%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5751, ROI -4.3%; CLV n 2393 over 311 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 6476, ROI -6.9%; CLV n 2632 over 339 games, -3.5%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 13804, ROI -3.1%; CLV n 4232 over 249 games, -5.1%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 19012, ROI -5.0%; CLV n 5723 over 342 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1268, ROI +6.0%; CLV n 1141 over 140 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 587, ROI -6.4%; CLV n 558 over 202 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2745, ROI +1.3%; CLV n 2467 over 246 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16948, ROI -5.1%; CLV n 3360 over 249 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 385 over 71 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 117, ROI -13.0%; CLV n 141 over 100 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 283, ROI -5.1%; CLV n 286 over 160 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 304, ROI -7.7%; CLV n 319 over 163 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2185, ROI +3.4%; CLV n 1945 over 234 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 560, ROI -7.2%; CLV n 522 over 175 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1483, ROI +0.7%; CLV n 1403 over 262 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -3.4%; CLV n 112 over 77 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 15257, ROI -5.7%; CLV n 1785 over 249 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2316, ROI -2.9%; CLV n 1146 over 242 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3121, ROI -6.4%; CLV n 2071 over 248 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3707, ROI -3.3%; CLV n 787 over 222 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3133, ROI -3.5%; CLV n 1178 over 241 games, -5.0%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 334, ROI +8.3%; CLV n 315 over 152 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 208, ROI -8.8%; CLV n 198 over 128 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI +6.7%; CLV n 88 over 58 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2438, ROI -3.6%; CLV n 452 over 187 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1442, ROI -6.9%; CLV n 102 over 72 games, -9.0%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1555, ROI -5.5%; CLV n 15 over 14 games, -19.0%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1935, ROI -6.3%; CLV n 33 over 25 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 21977 | 20280 (261) | 65% | 64% | -4.3% (-5.4% to -3.2%) | 6864 (342) | -4.5% (-4.8% to -4.3%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 21365 | 20280 (261) | 65% | 64% | -4.3% (-5.4% to -3.2%) | 6385 (249) | -5.3% (-5.5% to -5.1%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 20651 | 19012 (260) | 65% | 65% | -5.0% (-6.2% to -3.8%) | 5723 (342) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 18971 | 17932 (261) | 66% | 66% | -4.4% (-5.7% to -3.2%) | 4282 (286) | -6.3% (-6.6% to -6.0%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 18012 | 16948 (261) | 68% | 67% | -5.1% (-6.5% to -3.8%) | 3441 (310) | -8.8% (-9.1% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 17915 | 16948 (261) | 68% | 67% | -5.1% (-6.5% to -3.8%) | 3360 (249) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 18002 | 16939 (261) | 68% | 67% | -5.2% (-6.5% to -3.9%) | 3430 (309) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 17048 | 16121 (260) | 66% | 67% | -5.8% (-7.3% to -4.3%) | 2626 (272) | -7.7% (-8.1% to -7.4%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 16132 | 15257 (254) | 68% | 68% | -5.7% (-7.2% to -4.2%) | 1785 (249) | -11.3% (-11.7% to -11.0%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 14440 | 13804 (261) | 65% | 64% | -3.1% (-4.5% to -1.8%) | 4232 (249) | -5.1% (-5.4% to -4.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 13436 | 12597 (257) | 69% | 69% | -5.3% (-6.8% to -4.0%) | 1356 (300) | -9.3% (-9.7% to -9.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 13568 | 12333 (232) | 66% | 66% | -4.1% (-5.5% to -2.8%) | 3377 (286) | -5.2% (-5.6% to -4.8%) | -0.3% (-0.6% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 10969 | 10323 (261) | 64% | 64% | -5.1% (-6.6% to -3.6%) | 3312 (292) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 10380 | 9820 (248) | 71% | 71% | -5.2% (-6.7% to -3.8%) | 527 (204) | -9.4% (-10.0% to -8.8%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 7639 | 7128 (261) | 63% | 62% | -5.0% (-6.9% to -3.4%) | 2921 (310) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6990 | 6575 (234) | 73% | 73% | -5.1% (-6.6% to -3.7%) | 131 (95) | -7.4% (-8.9% to -6.1%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7537 | 6476 (257) | 63% | 65% | -6.9% (-9.0% to -4.8%) | 2632 (339) | -3.5% (-4.0% to -3.0%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 6135 | 5751 (258) | 63% | 63% | -4.3% (-6.2% to -2.5%) | 2393 (311) | -4.0% (-4.4% to -3.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4677 | 4445 (261) | 62% | 61% | -4.0% (-5.9% to -2.0%) | 2177 (253) | -8.2% (-8.5% to -8.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4186 | 3951 (260) | 57% | 55% | +1.8% (-1.1% to +4.8%) | 3634 (281) | -3.4% (-3.6% to -3.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3881 | 3707 (260) | 65% | 64% | -3.3% (-5.3% to -1.5%) | 787 (222) | -3.6% (-4.0% to -3.3%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3881 | 3707 (260) | 65% | 64% | -3.3% (-5.3% to -1.5%) | 787 (222) | -3.6% (-4.0% to -3.3%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3275 | 3133 (258) | 63% | 62% | -3.5% (-5.9% to -1.2%) | 1178 (241) | -5.0% (-5.4% to -4.6%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3275 | 3133 (258) | 63% | 62% | -3.5% (-5.9% to -1.2%) | 1178 (241) | -5.0% (-5.4% to -4.6%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3287 | 3121 (261) | 61% | 62% | -6.4% (-8.4% to -4.2%) | 2071 (248) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3287 | 3121 (261) | 61% | 62% | -6.4% (-8.4% to -4.2%) | 2071 (248) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3721 | 3106 (258) | 48% | 49% | -0.7% (-4.3% to +2.7%) | 3210 (321) | -0.1% (-0.4% to +0.1%) | +0.2% (-0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 2846 | 2751 (258) | 51% | 50% | +1.4% (-2.8% to +5.5%) | 2475 (247) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2839 | 2745 (258) | 50% | 50% | +1.3% (-2.9% to +5.2%) | 2467 (246) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2839 | 2745 (258) | 50% | 50% | +1.3% (-2.9% to +5.2%) | 2467 (246) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2570 | 2438 (255) | 65% | 65% | -3.6% (-5.7% to -1.3%) | 452 (187) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2570 | 2438 (255) | 65% | 65% | -3.6% (-5.7% to -1.3%) | 452 (187) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3006 | 2348 (246) | 52% | 54% | -3.8% (-7.3% to -0.3%) | 2582 (309) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2455 | 2316 (260) | 62% | 61% | -2.9% (-5.5% to -0.1%) | 1146 (242) | -5.2% (-5.5% to -4.8%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2455 | 2316 (260) | 62% | 61% | -2.9% (-5.5% to -0.1%) | 1146 (242) | -5.2% (-5.5% to -4.8%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2196 (194) | 60% | 61% | -5.7% (-8.8% to -2.6%) | 1094 (196) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2260 | 2185 (246) | 52% | 51% | +3.4% (-1.0% to +8.0%) | 1945 (234) | -1.9% (-2.1% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2106 | 2021 (249) | 53% | 53% | +1.1% (-3.4% to +5.6%) | 1783 (251) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2042 | 1935 (233) | 68% | 68% | -6.3% (-8.7% to -3.7%) | 33 (25) | -20.9% (-22.4% to -19.3%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2042 | 1935 (233) | 68% | 68% | -6.3% (-8.7% to -3.7%) | 33 (25) | -20.9% (-22.4% to -19.3%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1841 | 1772 (249) | 52% | 53% | +0.4% (-4.2% to +5.3%) | 1540 (243) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1652 | 1555 (234) | 69% | 68% | -5.5% (-8.1% to -2.8%) | 15 (14) | -19.0% (-22.0% to -15.3%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1652 | 1555 (234) | 69% | 68% | -5.5% (-8.1% to -2.8%) | 15 (14) | -19.0% (-22.0% to -15.3%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1601 | 1483 (258) | 66% | 62% | +0.7% (-3.0% to +4.3%) | 1403 (262) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2023 | 1466 (255) | 44% | 46% | -2.1% (-7.2% to +2.7%) | 1791 (319) | +1.7% (+1.3% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = ra | 1530 | 1442 (241) | 67% | 68% | -6.9% (-10.1% to -3.5%) | 102 (72) | -9.0% (-11.2% to -7.0%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1530 | 1442 (241) | 67% | 68% | -6.9% (-10.1% to -3.5%) | 102 (72) | -9.0% (-11.2% to -7.0%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1326 | 1268 (151) | 57% | 53% | +6.0% (+1.6% to +10.6%) | 1141 (140) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1307 | 1222 (251) | 45% | 46% | -1.7% (-6.9% to +3.4%) | 1207 (261) | +0.1% (-0.2% to +0.3%) | +0.6% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1126 | 587 (211) | 43% | 48% | -6.4% (-14.0% to +1.2%) | 956 (279) | +3.9% (+3.2% to +4.7%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 611 | 587 (211) | 43% | 48% | -6.4% (-14.0% to +1.2%) | 558 (202) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 579 | 560 (185) | 45% | 49% | -7.2% (-16.2% to +1.3%) | 522 (175) | -1.3% (-1.7% to -0.9%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 698 | 522 (204) | 43% | 48% | -7.0% (-14.4% to +1.0%) | 620 (252) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 354 | 334 (160) | 72% | 63% | +8.3% (+1.3% to +15.3%) | 315 (152) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 354 | 334 (160) | 72% | 63% | +8.3% (+1.3% to +15.3%) | 315 (152) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 337 | 304 (153) | 41% | 46% | -7.7% (-18.9% to +4.3%) | 319 (163) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.7% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 325 | 283 (146) | 46% | 50% | -5.1% (-15.9% to +6.6%) | 286 (160) | +1.7% (+0.5% to +3.3%) | -2.2% (-4.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 237 | 226 (141) | 61% | 57% | +7.8% (-2.7% to +17.3%) | 206 (135) | -2.0% (-2.6% to -1.4%) | -0.8% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 216 | 208 (134) | 63% | 68% | -8.8% (-19.2% to +1.4%) | 198 (128) | -3.9% (-4.5% to -3.3%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 280 | 208 (134) | 63% | 68% | -8.8% (-19.2% to +1.4%) | 254 (177) | -3.7% (-4.2% to -3.2%) | -0.2% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 153 | 117 (77) | 61% | 68% | -13.0% (-26.8% to +0.4%) | 141 (100) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 153 | 117 (77) | 61% | 68% | -13.0% (-26.8% to +0.4%) | 141 (100) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 126 | 91 (57) | 67% | 68% | -3.4% (-19.9% to +12.2%) | 112 (77) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 128 | 91 (57) | 67% | 68% | -3.4% (-19.9% to +12.2%) | 114 (79) | -3.5% (-4.2% to -2.8%) | -0.1% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 103 | 91 (61) | 70% | 62% | +6.7% (-7.5% to +20.1%) | 88 (58) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 103 | 91 (61) | 70% | 62% | +6.7% (-7.5% to +20.1%) | 88 (58) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 140 | 89 (71) | 35% | 38% | -5.6% (-29.2% to +18.8%) | 122 (96) | +4.2% (+3.4% to +5.2%) | +0.9% (+0.0% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 431 | 68 (45) | 44% | 48% | -0.4% (-25.3% to +24.7%) | 339 (120) | +7.9% (+6.4% to +9.7%) | -2.6% (-5.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 255 | 0 (0) | – | – | – (–) | 183 (66) | +8.0% (+6.5% to +9.7%) | -0.9% (-2.3% to +0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 148 | 0 (0) | – | – | – (–) | 119 (58) | +6.3% (+5.3% to +7.4%) | -1.4% (-2.1% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 77 | 0 (0) | – | – | – (–) | 62 (42) | -5.4% (-6.0% to -4.8%) | -0.6% (-1.1% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 502 | 0 (0) | – | – | – (–) | 385 (71) | +6.8% (+5.9% to +7.8%) | -1.2% (-2.0% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 579 | 0 (0) | – | – | – (–) | 447 (71) | +5.1% (+4.3% to +6.0%) | -1.1% (-1.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| sport = nfl, stat/market = moneyline | 44 | 0 (0) | – | – | – (–) | 37 (30) | -3.5% (-4.1% to -2.9%) | -0.4% (-0.8% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| sport = nfl, stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 33 | 0 (0) | – | – | – (–) | 32 (22) | +8.8% (-2.2% to +23.1%) | -10.1% (-26.3% to +3.0%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
