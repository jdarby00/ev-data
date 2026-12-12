# Research lab report

Built 2026-12-12T19:36:31Z UTC from 19460 logged code candidates (17629 settled, 6317 with a close, 297 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 14583, ROI -4.9%; CLV n 3122 over 273 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 558, ROI -8.7%; CLV n 860 over 249 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2488, ROI +0.8%; CLV n 2335 over 220 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 17629, ROI -4.2%; CLV n 5927 over 221 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 368 over 58 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6119, ROI -4.8%; CLV n 2647 over 273 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 197, ROI +6.7%; CLV n 187 over 122 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 8464, ROI -4.9%; CLV n 478 over 181 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI -11.9%; CLV n 232 over 158 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2041, ROI -2.8%; CLV n 1074 over 216 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2733, ROI -7.0%; CLV n 1898 over 220 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3234, ROI -3.5%; CLV n 747 over 203 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2675, ROI -2.4%; CLV n 1078 over 215 games, -4.7%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2132, ROI -3.3%; CLV n 430 over 174 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1241, ROI -6.2%; CLV n 94 over 66 games, -8.1%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1346, ROI -6.0%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1664, ROI -6.1%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 103, ROI -13.3%; CLV n 127 over 87 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3566, ROI +1.5%; CLV n 3405 over 242 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13880, ROI -5.5%; CLV n 2385 over 240 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 80, ROI -10.1%; CLV n 105 over 71 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 15448, ROI -4.2%; CLV n 3872 over 254 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2181, ROI -4.3%; CLV n 2445 over 281 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 10827, ROI -5.1%; CLV n 1219 over 264 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1611, ROI -1.1%; CLV n 1453 over 215 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1354, ROI -1.9%; CLV n 1661 over 278 games, +1.5%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3837, ROI -3.7%; CLV n 1984 over 222 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 8885, ROI -4.8%; CLV n 3001 over 257 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1835, ROI -0.4%; CLV n 1678 over 220 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -9.7%; CLV n 106 over 84 games, +4.1%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 156 over 54 games, +8.1%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 101 over 48 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5648, ROI -4.9%; CLV n 122 over 87 games, -6.9%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 14572, ROI -4.9%; CLV n 3111 over 273 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 494, ROI -9.3%; CLV n 580 over 228 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2496, ROI +0.9%; CLV n 2343 over 220 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 67, ROI -2.1%; CLV n 283 over 103 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2078, ROI -6.5%; CLV n 1065 over 187 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 10424, ROI -3.5%; CLV n 2971 over 243 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5127, ROI -4.5%; CLV n 2281 over 278 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5675, ROI -6.9%; CLV n 2400 over 294 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 11954, ROI -2.9%; CLV n 3917 over 221 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 16467, ROI -4.9%; CLV n 5220 over 297 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1162, ROI +5.3%; CLV n 1097 over 127 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 558, ROI -8.7%; CLV n 542 over 188 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2488, ROI +0.8%; CLV n 2335 over 220 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 14583, ROI -4.9%; CLV n 3050 over 221 games, -8.8%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 312 over 58 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 56 over 36 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 103, ROI -13.3%; CLV n 127 over 87 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 263, ROI -8.2%; CLV n 254 over 139 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 295, ROI -9.1%; CLV n 311 over 155 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1992, ROI +2.7%; CLV n 1848 over 213 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 496, ROI -6.9%; CLV n 487 over 159 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1311, ROI +1.6%; CLV n 1303 over 233 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 80, ROI -10.1%; CLV n 105 over 71 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13089, ROI -5.4%; CLV n 1587 over 221 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2041, ROI -2.8%; CLV n 1074 over 216 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2733, ROI -7.0%; CLV n 1898 over 220 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3234, ROI -3.5%; CLV n 747 over 203 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2675, ROI -2.4%; CLV n 1078 over 215 games, -4.7%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI -11.9%; CLV n 183 over 115 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2132, ROI -3.3%; CLV n 430 over 174 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1241, ROI -6.2%; CLV n 94 over 66 games, -8.1%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 33 over 27 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1346, ROI -6.0%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1664, ROI -6.1%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 19460 | 17629 (223) | 64% | 64% | -4.2% (-5.3% to -3.0%) | 6317 (297) | -4.5% (-4.7% to -4.2%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 18948 | 17629 (223) | 64% | 64% | -4.2% (-5.3% to -3.0%) | 5927 (221) | -5.1% (-5.3% to -4.9%) | -0.1% (-0.2% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 18237 | 16467 (222) | 65% | 65% | -4.9% (-6.2% to -3.5%) | 5220 (297) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 16723 | 15448 (223) | 66% | 66% | -4.2% (-5.5% to -2.8%) | 3872 (254) | -6.2% (-6.4% to -5.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 15846 | 14583 (223) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 3122 (273) | -8.8% (-9.0% to -8.5%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 15759 | 14583 (223) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 3050 (221) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 15835 | 14572 (223) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 3111 (273) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 15019 | 13880 (222) | 67% | 67% | -5.5% (-7.1% to -3.9%) | 2385 (240) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 14172 | 13089 (216) | 68% | 68% | -5.4% (-7.0% to -3.9%) | 1587 (221) | -11.3% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 12782 | 11954 (223) | 65% | 64% | -2.9% (-4.3% to -1.5%) | 3917 (221) | -5.0% (-5.2% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 11827 | 10827 (219) | 70% | 69% | -5.1% (-6.5% to -3.6%) | 1219 (264) | -9.2% (-9.6% to -8.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 11814 | 10424 (194) | 66% | 65% | -3.5% (-5.0% to -2.1%) | 2971 (243) | -5.3% (-5.6% to -4.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 9647 | 8885 (223) | 64% | 64% | -4.8% (-6.5% to -3.3%) | 3001 (257) | -8.8% (-9.0% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 9159 | 8464 (210) | 71% | 71% | -4.9% (-6.4% to -3.4%) | 478 (181) | -9.2% (-9.7% to -8.6%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6690 | 6119 (223) | 63% | 62% | -4.8% (-6.6% to -2.9%) | 2647 (273) | -8.6% (-8.8% to -8.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6678 | 5675 (219) | 63% | 65% | -6.9% (-9.1% to -4.7%) | 2400 (294) | -3.6% (-4.1% to -3.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6145 | 5648 (196) | 73% | 73% | -4.9% (-6.4% to -3.4%) | 122 (87) | -6.9% (-8.2% to -5.8%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5494 | 5127 (221) | 63% | 63% | -4.5% (-6.6% to -2.5%) | 2281 (278) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4105 | 3837 (223) | 62% | 61% | -3.7% (-5.8% to -1.7%) | 1984 (222) | -8.1% (-8.4% to -7.9%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3795 | 3566 (222) | 57% | 55% | +1.5% (-1.7% to +4.8%) | 3405 (242) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3458 | 3234 (222) | 64% | 64% | -3.5% (-5.6% to -1.4%) | 747 (203) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3458 | 3234 (222) | 64% | 64% | -3.5% (-5.6% to -1.4%) | 747 (203) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3405 | 2849 (222) | 48% | 49% | -1.5% (-5.2% to +2.2%) | 3005 (280) | -0.3% (-0.6% to +0.0%) | +0.2% (-0.0% to +0.3%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2927 | 2733 (223) | 61% | 62% | -7.0% (-9.3% to -4.7%) | 1898 (220) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2927 | 2733 (223) | 61% | 62% | -7.0% (-9.3% to -4.7%) | 1898 (220) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2864 | 2675 (220) | 63% | 62% | -2.4% (-5.0% to +0.1%) | 1078 (215) | -4.7% (-5.1% to -4.3%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2864 | 2675 (220) | 63% | 62% | -2.4% (-5.0% to +0.1%) | 1078 (215) | -4.7% (-5.1% to -4.3%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2613 | 2496 (222) | 50% | 50% | +0.9% (-3.3% to +5.3%) | 2343 (220) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2605 | 2488 (222) | 50% | 50% | +0.8% (-3.5% to +5.2%) | 2335 (220) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2605 | 2488 (222) | 50% | 50% | +0.8% (-3.5% to +5.2%) | 2335 (220) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2737 | 2181 (223) | 52% | 54% | -4.3% (-8.0% to -0.6%) | 2445 (281) | -1.8% (-2.1% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2289 | 2132 (217) | 65% | 65% | -3.3% (-5.7% to -0.9%) | 430 (174) | -4.2% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2289 | 2132 (217) | 65% | 65% | -3.3% (-5.7% to -0.9%) | 430 (174) | -4.2% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2152 | 2078 (181) | 59% | 61% | -6.5% (-9.5% to -3.6%) | 1065 (187) | -3.4% (-3.8% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2203 | 2041 (222) | 62% | 61% | -2.8% (-5.7% to +0.3%) | 1074 (216) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2203 | 2041 (222) | 62% | 61% | -2.8% (-5.7% to +0.3%) | 1074 (216) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2083 | 1992 (215) | 51% | 51% | +2.7% (-2.2% to +7.5%) | 1848 (213) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1928 | 1835 (216) | 52% | 53% | -0.4% (-5.2% to +4.3%) | 1678 (220) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1796 | 1664 (195) | 68% | 68% | -6.1% (-8.7% to -3.3%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1796 | 1664 (195) | 68% | 68% | -6.1% (-8.7% to -3.3%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1690 | 1611 (216) | 51% | 53% | -1.1% (-6.0% to +4.2%) | 1453 (215) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1838 | 1354 (220) | 44% | 46% | -1.9% (-7.2% to +3.2%) | 1661 (278) | +1.5% (+1.1% to +1.9%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1462 | 1346 (196) | 68% | 68% | -6.0% (-8.9% to -3.0%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1462 | 1346 (196) | 68% | 68% | -6.0% (-8.9% to -3.0%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1426 | 1311 (222) | 67% | 62% | +1.6% (-2.3% to +5.6%) | 1303 (233) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1346 | 1241 (203) | 68% | 68% | -6.2% (-9.7% to -2.7%) | 94 (66) | -8.1% (-10.3% to -6.0%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1346 | 1241 (203) | 68% | 68% | -6.2% (-9.7% to -2.7%) | 94 (66) | -8.1% (-10.3% to -6.0%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1223 | 1162 (129) | 56% | 53% | +5.3% (+0.4% to +10.1%) | 1097 (127) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1215 | 1136 (218) | 45% | 46% | -1.2% (-6.7% to +4.1%) | 1150 (231) | +0.0% (-0.2% to +0.3%) | +0.5% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1009 | 558 (192) | 42% | 48% | -8.7% (-16.5% to -1.1%) | 860 (249) | +3.7% (+3.0% to +4.5%) | -1.3% (-1.8% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 584 | 558 (192) | 42% | 48% | -8.7% (-16.5% to -1.1%) | 542 (188) | +1.4% (+1.0% to +1.8%) | -1.5% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 522 | 496 (160) | 45% | 49% | -6.9% (-16.6% to +2.4%) | 487 (159) | -1.4% (-1.7% to -0.9%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 647 | 494 (186) | 42% | 48% | -9.3% (-16.6% to -1.4%) | 580 (228) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 316 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 316 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 325 | 295 (145) | 40% | 46% | -9.1% (-20.6% to +3.0%) | 311 (155) | +2.1% (+1.5% to +2.8%) | -1.9% (-2.4% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 286 | 263 (133) | 44% | 50% | -8.2% (-18.9% to +2.7%) | 254 (139) | +1.8% (+0.4% to +3.6%) | -1.0% (-1.6% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 206 | 197 (125) | 60% | 57% | +6.7% (-3.8% to +17.3%) | 187 (122) | -2.3% (-2.9% to -1.6%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 191 | 183 (115) | 61% | 68% | -11.9% (-23.6% to -0.9%) | 183 (115) | -3.9% (-4.5% to -3.3%) | -0.5% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 248 | 183 (115) | 61% | 68% | -11.9% (-23.6% to -0.9%) | 232 (158) | -3.8% (-4.3% to -3.3%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 132 | 103 (66) | 60% | 68% | -13.3% (-28.5% to +1.9%) | 127 (87) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 132 | 103 (66) | 60% | 68% | -13.3% (-28.5% to +1.9%) | 127 (87) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 116 | 80 (49) | 62% | 68% | -10.1% (-29.4% to +7.0%) | 105 (71) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 116 | 80 (49) | 62% | 68% | -10.1% (-29.4% to +7.0%) | 105 (71) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 119 | 75 (60) | 33% | 38% | -9.7% (-36.0% to +16.8%) | 106 (84) | +4.1% (+3.2% to +5.1%) | +0.9% (-0.0% to +1.9%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 365 | 67 (44) | 43% | 48% | -2.1% (-28.0% to +23.8%) | 283 (103) | +7.8% (+6.1% to +9.9%) | -1.5% (-2.5% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 219 | 0 (0) | – | – | – (–) | 156 (54) | +8.1% (+6.4% to +10.1%) | -0.5% (-2.1% to +1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 129 | 0 (0) | – | – | – (–) | 101 (48) | +5.7% (+4.7% to +6.7%) | -1.6% (-2.4% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 69 | 0 (0) | – | – | – (–) | 56 (36) | -5.5% (-6.2% to -4.9%) | -0.7% (-1.2% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 18 | 0 (0) | – | – | – (–) | 16 (16) | -2.3% (-3.4% to -1.4%) | +3.3% (+2.4% to +4.3%) | hypothesis |
| lane = value, side = yes | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 419 | 0 (0) | – | – | – (–) | 312 (58) | +6.6% (+5.6% to +7.8%) | -1.2% (-2.1% to +0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 6 | 0 (0) | – | – | – (–) | 6 (3) | +56.0% (3 games) | +1.1% (3 games) | hypothesis |
| side = yes | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 488 | 0 (0) | – | – | – (–) | 368 (58) | +4.7% (+3.8% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 39 | 0 (0) | – | – | – (–) | 33 (27) | -4.0% (-4.4% to -3.5%) | -0.5% (-1.0% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 19 | 0 (0) | – | – | – (–) | 14 (12) | -5.6% (-7.6% to -3.3%) | -1.8% (-3.7% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 24 | 0 (0) | – | – | – (–) | 22 (18) | +13.6% (-2.4% to +30.9%) | +2.7% (+1.8% to +3.5%) | hypothesis |
| sport = soccer, stat/market = moneyline | 18 | 0 (0) | – | – | – (–) | 16 (16) | -2.3% (-3.4% to -1.4%) | +3.3% (+2.4% to +4.3%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| sport = soccer, stat/market = total | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.9% (–) | -2.1% (–) | hypothesis |
| stat/market = anytime_td | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 19 | 0 (0) | – | – | – (–) | 14 (12) | -5.6% (-7.6% to -3.3%) | -1.8% (-3.7% to +0.2%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = total | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.9% (–) | -2.1% (–) | hypothesis |
