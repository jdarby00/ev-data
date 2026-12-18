# Research lab report

Built 2026-12-18T11:12:06Z UTC from 22050 logged code candidates (20521 settled, 6864 with a close, 342 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 17165, ROI -5.2%; CLV n 3441 over 310 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 593, ROI -6.6%; CLV n 956 over 279 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2763, ROI +1.4%; CLV n 2467 over 246 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 20521, ROI -4.3%; CLV n 6385 over 249 games, -5.3%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 447 over 71 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 7233, ROI -5.0%; CLV n 2921 over 310 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 228, ROI +6.8%; CLV n 206 over 135 games, -2.0%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 9932, ROI -5.3%; CLV n 527 over 204 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 211, ROI -9.5%; CLV n 254 over 177 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2338, ROI -2.6%; CLV n 1146 over 242 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3162, ROI -6.3%; CLV n 2071 over 248 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3749, ROI -3.3%; CLV n 787 over 222 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3172, ROI -3.6%; CLV n 1178 over 241 games, -5.0%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 338, ROI +7.5%; CLV n 315 over 152 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 92, ROI +7.1%; CLV n 88 over 58 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2460, ROI -3.6%; CLV n 452 over 187 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1463, ROI -6.8%; CLV n 102 over 72 games, -9.0%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1577, ROI -5.5%; CLV n 15 over 14 games, -19.0%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1959, ROI -6.2%; CLV n 33 over 25 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 120, ROI -14.1%; CLV n 141 over 100 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3992, ROI +1.9%; CLV n 3634 over 281 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 16318, ROI -5.8%; CLV n 2626 over 272 games, -7.7%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -3.4%; CLV n 114 over 79 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 18153, ROI -4.4%; CLV n 4282 over 286 games, -6.3%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2368, ROI -3.6%; CLV n 2582 over 309 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 12751, ROI -5.3%; CLV n 1356 over 300 games, -9.3%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1780, ROI +0.5%; CLV n 1540 over 243 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1481, ROI -1.9%; CLV n 1791 over 319 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4509, ROI -4.2%; CLV n 2177 over 253 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 10458, ROI -5.1%; CLV n 3312 over 292 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2033, ROI +1.1%; CLV n 1783 over 251 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 91, ROI -7.7%; CLV n 122 over 96 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 183 over 66 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 119 over 58 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6657, ROI -5.2%; CLV n 131 over 95 games, -7.4%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 17156, ROI -5.2%; CLV n 3430 over 309 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 528, ROI -7.2%; CLV n 620 over 252 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2769, ROI +1.6%; CLV n 2475 over 247 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 339 over 120 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2196, ROI -5.7%; CLV n 1094 over 196 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 12504, ROI -4.1%; CLV n 3377 over 286 games, -5.2%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5821, ROI -4.3%; CLV n 2393 over 311 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 6556, ROI -7.0%; CLV n 2632 over 339 games, -3.5%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 13965, ROI -3.1%; CLV n 4232 over 249 games, -5.1%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 19230, ROI -5.0%; CLV n 5723 over 342 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1291, ROI +5.7%; CLV n 1141 over 140 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 593, ROI -6.6%; CLV n 558 over 202 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2763, ROI +1.4%; CLV n 2467 over 246 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 17165, ROI -5.2%; CLV n 3360 over 249 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 385 over 71 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 120, ROI -14.1%; CLV n 141 over 100 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 286, ROI -4.6%; CLV n 286 over 160 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 307, ROI -8.6%; CLV n 319 over 163 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2199, ROI +3.5%; CLV n 1945 over 234 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 564, ROI -6.8%; CLV n 522 over 175 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1507, ROI +0.7%; CLV n 1403 over 262 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -3.4%; CLV n 112 over 77 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 15447, ROI -5.7%; CLV n 1785 over 249 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2338, ROI -2.6%; CLV n 1146 over 242 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3162, ROI -6.3%; CLV n 2071 over 248 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3749, ROI -3.3%; CLV n 787 over 222 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3172, ROI -3.6%; CLV n 1178 over 241 games, -5.0%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 338, ROI +7.5%; CLV n 315 over 152 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 211, ROI -9.5%; CLV n 198 over 128 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 92, ROI +7.1%; CLV n 88 over 58 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2460, ROI -3.6%; CLV n 452 over 187 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1463, ROI -6.8%; CLV n 102 over 72 games, -9.0%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1577, ROI -5.5%; CLV n 15 over 14 games, -19.0%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1959, ROI -6.2%; CLV n 33 over 25 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 22050 | 20521 (264) | 65% | 64% | -4.3% (-5.4% to -3.2%) | 6864 (342) | -4.5% (-4.8% to -4.3%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 21435 | 20521 (264) | 65% | 64% | -4.3% (-5.4% to -3.2%) | 6385 (249) | -5.3% (-5.5% to -5.1%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 20701 | 19230 (263) | 65% | 65% | -5.0% (-6.2% to -3.8%) | 5723 (342) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 19029 | 18153 (264) | 66% | 66% | -4.4% (-5.7% to -3.2%) | 4282 (286) | -6.3% (-6.6% to -6.0%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 18070 | 17165 (264) | 68% | 67% | -5.2% (-6.4% to -3.9%) | 3441 (310) | -8.8% (-9.1% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 17973 | 17165 (264) | 68% | 67% | -5.2% (-6.4% to -3.9%) | 3360 (249) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 18060 | 17156 (264) | 68% | 67% | -5.2% (-6.4% to -3.9%) | 3430 (309) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 17102 | 16318 (263) | 66% | 67% | -5.8% (-7.3% to -4.3%) | 2626 (272) | -7.7% (-8.1% to -7.4%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 16179 | 15447 (257) | 68% | 68% | -5.7% (-7.1% to -4.2%) | 1785 (249) | -11.3% (-11.7% to -11.0%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 14474 | 13965 (264) | 65% | 64% | -3.1% (-4.4% to -1.8%) | 4232 (249) | -5.1% (-5.4% to -4.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 13471 | 12751 (260) | 69% | 69% | -5.3% (-6.8% to -4.0%) | 1356 (300) | -9.3% (-9.7% to -9.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 13568 | 12504 (235) | 66% | 66% | -4.1% (-5.4% to -2.8%) | 3377 (286) | -5.2% (-5.6% to -4.8%) | -0.3% (-0.6% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 11009 | 10458 (264) | 64% | 64% | -5.1% (-6.6% to -3.6%) | 3312 (292) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 10407 | 9932 (251) | 71% | 71% | -5.3% (-6.7% to -3.9%) | 527 (204) | -9.4% (-10.0% to -8.8%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 7670 | 7233 (264) | 63% | 62% | -5.0% (-6.8% to -3.4%) | 2921 (310) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 7008 | 6657 (237) | 73% | 73% | -5.2% (-6.7% to -3.8%) | 131 (95) | -7.4% (-8.9% to -6.1%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7576 | 6556 (260) | 63% | 65% | -7.0% (-9.0% to -4.9%) | 2632 (339) | -3.5% (-4.0% to -3.0%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 6208 | 5821 (261) | 63% | 63% | -4.3% (-6.2% to -2.6%) | 2393 (311) | -4.0% (-4.4% to -3.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4701 | 4509 (264) | 62% | 61% | -4.2% (-6.0% to -2.1%) | 2177 (253) | -8.2% (-8.5% to -8.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4201 | 3992 (263) | 57% | 55% | +1.9% (-1.0% to +4.8%) | 3634 (281) | -3.4% (-3.6% to -3.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3894 | 3749 (263) | 65% | 64% | -3.3% (-5.3% to -1.5%) | 787 (222) | -3.6% (-4.0% to -3.3%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3894 | 3749 (263) | 65% | 64% | -3.3% (-5.3% to -1.5%) | 787 (222) | -3.6% (-4.0% to -3.3%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3287 | 3172 (261) | 62% | 62% | -3.6% (-5.9% to -1.3%) | 1178 (241) | -5.0% (-5.4% to -4.6%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3287 | 3172 (261) | 62% | 62% | -3.6% (-5.9% to -1.3%) | 1178 (241) | -5.0% (-5.4% to -4.6%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3300 | 3162 (264) | 61% | 62% | -6.3% (-8.4% to -4.2%) | 2071 (248) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3300 | 3162 (264) | 61% | 62% | -6.3% (-8.4% to -4.2%) | 2071 (248) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3734 | 3128 (261) | 48% | 49% | -0.5% (-4.1% to +2.9%) | 3210 (321) | -0.1% (-0.4% to +0.1%) | +0.2% (-0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 2854 | 2769 (261) | 51% | 50% | +1.6% (-2.6% to +5.6%) | 2475 (247) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2847 | 2763 (261) | 51% | 50% | +1.4% (-2.7% to +5.5%) | 2467 (246) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2847 | 2763 (261) | 51% | 50% | +1.4% (-2.7% to +5.5%) | 2467 (246) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2575 | 2460 (258) | 65% | 65% | -3.6% (-5.9% to -1.5%) | 452 (187) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2575 | 2460 (258) | 65% | 65% | -3.6% (-5.9% to -1.5%) | 452 (187) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3021 | 2368 (249) | 53% | 54% | -3.6% (-7.1% to -0.1%) | 2582 (309) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2460 | 2338 (263) | 62% | 61% | -2.6% (-5.4% to +0.1%) | 1146 (242) | -5.2% (-5.5% to -4.8%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2460 | 2338 (263) | 62% | 61% | -2.6% (-5.4% to +0.1%) | 1146 (242) | -5.2% (-5.5% to -4.8%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2264 | 2199 (249) | 52% | 51% | +3.5% (-0.9% to +8.0%) | 1945 (234) | -1.9% (-2.1% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2196 (194) | 60% | 61% | -5.7% (-8.8% to -2.6%) | 1094 (196) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2113 | 2033 (252) | 53% | 53% | +1.1% (-3.4% to +5.6%) | 1783 (251) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2049 | 1959 (236) | 68% | 68% | -6.2% (-8.6% to -3.6%) | 33 (25) | -20.9% (-22.4% to -19.3%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2049 | 1959 (236) | 68% | 68% | -6.2% (-8.6% to -3.6%) | 33 (25) | -20.9% (-22.4% to -19.3%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1844 | 1780 (252) | 52% | 53% | +0.5% (-4.2% to +5.2%) | 1540 (243) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1656 | 1577 (237) | 69% | 68% | -5.5% (-8.1% to -2.8%) | 15 (14) | -19.0% (-22.0% to -15.3%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1656 | 1577 (237) | 69% | 68% | -5.5% (-8.1% to -2.8%) | 15 (14) | -19.0% (-22.0% to -15.3%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1611 | 1507 (261) | 66% | 62% | +0.7% (-2.9% to +4.1%) | 1403 (262) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2034 | 1481 (258) | 44% | 46% | -1.9% (-6.7% to +3.1%) | 1791 (319) | +1.7% (+1.3% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = ra | 1535 | 1463 (244) | 67% | 68% | -6.8% (-10.2% to -3.6%) | 102 (72) | -9.0% (-11.2% to -7.0%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1535 | 1463 (244) | 67% | 68% | -6.8% (-10.2% to -3.6%) | 102 (72) | -9.0% (-11.2% to -7.0%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1349 | 1291 (154) | 57% | 53% | +5.7% (+1.2% to +10.2%) | 1141 (140) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1311 | 1232 (253) | 45% | 46% | -1.2% (-6.4% to +3.8%) | 1207 (261) | +0.1% (-0.2% to +0.3%) | +0.6% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1133 | 593 (214) | 43% | 48% | -6.6% (-14.1% to +1.0%) | 956 (279) | +3.9% (+3.2% to +4.7%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 615 | 593 (214) | 43% | 48% | -6.6% (-14.1% to +1.0%) | 558 (202) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 583 | 564 (186) | 45% | 49% | -6.8% (-15.7% to +1.6%) | 522 (175) | -1.3% (-1.7% to -0.9%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 703 | 528 (207) | 43% | 48% | -7.2% (-14.9% to +0.6%) | 620 (252) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 358 | 338 (162) | 71% | 63% | +7.5% (+0.4% to +14.2%) | 315 (152) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 358 | 338 (162) | 71% | 63% | +7.5% (+0.4% to +14.2%) | 315 (152) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 340 | 307 (155) | 40% | 46% | -8.6% (-19.6% to +3.7%) | 319 (163) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.7% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 326 | 286 (147) | 46% | 50% | -4.6% (-15.5% to +6.6%) | 286 (160) | +1.7% (+0.5% to +3.3%) | -2.2% (-4.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 239 | 228 (142) | 60% | 57% | +6.8% (-3.4% to +16.2%) | 206 (135) | -2.0% (-2.6% to -1.4%) | -0.8% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 217 | 211 (136) | 63% | 68% | -9.5% (-19.9% to +0.9%) | 198 (128) | -3.9% (-4.5% to -3.3%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 281 | 211 (136) | 63% | 68% | -9.5% (-19.9% to +0.9%) | 254 (177) | -3.7% (-4.2% to -3.2%) | -0.2% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 154 | 120 (79) | 60% | 68% | -14.1% (-28.3% to -0.4%) | 141 (100) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 154 | 120 (79) | 60% | 68% | -14.1% (-28.3% to -0.4%) | 141 (100) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 104 | 92 (62) | 71% | 62% | +7.1% (-7.0% to +20.1%) | 88 (58) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 104 | 92 (62) | 71% | 62% | +7.1% (-7.0% to +20.1%) | 88 (58) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 141 | 91 (73) | 34% | 38% | -7.7% (-31.0% to +16.4%) | 122 (96) | +4.2% (+3.4% to +5.2%) | +0.9% (+0.0% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = away | 126 | 91 (57) | 67% | 68% | -3.4% (-19.9% to +12.2%) | 112 (77) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 128 | 91 (57) | 67% | 68% | -3.4% (-19.9% to +12.2%) | 114 (79) | -3.5% (-4.2% to -2.8%) | -0.1% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 6%+ | 433 | 68 (45) | 44% | 48% | -0.4% (-25.3% to +24.7%) | 339 (120) | +7.9% (+6.4% to +9.7%) | -2.6% (-5.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 256 | 0 (0) | – | – | – (–) | 183 (66) | +8.0% (+6.5% to +9.7%) | -0.9% (-2.3% to +0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 150 | 0 (0) | – | – | – (–) | 119 (58) | +6.3% (+5.3% to +7.4%) | -1.4% (-2.1% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 77 | 0 (0) | – | – | – (–) | 62 (42) | -5.4% (-6.0% to -4.8%) | -0.6% (-1.1% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 465 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 505 | 0 (0) | – | – | – (–) | 385 (71) | +6.8% (+5.9% to +7.8%) | -1.2% (-2.0% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 465 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 582 | 0 (0) | – | – | – (–) | 447 (71) | +5.1% (+4.3% to +6.0%) | -1.1% (-1.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 465 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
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
| stat/market = anytime_td | 465 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
