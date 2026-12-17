# Research lab report

Built 2026-12-17T11:12:01Z UTC from 21806 logged code candidates (20280 settled, 6682 with a close, 331 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 16948, ROI -5.1%; CLV n 3300 over 299 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 587, ROI -6.4%; CLV n 953 over 276 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2745, ROI +1.3%; CLV n 2429 over 235 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 20280, ROI -4.3%; CLV n 6203 over 238 games, -5.2%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 447 over 71 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 7128, ROI -5.0%; CLV n 2800 over 299 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 226, ROI +7.8%; CLV n 203 over 132 games, -2.0%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 9820, ROI -5.2%; CLV n 507 over 195 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 208, ROI -8.8%; CLV n 247 over 172 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2316, ROI -2.9%; CLV n 1119 over 232 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3121, ROI -6.4%; CLV n 2000 over 237 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3707, ROI -3.3%; CLV n 774 over 216 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3133, ROI -3.5%; CLV n 1144 over 230 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 334, ROI +8.3%; CLV n 301 over 146 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI +6.7%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2438, ROI -3.6%; CLV n 448 over 183 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1442, ROI -6.9%; CLV n 98 over 69 games, -8.6%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1555, ROI -5.5%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1935, ROI -6.3%; CLV n 32 over 24 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 117, ROI -13.0%; CLV n 137 over 97 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3951, ROI +1.8%; CLV n 3569 over 270 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 16121, ROI -5.8%; CLV n 2516 over 261 games, -7.6%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -3.4%; CLV n 111 over 77 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 17932, ROI -4.4%; CLV n 4143 over 275 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2348, ROI -3.8%; CLV n 2539 over 298 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 12597, ROI -5.3%; CLV n 1298 over 289 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1772, ROI +0.4%; CLV n 1521 over 234 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1466, ROI -2.1%; CLV n 1770 over 310 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4445, ROI -4.0%; CLV n 2093 over 242 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 10323, ROI -5.1%; CLV n 3172 over 281 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2021, ROI +1.1%; CLV n 1760 over 242 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 89, ROI -5.6%; CLV n 117 over 93 games, +4.4%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 183 over 66 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 119 over 58 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6575, ROI -5.1%; CLV n 130 over 94 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 16939, ROI -5.2%; CLV n 3289 over 298 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 522, ROI -7.0%; CLV n 617 over 249 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2751, ROI +1.4%; CLV n 2437 over 236 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 339 over 120 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2196, ROI -5.7%; CLV n 1094 over 196 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 12333, ROI -4.1%; CLV n 3251 over 275 games, -5.1%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5751, ROI -4.3%; CLV n 2337 over 300 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 6476, ROI -6.9%; CLV n 2566 over 328 games, -3.4%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 13804, ROI -3.1%; CLV n 4116 over 238 games, -5.1%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 19012, ROI -5.0%; CLV n 5561 over 331 games, -4.8%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1268, ROI +6.0%; CLV n 1121 over 134 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 587, ROI -6.4%; CLV n 555 over 199 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2745, ROI +1.3%; CLV n 2429 over 235 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16948, ROI -5.1%; CLV n 3219 over 238 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 385 over 71 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 117, ROI -13.0%; CLV n 137 over 97 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 283, ROI -5.1%; CLV n 285 over 159 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 304, ROI -7.7%; CLV n 317 over 161 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2185, ROI +3.4%; CLV n 1928 over 228 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 560, ROI -7.2%; CLV n 501 over 166 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1483, ROI +0.7%; CLV n 1356 over 251 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -3.4%; CLV n 109 over 75 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 15257, ROI -5.7%; CLV n 1698 over 238 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2316, ROI -2.9%; CLV n 1119 over 232 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3121, ROI -6.4%; CLV n 2000 over 237 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3707, ROI -3.3%; CLV n 774 over 216 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3133, ROI -3.5%; CLV n 1144 over 230 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 334, ROI +8.3%; CLV n 301 over 146 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 208, ROI -8.8%; CLV n 191 over 123 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI +6.7%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2438, ROI -3.6%; CLV n 448 over 183 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1442, ROI -6.9%; CLV n 98 over 69 games, -8.6%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1555, ROI -5.5%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1935, ROI -6.3%; CLV n 32 over 24 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 21806 | 20280 (261) | 65% | 64% | -4.3% (-5.4% to -3.2%) | 6682 (331) | -4.4% (-4.7% to -4.2%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 21194 | 20280 (261) | 65% | 64% | -4.3% (-5.4% to -3.2%) | 6203 (238) | -5.2% (-5.4% to -5.0%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 20480 | 19012 (260) | 65% | 65% | -5.0% (-6.2% to -3.8%) | 5561 (331) | -4.8% (-5.1% to -4.5%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 18808 | 17932 (261) | 66% | 66% | -4.4% (-5.7% to -3.2%) | 4143 (275) | -6.2% (-6.4% to -5.9%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 17853 | 16948 (261) | 68% | 67% | -5.1% (-6.5% to -3.8%) | 3300 (299) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 17756 | 16948 (261) | 68% | 67% | -5.1% (-6.5% to -3.8%) | 3219 (238) | -8.9% (-9.1% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 17843 | 16939 (261) | 68% | 67% | -5.2% (-6.5% to -3.9%) | 3289 (298) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 16905 | 16121 (260) | 66% | 67% | -5.8% (-7.3% to -4.3%) | 2516 (261) | -7.6% (-8.0% to -7.2%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 15989 | 15257 (254) | 68% | 68% | -5.7% (-7.2% to -4.2%) | 1698 (238) | -11.3% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 14313 | 13804 (261) | 65% | 64% | -3.1% (-4.5% to -1.8%) | 4116 (238) | -5.1% (-5.3% to -4.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 13317 | 12597 (257) | 69% | 69% | -5.3% (-6.8% to -4.0%) | 1298 (289) | -9.2% (-9.6% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 13397 | 12333 (232) | 66% | 66% | -4.1% (-5.5% to -2.8%) | 3251 (275) | -5.1% (-5.4% to -4.7%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 10874 | 10323 (261) | 64% | 64% | -5.1% (-6.6% to -3.6%) | 3172 (281) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 10295 | 9820 (248) | 71% | 71% | -5.2% (-6.7% to -3.8%) | 507 (195) | -9.2% (-9.8% to -8.7%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 7565 | 7128 (261) | 63% | 62% | -5.0% (-6.9% to -3.4%) | 2800 (299) | -8.6% (-8.8% to -8.3%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6926 | 6575 (234) | 73% | 73% | -5.1% (-6.6% to -3.7%) | 130 (94) | -7.3% (-8.7% to -6.0%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7493 | 6476 (257) | 63% | 65% | -6.9% (-9.0% to -4.8%) | 2566 (328) | -3.4% (-3.9% to -2.9%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 6135 | 5751 (258) | 63% | 63% | -4.3% (-6.2% to -2.5%) | 2337 (300) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4637 | 4445 (261) | 62% | 61% | -4.0% (-5.9% to -2.0%) | 2093 (242) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4160 | 3951 (260) | 57% | 55% | +1.8% (-1.1% to +4.8%) | 3569 (270) | -3.4% (-3.6% to -3.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3852 | 3707 (260) | 65% | 64% | -3.3% (-5.3% to -1.5%) | 774 (216) | -3.6% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3852 | 3707 (260) | 65% | 64% | -3.3% (-5.3% to -1.5%) | 774 (216) | -3.6% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3248 | 3133 (258) | 63% | 62% | -3.5% (-5.9% to -1.2%) | 1144 (230) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3248 | 3133 (258) | 63% | 62% | -3.5% (-5.9% to -1.2%) | 1144 (230) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3259 | 3121 (261) | 61% | 62% | -6.4% (-8.4% to -4.2%) | 2000 (237) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3259 | 3121 (261) | 61% | 62% | -6.4% (-8.4% to -4.2%) | 2000 (237) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3709 | 3106 (258) | 48% | 49% | -0.7% (-4.3% to +2.7%) | 3172 (311) | -0.1% (-0.4% to +0.2%) | +0.2% (-0.0% to +0.3%) | hypothesis (range includes zero) |
| edge = 0-3% | 2836 | 2751 (258) | 51% | 50% | +1.4% (-2.8% to +5.5%) | 2437 (236) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2829 | 2745 (258) | 50% | 50% | +1.3% (-2.9% to +5.2%) | 2429 (235) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2829 | 2745 (258) | 50% | 50% | +1.3% (-2.9% to +5.2%) | 2429 (235) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2553 | 2438 (255) | 65% | 65% | -3.6% (-5.7% to -1.3%) | 448 (183) | -4.3% (-4.8% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2553 | 2438 (255) | 65% | 65% | -3.6% (-5.7% to -1.3%) | 448 (183) | -4.3% (-4.8% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2998 | 2348 (246) | 52% | 54% | -3.8% (-7.3% to -0.3%) | 2539 (298) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2438 | 2316 (260) | 62% | 61% | -2.9% (-5.5% to -0.1%) | 1119 (232) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2438 | 2316 (260) | 62% | 61% | -2.9% (-5.5% to -0.1%) | 1119 (232) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2196 (194) | 60% | 61% | -5.7% (-8.8% to -2.6%) | 1094 (196) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2250 | 2185 (246) | 52% | 51% | +3.4% (-1.0% to +8.0%) | 1928 (228) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2101 | 2021 (249) | 53% | 53% | +1.1% (-3.4% to +5.6%) | 1760 (242) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2025 | 1935 (233) | 68% | 68% | -6.3% (-8.7% to -3.7%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2025 | 1935 (233) | 68% | 68% | -6.3% (-8.7% to -3.7%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1836 | 1772 (249) | 52% | 53% | +0.4% (-4.2% to +5.3%) | 1521 (234) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.3% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1634 | 1555 (234) | 69% | 68% | -5.5% (-8.1% to -2.8%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1634 | 1555 (234) | 69% | 68% | -5.5% (-8.1% to -2.8%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1587 | 1483 (258) | 66% | 62% | +0.7% (-3.0% to +4.3%) | 1356 (251) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2016 | 1466 (255) | 44% | 46% | -2.1% (-7.2% to +2.7%) | 1770 (310) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = ra | 1514 | 1442 (241) | 67% | 68% | -6.9% (-10.1% to -3.5%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1514 | 1442 (241) | 67% | 68% | -6.9% (-10.1% to -3.5%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1326 | 1268 (151) | 57% | 53% | +6.0% (+1.6% to +10.6%) | 1121 (134) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1301 | 1222 (251) | 45% | 46% | -1.7% (-6.9% to +3.4%) | 1194 (254) | +0.1% (-0.2% to +0.3%) | +0.6% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1124 | 587 (211) | 43% | 48% | -6.4% (-14.0% to +1.2%) | 953 (276) | +3.9% (+3.2% to +4.7%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 609 | 587 (211) | 43% | 48% | -6.4% (-14.0% to +1.2%) | 555 (199) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 579 | 560 (185) | 45% | 49% | -7.2% (-16.2% to +1.3%) | 501 (166) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 696 | 522 (204) | 43% | 48% | -7.0% (-14.4% to +1.0%) | 617 (249) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 354 | 334 (160) | 72% | 63% | +8.3% (+1.3% to +15.3%) | 301 (146) | -5.6% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 354 | 334 (160) | 72% | 63% | +8.3% (+1.3% to +15.3%) | 301 (146) | -5.6% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 337 | 304 (153) | 41% | 46% | -7.7% (-18.9% to +4.3%) | 317 (161) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.8% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 323 | 283 (146) | 46% | 50% | -5.1% (-15.9% to +6.6%) | 285 (159) | +1.7% (+0.5% to +3.4%) | -2.2% (-4.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 237 | 226 (141) | 61% | 57% | +7.8% (-2.7% to +17.3%) | 203 (132) | -2.0% (-2.6% to -1.4%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 214 | 208 (134) | 63% | 68% | -8.8% (-19.2% to +1.4%) | 191 (123) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 278 | 208 (134) | 63% | 68% | -8.8% (-19.2% to +1.4%) | 247 (172) | -3.8% (-4.2% to -3.3%) | -0.2% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 151 | 117 (77) | 61% | 68% | -13.0% (-26.8% to +0.4%) | 137 (97) | -3.9% (-4.5% to -3.4%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 151 | 117 (77) | 61% | 68% | -13.0% (-26.8% to +0.4%) | 137 (97) | -3.9% (-4.5% to -3.4%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 126 | 91 (57) | 67% | 68% | -3.4% (-19.9% to +12.2%) | 109 (75) | -3.6% (-4.4% to -2.9%) | -0.1% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 128 | 91 (57) | 67% | 68% | -3.4% (-19.9% to +12.2%) | 111 (77) | -3.5% (-4.2% to -2.8%) | -0.1% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 103 | 91 (61) | 70% | 62% | +6.7% (-7.5% to +20.1%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 103 | 91 (61) | 70% | 62% | +6.7% (-7.5% to +20.1%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 139 | 89 (71) | 35% | 38% | -5.6% (-29.2% to +18.8%) | 117 (93) | +4.4% (+3.5% to +5.3%) | +0.9% (+0.1% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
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
