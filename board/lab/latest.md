# Research lab report

Built 2026-12-06T11:11:15Z UTC from 16515 logged code candidates (15364 settled, 5552 with a close, 252 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 12655, ROI -4.9%; CLV n 2754 over 232 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 509, ROI -8.0%; CLV n 728 over 210 games, +3.5%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2200, ROI -0.1%; CLV n 2070 over 193 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 15364, ROI -4.3%; CLV n 5266 over 194 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 268 over 44 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5329, ROI -4.9%; CLV n 2335 over 232 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 176, ROI +6.2%; CLV n 166 over 108 games, -2.2%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2533, ROI -2.1%; CLV n 2629 over 238 games, -0.4%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 7326, ROI -4.9%; CLV n 422 over 158 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 163, ROI -12.4%; CLV n 197 over 132 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1776, ROI -2.4%; CLV n 946 over 190 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2406, ROI -7.6%; CLV n 1684 over 193 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2830, ROI -3.6%; CLV n 679 over 181 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2315, ROI -2.7%; CLV n 964 over 188 games, -4.6%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +10.2%; CLV n 250 over 122 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 72, ROI +9.9%; CLV n 72 over 46 games, -5.5%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1851, ROI -3.7%; CLV n 377 over 155 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1080, ROI -8.1%; CLV n 88 over 60 games, -8.4%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1163, ROI -4.2%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1458, ROI -5.3%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 94, ROI -12.6%; CLV n 111 over 75 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3149, ROI -0.2%; CLV n 3006 over 210 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12052, ROI -5.3%; CLV n 2131 over 206 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 86 over 57 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 13415, ROI -4.2%; CLV n 3422 over 218 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1949, ROI -5.2%; CLV n 2130 over 239 games, -2.0%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 9377, ROI -5.0%; CLV n 1068 over 224 games, -9.5%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1425, ROI -3.3%; CLV n 1289 over 189 games, -2.3%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1212, ROI -0.7%; CLV n 1437 over 236 games, +1.3%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3350, ROI -4.1%; CLV n 1758 over 195 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 7735, ROI -4.9%; CLV n 2653 over 222 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1629, ROI -2.8%; CLV n 1494 over 193 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 66, ROI -1.3%; CLV n 86 over 69 games, +4.0%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 112 over 41 games, +8.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 77 over 36 games, +5.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4870, ROI -4.9%; CLV n 102 over 72 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 12643, ROI -4.9%; CLV n 2742 over 232 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 454, ROI -8.5%; CLV n 519 over 194 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2209, ROI +0.1%; CLV n 2079 over 193 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 58, ROI -1.8%; CLV n 212 over 83 games, +8.1%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1830, ROI -6.3%; CLV n 977 over 166 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 8770, ROI -3.8%; CLV n 2466 over 206 games, -5.5%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4764, ROI -4.5%; CLV n 2109 over 237 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5015, ROI -6.6%; CLV n 2097 over 249 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 10349, ROI -3.2%; CLV n 3455 over 194 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 14263, ROI -5.0%; CLV n 4513 over 252 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1101, ROI +4.3%; CLV n 1039 over 115 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 509, ROI -8.0%; CLV n 495 over 164 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2200, ROI -0.1%; CLV n 2070 over 193 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 12655, ROI -4.9%; CLV n 2701 over 194 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 228 over 44 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 40 over 25 games, -5.9%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 94, ROI -12.6%; CLV n 111 over 75 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 240, ROI -9.6%; CLV n 230 over 122 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 269, ROI -6.6%; CLV n 280 over 133 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1751, ROI +1.7%; CLV n 1628 over 188 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 449, ROI -7.1%; CLV n 442 over 142 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1158, ROI -1.1%; CLV n 1148 over 204 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 86 over 57 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 11334, ROI -5.2%; CLV n 1409 over 192 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1776, ROI -2.4%; CLV n 946 over 190 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2406, ROI -7.6%; CLV n 1684 over 193 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2830, ROI -3.6%; CLV n 679 over 181 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2315, ROI -2.7%; CLV n 964 over 188 games, -4.6%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +10.2%; CLV n 250 over 122 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 163, ROI -12.4%; CLV n 163 over 102 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 72, ROI +9.9%; CLV n 72 over 46 games, -5.5%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1851, ROI -3.7%; CLV n 377 over 155 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1080, ROI -8.1%; CLV n 88 over 60 games, -8.4%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1163, ROI -4.2%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1458, ROI -5.3%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 16515 | 15364 (196) | 64% | 64% | -4.3% (-5.7% to -2.9%) | 5552 (252) | -4.6% (-4.8% to -4.3%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 16109 | 15364 (196) | 64% | 64% | -4.3% (-5.7% to -2.9%) | 5266 (194) | -5.1% (-5.3% to -4.9%) | -0.1% (-0.2% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 15361 | 14263 (195) | 65% | 65% | -5.0% (-6.5% to -3.5%) | 4513 (252) | -5.1% (-5.4% to -4.8%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 14107 | 13415 (196) | 66% | 66% | -4.2% (-5.7% to -2.7%) | 3422 (218) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 13371 | 12655 (196) | 68% | 67% | -4.9% (-6.3% to -3.3%) | 2754 (232) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 13304 | 12655 (196) | 68% | 67% | -4.9% (-6.3% to -3.3%) | 2701 (194) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 13359 | 12643 (196) | 68% | 67% | -4.9% (-6.4% to -3.5%) | 2742 (232) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 12668 | 12052 (195) | 67% | 66% | -5.3% (-7.0% to -3.4%) | 2131 (206) | -7.5% (-8.0% to -7.1%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 11910 | 11334 (189) | 68% | 68% | -5.2% (-6.9% to -3.5%) | 1409 (192) | -11.4% (-11.8% to -11.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 10792 | 10349 (196) | 65% | 64% | -3.2% (-4.8% to -1.6%) | 3455 (194) | -5.0% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 9943 | 9377 (192) | 70% | 69% | -5.0% (-6.6% to -3.4%) | 1068 (224) | -9.5% (-9.8% to -9.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 9553 | 8770 (169) | 66% | 65% | -3.8% (-5.4% to -2.2%) | 2466 (206) | -5.5% (-5.9% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 8174 | 7735 (196) | 64% | 64% | -4.9% (-6.7% to -3.1%) | 2653 (222) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 7704 | 7326 (183) | 71% | 71% | -4.9% (-6.5% to -3.2%) | 422 (158) | -9.3% (-10.0% to -8.7%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5670 | 5329 (196) | 63% | 62% | -4.9% (-6.9% to -2.9%) | 2335 (232) | -8.6% (-8.9% to -8.3%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 5723 | 5015 (192) | 63% | 65% | -6.6% (-9.0% to -4.2%) | 2097 (249) | -3.9% (-4.4% to -3.4%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5143 | 4870 (169) | 73% | 73% | -4.9% (-6.5% to -3.2%) | 102 (72) | -7.3% (-8.8% to -6.0%) | -0.2% (-0.8% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5062 | 4764 (195) | 63% | 63% | -4.5% (-6.6% to -2.3%) | 2109 (237) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3502 | 3350 (196) | 62% | 61% | -4.1% (-6.3% to -1.9%) | 1758 (195) | -8.1% (-8.4% to -7.8%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3317 | 3149 (195) | 56% | 55% | -0.2% (-3.6% to +3.3%) | 3006 (210) | -3.4% (-3.6% to -3.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2949 | 2830 (195) | 64% | 64% | -3.6% (-5.9% to -1.3%) | 679 (181) | -3.5% (-3.9% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2949 | 2830 (195) | 64% | 64% | -3.6% (-5.9% to -1.3%) | 679 (181) | -3.5% (-3.9% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2961 | 2533 (195) | 47% | 49% | -2.1% (-6.1% to +1.9%) | 2629 (238) | -0.4% (-0.7% to -0.1%) | +0.2% (-0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2526 | 2406 (196) | 61% | 62% | -7.6% (-10.0% to -5.5%) | 1684 (193) | -5.7% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2526 | 2406 (196) | 61% | 62% | -7.6% (-10.0% to -5.5%) | 1684 (193) | -5.7% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2403 | 2315 (193) | 62% | 62% | -2.7% (-5.5% to -0.0%) | 964 (188) | -4.6% (-5.1% to -4.1%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2403 | 2315 (193) | 62% | 62% | -2.7% (-5.5% to -0.0%) | 964 (188) | -4.6% (-5.1% to -4.1%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2284 | 2209 (195) | 50% | 50% | +0.1% (-4.5% to +4.8%) | 2079 (193) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2275 | 2200 (195) | 50% | 50% | -0.1% (-4.9% to +4.5%) | 2070 (193) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2275 | 2200 (195) | 50% | 50% | -0.1% (-4.9% to +4.5%) | 2070 (193) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2408 | 1949 (196) | 51% | 53% | -5.2% (-9.2% to -1.4%) | 2130 (239) | -2.0% (-2.3% to -1.7%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1945 | 1851 (190) | 65% | 65% | -3.7% (-6.2% to -1.0%) | 377 (155) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1945 | 1851 (190) | 65% | 65% | -3.7% (-6.2% to -1.0%) | 377 (155) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1900 | 1830 (161) | 59% | 61% | -6.3% (-9.6% to -3.0%) | 977 (166) | -3.4% (-3.8% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1873 | 1776 (195) | 62% | 61% | -2.4% (-5.7% to +0.9%) | 946 (190) | -5.2% (-5.6% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1873 | 1776 (195) | 62% | 61% | -2.4% (-5.7% to +0.9%) | 946 (190) | -5.2% (-5.6% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1810 | 1751 (190) | 51% | 51% | +1.7% (-3.6% to +6.9%) | 1628 (188) | -1.9% (-2.1% to -1.6%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1692 | 1629 (189) | 51% | 53% | -2.8% (-7.8% to +2.3%) | 1494 (193) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1533 | 1458 (168) | 68% | 68% | -5.3% (-8.2% to -2.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1533 | 1458 (168) | 68% | 68% | -5.3% (-8.2% to -2.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1479 | 1425 (189) | 50% | 53% | -3.3% (-8.5% to +2.1%) | 1289 (189) | -2.3% (-2.6% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1591 | 1212 (193) | 45% | 46% | -0.7% (-6.0% to +4.9%) | 1437 (236) | +1.3% (+0.9% to +1.8%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1224 | 1163 (169) | 70% | 68% | -4.2% (-7.3% to -1.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1224 | 1163 (169) | 70% | 68% | -4.2% (-7.3% to -1.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1251 | 1158 (195) | 65% | 62% | -1.1% (-5.2% to +3.3%) | 1148 (204) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1154 | 1101 (117) | 56% | 53% | +4.3% (-0.7% to +9.0%) | 1039 (115) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1133 | 1080 (176) | 66% | 68% | -8.1% (-12.0% to -4.2%) | 88 (60) | -8.4% (-10.7% to -6.1%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1133 | 1080 (176) | 66% | 68% | -8.1% (-12.0% to -4.2%) | 88 (60) | -8.4% (-10.7% to -6.1%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1072 | 1014 (191) | 45% | 46% | +0.3% (-5.4% to +6.1%) | 1025 (199) | -0.0% (-0.3% to +0.3%) | +0.5% (+0.2% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 869 | 509 (168) | 42% | 48% | -8.0% (-16.1% to +0.2%) | 728 (210) | +3.5% (+2.6% to +4.4%) | -1.3% (-1.8% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 530 | 509 (168) | 42% | 48% | -8.0% (-16.1% to +0.2%) | 495 (164) | +1.4% (+1.0% to +1.9%) | -1.4% (-1.7% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 3-6% | 581 | 454 (163) | 42% | 48% | -8.5% (-16.3% to -0.2%) | 519 (194) | +1.6% (+1.1% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 465 | 449 (142) | 45% | 49% | -7.1% (-17.2% to +3.2%) | 442 (142) | -1.4% (-1.8% to -0.9%) | +0.4% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 293 | 269 (128) | 41% | 46% | -6.6% (-18.2% to +6.8%) | 280 (133) | +2.2% (+1.6% to +3.0%) | -1.8% (-2.3% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 270 | 250 (122) | 72% | 63% | +10.2% (+1.8% to +18.4%) | 250 (122) | -5.6% (-6.0% to -5.2%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 270 | 250 (122) | 72% | 63% | +10.2% (+1.8% to +18.4%) | 250 (122) | -5.6% (-6.0% to -5.2%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 256 | 240 (119) | 43% | 50% | -9.6% (-21.9% to +2.6%) | 230 (122) | +1.8% (+0.3% to +3.9%) | -1.0% (-1.6% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 180 | 176 (111) | 60% | 57% | +6.2% (-4.5% to +17.1%) | 166 (108) | -2.2% (-2.8% to -1.5%) | -0.7% (-1.2% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 169 | 163 (102) | 61% | 68% | -12.4% (-24.6% to -0.2%) | 163 (102) | -3.9% (-4.6% to -3.2%) | -0.5% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 210 | 163 (102) | 61% | 68% | -12.4% (-24.6% to -0.2%) | 197 (132) | -3.8% (-4.3% to -3.2%) | -0.3% (-0.8% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 114 | 94 (60) | 61% | 67% | -12.6% (-29.0% to +3.1%) | 111 (75) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 114 | 94 (60) | 61% | 67% | -12.6% (-29.0% to +3.1%) | 111 (75) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 84 | 72 (46) | 72% | 62% | +9.9% (-6.2% to +25.3%) | 72 (46) | -5.5% (-6.1% to -4.9%) | -0.7% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 84 | 72 (46) | 72% | 62% | +9.9% (-6.2% to +25.3%) | 72 (46) | -5.5% (-6.1% to -4.9%) | -0.7% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 96 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 86 (57) | -3.6% (-4.5% to -2.7%) | -0.1% (-1.0% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 96 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 86 (57) | -3.6% (-4.5% to -2.7%) | -0.1% (-1.0% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 97 | 66 (52) | 36% | 38% | -1.3% (-29.6% to +28.3%) | 86 (69) | +4.0% (+2.9% to +5.3%) | +1.0% (-0.0% to +2.2%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 291 | 58 (38) | 43% | 48% | -1.8% (-28.6% to +26.9%) | 212 (83) | +8.1% (+5.9% to +10.8%) | -1.4% (-2.7% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 174 | 0 (0) | – | – | – (–) | 112 (41) | +8.3% (+6.2% to +10.8%) | -0.1% (-2.0% to +2.5%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 105 | 0 (0) | – | – | – (–) | 77 (36) | +5.2% (+4.3% to +6.2%) | -1.9% (-2.5% to -1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 53 | 0 (0) | – | – | – (–) | 40 (25) | -5.9% (-6.6% to -5.2%) | -1.0% (-1.6% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 14 | 0 (0) | – | – | – (–) | 13 (13) | -2.1% (-3.3% to -1.1%) | +3.5% (+2.5% to +4.5%) | hypothesis |
| lane = value, side = yes | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 334 | 0 (0) | – | – | – (–) | 228 (44) | +6.5% (+5.3% to +8.0%) | -1.2% (-2.4% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 387 | 0 (0) | – | – | – (–) | 268 (44) | +4.6% (+3.5% to +6.0%) | -1.1% (-2.1% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 27 | 0 (0) | – | – | – (–) | 21 (17) | -3.8% (-4.6% to -3.0%) | -0.5% (-1.3% to +0.2%) | hypothesis |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 19 | 0 (0) | – | – | – (–) | 18 (14) | +17.1% (-2.3% to +36.6%) | +3.0% (+2.2% to +3.7%) | hypothesis |
| sport = soccer, stat/market = moneyline | 14 | 0 (0) | – | – | – (–) | 13 (13) | -2.1% (-3.3% to -1.1%) | +3.5% (+2.5% to +4.5%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
