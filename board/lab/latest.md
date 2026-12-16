# Research lab report

Built 2026-12-16T11:11:58Z UTC from 21131 logged code candidates (19644 settled, 6647 with a close, 329 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 16359, ROI -5.0%; CLV n 3276 over 297 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 584, ROI -6.7%; CLV n 952 over 275 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2701, ROI +1.0%; CLV n 2419 over 234 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 19644, ROI -4.2%; CLV n 6168 over 236 games, -5.2%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 447 over 71 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6871, ROI -5.0%; CLV n 2778 over 297 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 223, ROI +6.8%; CLV n 203 over 132 games, -2.0%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 9488, ROI -5.0%; CLV n 505 over 193 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 201, ROI -8.6%; CLV n 246 over 171 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2254, ROI -2.9%; CLV n 1115 over 231 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3023, ROI -6.9%; CLV n 1987 over 235 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3598, ROI -3.3%; CLV n 771 over 215 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3028, ROI -3.0%; CLV n 1137 over 229 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 320, ROI +8.4%; CLV n 296 over 144 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 87, ROI +8.1%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2373, ROI -3.4%; CLV n 446 over 182 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1390, ROI -6.2%; CLV n 98 over 69 games, -8.6%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1507, ROI -5.7%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1863, ROI -6.0%; CLV n 32 over 24 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 113, ROI -11.3%; CLV n 137 over 97 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3881, ROI +1.6%; CLV n 3548 over 268 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 15562, ROI -5.6%; CLV n 2503 over 259 games, -7.6%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 88, ROI -5.1%; CLV n 110 over 76 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 17342, ROI -4.2%; CLV n 4116 over 273 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2302, ROI -4.3%; CLV n 2531 over 297 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 12148, ROI -5.2%; CLV n 1289 over 287 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1748, ROI -0.1%; CLV n 1514 over 233 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1444, ROI -2.1%; CLV n 1766 over 309 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4304, ROI -4.0%; CLV n 2078 over 240 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 9964, ROI -5.1%; CLV n 3148 over 279 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1993, ROI +0.7%; CLV n 1753 over 241 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 84, ROI -12.9%; CLV n 117 over 93 games, +4.4%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 183 over 66 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 119 over 58 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6345, ROI -4.9%; CLV n 130 over 94 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 16350, ROI -5.1%; CLV n 3265 over 296 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 519, ROI -7.3%; CLV n 616 over 248 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2707, ROI +1.2%; CLV n 2427 over 235 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 339 over 120 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2196, ROI -5.7%; CLV n 1094 over 196 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 11869, ROI -3.9%; CLV n 3218 over 273 games, -5.0%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5579, ROI -4.4%; CLV n 2335 over 299 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 6305, ROI -6.8%; CLV n 2546 over 326 games, -3.4%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 13339, ROI -3.0%; CLV n 4101 over 236 games, -5.1%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 18398, ROI -4.9%; CLV n 5530 over 329 games, -4.8%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1246, ROI +5.5%; CLV n 1117 over 133 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 584, ROI -6.7%; CLV n 554 over 198 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2701, ROI +1.0%; CLV n 2419 over 234 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16359, ROI -5.0%; CLV n 3195 over 236 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 385 over 71 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 113, ROI -11.3%; CLV n 137 over 97 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 282, ROI -5.4%; CLV n 284 over 158 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 302, ROI -8.0%; CLV n 317 over 161 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2164, ROI +3.2%; CLV n 1918 over 227 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 537, ROI -7.6%; CLV n 501 over 166 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1435, ROI +0.7%; CLV n 1346 over 249 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 88, ROI -5.1%; CLV n 108 over 74 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 14723, ROI -5.5%; CLV n 1685 over 236 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2254, ROI -2.9%; CLV n 1115 over 231 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3023, ROI -6.9%; CLV n 1987 over 235 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3598, ROI -3.3%; CLV n 771 over 215 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3028, ROI -3.0%; CLV n 1137 over 229 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 320, ROI +8.4%; CLV n 296 over 144 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 201, ROI -8.6%; CLV n 190 over 122 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 87, ROI +8.1%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2373, ROI -3.4%; CLV n 446 over 182 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1390, ROI -6.2%; CLV n 98 over 69 games, -8.6%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1507, ROI -5.7%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1863, ROI -6.0%; CLV n 32 over 24 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 21131 | 19644 (250) | 65% | 64% | -4.2% (-5.4% to -3.0%) | 6647 (329) | -4.4% (-4.7% to -4.2%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 20519 | 19644 (250) | 65% | 64% | -4.2% (-5.4% to -3.0%) | 6168 (236) | -5.2% (-5.3% to -5.0%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 19828 | 18398 (249) | 65% | 65% | -4.9% (-6.1% to -3.7%) | 5530 (329) | -4.8% (-5.1% to -4.5%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 18180 | 17342 (250) | 66% | 66% | -4.2% (-5.5% to -3.0%) | 4116 (273) | -6.2% (-6.4% to -5.9%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 17227 | 16359 (250) | 68% | 67% | -5.0% (-6.3% to -3.7%) | 3276 (297) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 17130 | 16359 (250) | 68% | 67% | -5.0% (-6.3% to -3.7%) | 3195 (236) | -8.9% (-9.1% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 17217 | 16350 (250) | 68% | 67% | -5.1% (-6.4% to -3.8%) | 3265 (296) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 16310 | 15562 (249) | 67% | 67% | -5.6% (-7.2% to -4.2%) | 2503 (259) | -7.6% (-8.0% to -7.2%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 15419 | 14723 (243) | 68% | 68% | -5.5% (-7.0% to -4.1%) | 1685 (236) | -11.3% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 13841 | 13339 (250) | 65% | 64% | -3.0% (-4.4% to -1.7%) | 4101 (236) | -5.1% (-5.3% to -4.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 12839 | 12148 (246) | 70% | 69% | -5.2% (-6.6% to -3.8%) | 1289 (287) | -9.2% (-9.6% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 12901 | 11869 (221) | 66% | 65% | -3.9% (-5.2% to -2.6%) | 3218 (273) | -5.0% (-5.4% to -4.7%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 10495 | 9964 (250) | 64% | 64% | -5.1% (-6.6% to -3.6%) | 3148 (279) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 9940 | 9488 (237) | 71% | 71% | -5.0% (-6.4% to -3.6%) | 505 (193) | -9.2% (-9.8% to -8.7%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 7294 | 6871 (250) | 63% | 62% | -5.0% (-6.8% to -3.3%) | 2778 (297) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6679 | 6345 (223) | 73% | 73% | -4.9% (-6.3% to -3.4%) | 130 (94) | -7.3% (-8.7% to -6.0%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7290 | 6305 (246) | 64% | 65% | -6.8% (-8.8% to -4.7%) | 2546 (326) | -3.4% (-3.8% to -2.9%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5956 | 5579 (247) | 63% | 63% | -4.4% (-6.3% to -2.6%) | 2335 (299) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4488 | 4304 (250) | 62% | 61% | -4.0% (-5.9% to -2.1%) | 2078 (240) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4087 | 3881 (249) | 57% | 55% | +1.6% (-1.4% to +4.7%) | 3548 (268) | -3.4% (-3.6% to -3.1%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3737 | 3598 (249) | 65% | 64% | -3.3% (-5.3% to -1.4%) | 771 (215) | -3.6% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3737 | 3598 (249) | 65% | 64% | -3.3% (-5.3% to -1.4%) | 771 (215) | -3.6% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3664 | 3062 (248) | 48% | 49% | -0.9% (-4.5% to +2.9%) | 3161 (310) | -0.1% (-0.4% to +0.2%) | +0.2% (-0.0% to +0.3%) | hypothesis (range includes zero) |
| sport = nba, stat/market = reb | 3137 | 3028 (247) | 63% | 62% | -3.0% (-5.3% to -0.8%) | 1137 (229) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3137 | 3028 (247) | 63% | 62% | -3.0% (-5.3% to -0.8%) | 1137 (229) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3155 | 3023 (250) | 61% | 62% | -6.9% (-9.0% to -4.8%) | 1987 (235) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3155 | 3023 (250) | 61% | 62% | -6.9% (-9.0% to -4.8%) | 1987 (235) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2790 | 2707 (247) | 51% | 50% | +1.2% (-3.0% to +5.3%) | 2427 (235) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2783 | 2701 (247) | 50% | 50% | +1.0% (-3.2% to +5.1%) | 2419 (234) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2783 | 2701 (247) | 50% | 50% | +1.0% (-3.2% to +5.1%) | 2419 (234) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2484 | 2373 (244) | 65% | 65% | -3.4% (-5.6% to -1.2%) | 446 (182) | -4.3% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2484 | 2373 (244) | 65% | 65% | -3.4% (-5.6% to -1.2%) | 446 (182) | -4.3% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2951 | 2302 (235) | 52% | 54% | -4.3% (-7.8% to -0.8%) | 2531 (297) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2369 | 2254 (249) | 62% | 61% | -2.9% (-5.7% to +0.0%) | 1115 (231) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2369 | 2254 (249) | 62% | 61% | -2.9% (-5.7% to +0.0%) | 1115 (231) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2196 (194) | 60% | 61% | -5.7% (-8.8% to -2.6%) | 1094 (196) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2227 | 2164 (240) | 52% | 51% | +3.2% (-1.3% to +7.7%) | 1918 (227) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2072 | 1993 (240) | 52% | 53% | +0.7% (-3.9% to +5.3%) | 1753 (241) | -2.1% (-2.3% to -1.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1950 | 1863 (222) | 68% | 68% | -6.0% (-8.5% to -3.4%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1950 | 1863 (222) | 68% | 68% | -6.0% (-8.5% to -3.4%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1811 | 1748 (240) | 52% | 53% | -0.1% (-5.0% to +4.8%) | 1514 (233) | -2.4% (-2.6% to -2.1%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1583 | 1507 (223) | 69% | 68% | -5.7% (-8.5% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1583 | 1507 (223) | 69% | 68% | -5.7% (-8.5% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1993 | 1444 (246) | 44% | 46% | -2.1% (-7.3% to +2.8%) | 1766 (309) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1538 | 1435 (247) | 66% | 62% | +0.7% (-3.2% to +4.4%) | 1346 (249) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1458 | 1390 (230) | 68% | 68% | -6.2% (-9.6% to -2.8%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1458 | 1390 (230) | 68% | 68% | -6.2% (-9.6% to -2.8%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1303 | 1246 (144) | 57% | 53% | +5.5% (+1.0% to +10.4%) | 1117 (133) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1286 | 1208 (244) | 45% | 46% | -1.3% (-6.6% to +3.9%) | 1190 (253) | +0.1% (-0.2% to +0.3%) | +0.5% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1121 | 584 (208) | 43% | 48% | -6.7% (-14.2% to +1.1%) | 952 (275) | +3.9% (+3.2% to +4.6%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 606 | 584 (208) | 43% | 48% | -6.7% (-14.2% to +1.1%) | 554 (198) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 556 | 537 (176) | 45% | 49% | -7.6% (-16.4% to +1.0%) | 501 (166) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 693 | 519 (201) | 43% | 48% | -7.3% (-15.1% to +0.5%) | 616 (248) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 340 | 320 (154) | 72% | 63% | +8.4% (+0.8% to +15.6%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 340 | 320 (154) | 72% | 63% | +8.4% (+0.8% to +15.6%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 335 | 302 (151) | 41% | 46% | -8.0% (-19.2% to +4.0%) | 317 (161) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.8% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 322 | 282 (145) | 45% | 50% | -5.4% (-16.1% to +5.5%) | 284 (158) | +1.7% (+0.6% to +3.3%) | -2.2% (-4.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 233 | 223 (138) | 60% | 57% | +6.8% (-3.7% to +15.9%) | 203 (132) | -2.0% (-2.6% to -1.4%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 207 | 201 (129) | 64% | 68% | -8.6% (-19.2% to +1.8%) | 190 (122) | -3.9% (-4.5% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 271 | 201 (129) | 64% | 68% | -8.6% (-19.2% to +1.8%) | 246 (171) | -3.8% (-4.2% to -3.2%) | -0.2% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 147 | 113 (74) | 62% | 68% | -11.3% (-25.7% to +2.4%) | 137 (97) | -3.9% (-4.5% to -3.4%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 147 | 113 (74) | 62% | 68% | -11.3% (-25.7% to +2.4%) | 137 (97) | -3.9% (-4.5% to -3.4%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 123 | 88 (55) | 66% | 68% | -5.1% (-21.9% to +11.1%) | 108 (74) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 125 | 88 (55) | 66% | 68% | -5.1% (-21.9% to +11.1%) | 110 (76) | -3.5% (-4.2% to -2.7%) | -0.0% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 99 | 87 (57) | 71% | 62% | +8.1% (-6.4% to +21.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 99 | 87 (57) | 71% | 62% | +8.1% (-6.4% to +21.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 134 | 84 (68) | 32% | 38% | -12.9% (-36.0% to +11.4%) | 117 (93) | +4.4% (+3.5% to +5.3%) | +0.9% (+0.1% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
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
