# Research lab report

Built 2026-12-06T19:36:20Z UTC from 17193 logged code candidates (15364 settled, 5606 with a close, 259 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 12655, ROI -4.9%; CLV n 2763 over 238 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 509, ROI -8.0%; CLV n 773 over 217 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2200, ROI -0.1%; CLV n 2070 over 193 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 15364, ROI -4.3%; CLV n 5266 over 194 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 322 over 51 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5329, ROI -4.9%; CLV n 2344 over 238 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 176, ROI +6.2%; CLV n 166 over 108 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 7326, ROI -4.9%; CLV n 422 over 158 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 163, ROI -12.4%; CLV n 204 over 138 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1776, ROI -2.4%; CLV n 946 over 190 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2406, ROI -7.6%; CLV n 1684 over 193 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2830, ROI -3.6%; CLV n 679 over 181 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2315, ROI -2.7%; CLV n 964 over 188 games, -4.6%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +10.2%; CLV n 250 over 122 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 72, ROI +9.9%; CLV n 72 over 46 games, -5.5%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1851, ROI -3.7%; CLV n 377 over 155 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1080, ROI -8.1%; CLV n 88 over 60 games, -8.4%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 262 over 51 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1163, ROI -4.2%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1458, ROI -5.3%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 94, ROI -12.6%; CLV n 112 over 76 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3149, ROI -0.2%; CLV n 3007 over 211 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12052, ROI -5.3%; CLV n 2133 over 208 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 92 over 62 games, -3.7%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 262 over 51 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 13415, ROI -4.2%; CLV n 3426 over 222 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1949, ROI -5.2%; CLV n 2180 over 246 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 9377, ROI -5.0%; CLV n 1077 over 230 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1425, ROI -3.3%; CLV n 1289 over 189 games, -2.3%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1212, ROI -0.7%; CLV n 1482 over 243 games, +1.5%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3350, ROI -4.1%; CLV n 1758 over 195 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 7735, ROI -4.9%; CLV n 2656 over 225 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1629, ROI -2.8%; CLV n 1494 over 193 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 66, ROI -1.3%; CLV n 92 over 73 games, +4.1%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 136 over 48 games, +8.2%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 91 over 42 games, +5.5%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4870, ROI -4.9%; CLV n 108 over 77 games, -7.1%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 12643, ROI -4.9%; CLV n 2751 over 238 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 454, ROI -8.5%; CLV n 529 over 199 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2209, ROI +0.1%; CLV n 2079 over 193 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 58, ROI -1.8%; CLV n 247 over 90 games, +8.0%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1830, ROI -6.3%; CLV n 977 over 166 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 8770, ROI -3.8%; CLV n 2500 over 213 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4764, ROI -4.5%; CLV n 2129 over 243 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5015, ROI -6.6%; CLV n 2151 over 256 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 10349, ROI -3.2%; CLV n 3455 over 194 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 14263, ROI -5.0%; CLV n 4567 over 259 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1101, ROI +4.3%; CLV n 1039 over 115 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 509, ROI -8.0%; CLV n 495 over 164 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2200, ROI -0.1%; CLV n 2070 over 193 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 12655, ROI -4.9%; CLV n 2701 over 194 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 273 over 51 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 31 games, -5.7%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 94, ROI -12.6%; CLV n 112 over 76 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 240, ROI -9.6%; CLV n 230 over 122 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 269, ROI -6.6%; CLV n 281 over 134 games, +2.3%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1751, ROI +1.7%; CLV n 1628 over 188 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 449, ROI -7.1%; CLV n 442 over 142 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1158, ROI -1.1%; CLV n 1149 over 205 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 92 over 62 games, -3.7%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 11334, ROI -5.2%; CLV n 1410 over 193 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 262 over 51 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1776, ROI -2.4%; CLV n 946 over 190 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2406, ROI -7.6%; CLV n 1684 over 193 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2830, ROI -3.6%; CLV n 679 over 181 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2315, ROI -2.7%; CLV n 964 over 188 games, -4.6%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +10.2%; CLV n 250 over 122 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 163, ROI -12.4%; CLV n 163 over 102 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 72, ROI +9.9%; CLV n 72 over 46 games, -5.5%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1851, ROI -3.7%; CLV n 377 over 155 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1080, ROI -8.1%; CLV n 88 over 60 games, -8.4%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 262 over 51 games, +6.9%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1163, ROI -4.2%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1458, ROI -5.3%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 17193 | 15364 (196) | 64% | 64% | -4.3% (-5.7% to -2.9%) | 5606 (259) | -4.5% (-4.8% to -4.2%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 16697 | 15364 (196) | 64% | 64% | -4.3% (-5.7% to -2.9%) | 5266 (194) | -5.1% (-5.3% to -4.9%) | -0.1% (-0.2% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 16029 | 14263 (195) | 65% | 65% | -5.0% (-6.5% to -3.5%) | 4567 (259) | -5.0% (-5.3% to -4.6%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 14644 | 13415 (196) | 66% | 66% | -4.2% (-5.7% to -2.7%) | 3426 (222) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 13882 | 12655 (196) | 68% | 67% | -4.9% (-6.3% to -3.3%) | 2763 (238) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 13801 | 12655 (196) | 68% | 67% | -4.9% (-6.3% to -3.3%) | 2701 (194) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 13870 | 12643 (196) | 68% | 67% | -4.9% (-6.4% to -3.5%) | 2751 (238) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 13131 | 12052 (195) | 67% | 66% | -5.3% (-7.0% to -3.4%) | 2133 (208) | -7.5% (-8.0% to -7.1%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 12358 | 11334 (189) | 68% | 68% | -5.2% (-6.9% to -3.5%) | 1410 (193) | -11.4% (-11.8% to -11.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 11245 | 10349 (196) | 65% | 64% | -3.2% (-4.8% to -1.6%) | 3455 (194) | -5.0% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 10330 | 9377 (192) | 70% | 69% | -5.0% (-6.6% to -3.4%) | 1077 (230) | -9.4% (-9.8% to -9.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 10062 | 8770 (169) | 66% | 65% | -3.8% (-5.4% to -2.2%) | 2500 (213) | -5.3% (-5.8% to -4.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 8482 | 7735 (196) | 64% | 64% | -4.9% (-6.7% to -3.1%) | 2656 (225) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 7999 | 7326 (183) | 71% | 71% | -4.9% (-6.5% to -3.2%) | 422 (158) | -9.3% (-10.0% to -8.7%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5886 | 5329 (196) | 63% | 62% | -4.9% (-6.9% to -2.9%) | 2344 (238) | -8.6% (-8.9% to -8.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 5948 | 5015 (192) | 63% | 65% | -6.6% (-9.0% to -4.2%) | 2151 (256) | -3.7% (-4.2% to -3.1%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5346 | 4870 (169) | 73% | 73% | -4.9% (-6.5% to -3.2%) | 108 (77) | -7.1% (-8.5% to -5.8%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5214 | 4764 (195) | 63% | 63% | -4.5% (-6.6% to -2.3%) | 2129 (243) | -4.0% (-4.4% to -3.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3629 | 3350 (196) | 62% | 61% | -4.1% (-6.3% to -1.9%) | 1758 (195) | -8.1% (-8.4% to -7.8%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3448 | 3149 (195) | 56% | 55% | -0.2% (-3.6% to +3.3%) | 3007 (211) | -3.4% (-3.6% to -3.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3056 | 2830 (195) | 64% | 64% | -3.6% (-5.9% to -1.3%) | 679 (181) | -3.5% (-3.9% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3056 | 2830 (195) | 64% | 64% | -3.6% (-5.9% to -1.3%) | 679 (181) | -3.5% (-3.9% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3122 | 2533 (195) | 47% | 49% | -2.1% (-6.1% to +1.9%) | 2674 (245) | -0.3% (-0.6% to +0.0%) | +0.1% (-0.0% to +0.4%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2628 | 2406 (196) | 61% | 62% | -7.6% (-10.0% to -5.5%) | 1684 (193) | -5.7% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2628 | 2406 (196) | 61% | 62% | -7.6% (-10.0% to -5.5%) | 1684 (193) | -5.7% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2490 | 2315 (193) | 62% | 62% | -2.7% (-5.5% to -0.0%) | 964 (188) | -4.6% (-5.1% to -4.1%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2490 | 2315 (193) | 62% | 62% | -2.7% (-5.5% to -0.0%) | 964 (188) | -4.6% (-5.1% to -4.1%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2365 | 2209 (195) | 50% | 50% | +0.1% (-4.5% to +4.8%) | 2079 (193) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2356 | 2200 (195) | 50% | 50% | -0.1% (-4.9% to +4.5%) | 2070 (193) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2356 | 2200 (195) | 50% | 50% | -0.1% (-4.9% to +4.5%) | 2070 (193) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2549 | 1949 (196) | 51% | 53% | -5.2% (-9.2% to -1.4%) | 2180 (246) | -1.8% (-2.2% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2021 | 1851 (190) | 65% | 65% | -3.7% (-6.2% to -1.0%) | 377 (155) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2021 | 1851 (190) | 65% | 65% | -3.7% (-6.2% to -1.0%) | 377 (155) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1917 | 1830 (161) | 59% | 61% | -6.3% (-9.6% to -3.0%) | 977 (166) | -3.4% (-3.8% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1945 | 1776 (195) | 62% | 61% | -2.4% (-5.7% to +0.9%) | 946 (190) | -5.2% (-5.6% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1945 | 1776 (195) | 62% | 61% | -2.4% (-5.7% to +0.9%) | 946 (190) | -5.2% (-5.6% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1881 | 1751 (190) | 51% | 51% | +1.7% (-3.6% to +6.9%) | 1628 (188) | -1.9% (-2.1% to -1.6%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1749 | 1629 (189) | 51% | 53% | -2.8% (-7.8% to +2.3%) | 1494 (193) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1585 | 1458 (168) | 68% | 68% | -5.3% (-8.2% to -2.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1585 | 1458 (168) | 68% | 68% | -5.3% (-8.2% to -2.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1533 | 1425 (189) | 50% | 53% | -3.3% (-8.5% to +2.1%) | 1289 (189) | -2.3% (-2.6% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1701 | 1212 (193) | 45% | 46% | -0.7% (-6.0% to +4.9%) | 1482 (243) | +1.5% (+1.1% to +2.0%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1265 | 1163 (169) | 70% | 68% | -4.2% (-7.3% to -1.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1265 | 1163 (169) | 70% | 68% | -4.2% (-7.3% to -1.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1303 | 1158 (195) | 65% | 62% | -1.1% (-5.2% to +3.3%) | 1149 (205) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1164 | 1101 (117) | 56% | 53% | +4.3% (-0.7% to +9.0%) | 1039 (115) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1169 | 1080 (176) | 66% | 68% | -8.1% (-12.0% to -4.2%) | 88 (60) | -8.4% (-10.7% to -6.1%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1169 | 1080 (176) | 66% | 68% | -8.1% (-12.0% to -4.2%) | 88 (60) | -8.4% (-10.7% to -6.1%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1106 | 1014 (191) | 45% | 46% | +0.3% (-5.4% to +6.1%) | 1026 (200) | -0.0% (-0.3% to +0.3%) | +0.5% (+0.2% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 955 | 509 (168) | 42% | 48% | -8.0% (-16.1% to +0.2%) | 773 (217) | +3.7% (+2.9% to +4.6%) | -1.3% (-1.7% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 540 | 509 (168) | 42% | 48% | -8.0% (-16.1% to +0.2%) | 495 (164) | +1.4% (+1.0% to +1.9%) | -1.4% (-1.7% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 3-6% | 604 | 454 (163) | 42% | 48% | -8.5% (-16.3% to -0.2%) | 529 (199) | +1.7% (+1.3% to +2.1%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 475 | 449 (142) | 45% | 49% | -7.1% (-17.2% to +3.2%) | 442 (142) | -1.4% (-1.8% to -0.9%) | +0.4% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 298 | 269 (128) | 41% | 46% | -6.6% (-18.2% to +6.8%) | 281 (134) | +2.3% (+1.6% to +3.0%) | -1.8% (-2.3% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 282 | 250 (122) | 72% | 63% | +10.2% (+1.8% to +18.4%) | 250 (122) | -5.6% (-6.0% to -5.2%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 282 | 250 (122) | 72% | 63% | +10.2% (+1.8% to +18.4%) | 250 (122) | -5.6% (-6.0% to -5.2%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 264 | 240 (119) | 43% | 50% | -9.6% (-21.9% to +2.6%) | 230 (122) | +1.8% (+0.3% to +3.9%) | -1.0% (-1.6% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 186 | 176 (111) | 60% | 57% | +6.2% (-4.5% to +17.1%) | 166 (108) | -2.2% (-2.8% to -1.5%) | -0.7% (-1.2% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 170 | 163 (102) | 61% | 68% | -12.4% (-24.6% to -0.2%) | 163 (102) | -3.9% (-4.6% to -3.2%) | -0.5% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 221 | 163 (102) | 61% | 68% | -12.4% (-24.6% to -0.2%) | 204 (138) | -3.8% (-4.3% to -3.2%) | -0.3% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 118 | 94 (60) | 61% | 67% | -12.6% (-29.0% to +3.1%) | 112 (76) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 118 | 94 (60) | 61% | 67% | -12.6% (-29.0% to +3.1%) | 112 (76) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 86 | 72 (46) | 72% | 62% | +9.9% (-6.2% to +25.3%) | 72 (46) | -5.5% (-6.1% to -4.9%) | -0.7% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 86 | 72 (46) | 72% | 62% | +9.9% (-6.2% to +25.3%) | 72 (46) | -5.5% (-6.1% to -4.9%) | -0.7% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 103 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 92 (62) | -3.7% (-4.5% to -2.8%) | -0.1% (-1.0% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 103 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 92 (62) | -3.7% (-4.5% to -2.8%) | -0.1% (-1.0% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 109 | 66 (52) | 36% | 38% | -1.3% (-29.6% to +28.3%) | 92 (73) | +4.1% (+3.1% to +5.3%) | +0.9% (-0.0% to +2.0%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 354 | 58 (38) | 43% | 48% | -1.8% (-28.6% to +26.9%) | 247 (90) | +8.0% (+6.0% to +10.3%) | -1.4% (-2.6% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 216 | 0 (0) | – | – | – (–) | 136 (48) | +8.2% (+6.3% to +10.4%) | -0.3% (-2.0% to +1.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 127 | 0 (0) | – | – | – (–) | 91 (42) | +5.5% (+4.5% to +6.5%) | -1.8% (-2.5% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 66 | 0 (0) | – | – | – (–) | 49 (31) | -5.7% (-6.4% to -5.2%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 15 | 0 (0) | – | – | – (–) | 13 (13) | -2.1% (-3.3% to -1.1%) | +3.5% (+2.5% to +4.5%) | hypothesis |
| lane = value, side = yes | 393 | 0 (0) | – | – | – (–) | 262 (51) | +6.9% (+5.8% to +8.1%) | -1.0% (-2.1% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 410 | 0 (0) | – | – | – (–) | 273 (51) | +6.6% (+5.5% to +7.8%) | -1.1% (-2.1% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 393 | 0 (0) | – | – | – (–) | 262 (51) | +6.9% (+5.8% to +8.1%) | -1.0% (-2.1% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 476 | 0 (0) | – | – | – (–) | 322 (51) | +4.7% (+3.7% to +5.9%) | -1.1% (-2.0% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 393 | 0 (0) | – | – | – (–) | 262 (51) | +6.9% (+5.8% to +8.1%) | -1.0% (-2.1% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 5 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 36 | 0 (0) | – | – | – (–) | 28 (23) | -3.9% (-4.5% to -3.4%) | -0.5% (-1.1% to +0.1%) | hypothesis |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 18 | 0 (0) | – | – | – (–) | 13 (13) | -6.0% (-7.1% to -4.5%) | -0.3% (-0.7% to +0.2%) | hypothesis |
| sport = nfl, stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 20 | 0 (0) | – | – | – (–) | 18 (14) | +17.1% (-2.3% to +36.6%) | +3.0% (+2.2% to +3.7%) | hypothesis |
| sport = soccer, stat/market = moneyline | 15 | 0 (0) | – | – | – (–) | 13 (13) | -2.1% (-3.3% to -1.1%) | +3.5% (+2.5% to +4.5%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 393 | 0 (0) | – | – | – (–) | 262 (51) | +6.9% (+5.8% to +8.1%) | -1.0% (-2.1% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 5 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 18 | 0 (0) | – | – | – (–) | 13 (13) | -6.0% (-7.1% to -4.5%) | -0.3% (-0.7% to +0.2%) | hypothesis |
| stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
