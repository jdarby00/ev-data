# Research lab report

Built 2026-12-02T19:36:24Z UTC from 15558 logged code candidates (13824 settled, 5065 with a close, 228 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 11336, ROI -5.0%; CLV n 2486 over 209 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 461, ROI -10.9%; CLV n 677 over 194 games, +3.6%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2027, ROI -0.8%; CLV n 1902 over 175 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 13824, ROI -4.6%; CLV n 4788 over 176 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 264 over 43 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 4805, ROI -5.7%; CLV n 2114 over 209 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 162, ROI +5.5%; CLV n 153 over 101 games, -2.2%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2326, ROI -3.2%; CLV n 2423 over 219 games, -0.4%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 6531, ROI -4.4%; CLV n 375 over 142 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 143, ROI -13.3%; CLV n 172 over 115 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1610, ROI -2.6%; CLV n 865 over 172 games, -5.3%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2177, ROI -8.6%; CLV n 1523 over 175 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2562, ROI -3.4%; CLV n 630 over 167 games, -3.4%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2055, ROI -3.2%; CLV n 864 over 171 games, -4.5%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 234, ROI +10.1%; CLV n 234 over 114 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 66, ROI +15.1%; CLV n 66 over 42 games, -5.5%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1667, ROI -4.0%; CLV n 346 over 140 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 954, ROI -8.2%; CLV n 77 over 54 games, -9.2%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1048, ROI -4.6%; CLV n 11 over 11 games, -16.9%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1308, ROI -5.2%; CLV n 29 over 21 games, -20.8%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 86, ROI -11.2%; CLV n 99 over 66 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2876, ROI -1.2%; CLV n 2739 over 192 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 10805, ROI -5.3%; CLV n 1940 over 188 games, -7.4%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 57, ROI -16.4%; CLV n 73 over 49 games, -3.4%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 12029, ROI -4.3%; CLV n 3091 over 195 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1795, ROI -6.5%; CLV n 1974 over 220 games, -2.0%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 8366, ROI -4.8%; CLV n 952 over 201 games, -9.5%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1317, ROI -3.6%; CLV n 1189 over 173 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1102, ROI -2.7%; CLV n 1321 over 218 games, +1.4%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3039, ROI -5.0%; CLV n 1603 over 177 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 6955, ROI -5.2%; CLV n 2395 over 201 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1503, ROI -3.2%; CLV n 1377 over 176 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 61, ROI -2.1%; CLV n 81 over 64 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 110 over 40 games, +8.4%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 75 over 35 games, +5.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4331, ROI -4.7%; CLV n 92 over 64 games, -7.5%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 11325, ROI -5.0%; CLV n 2475 over 209 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 409, ROI -11.4%; CLV n 475 over 179 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2035, ROI -0.6%; CLV n 1910 over 175 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 55, ROI -4.5%; CLV n 205 over 79 games, +8.2%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1719, ROI -6.4%; CLV n 929 over 153 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 7841, ROI -3.8%; CLV n 2222 over 187 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4264, ROI -5.2%; CLV n 1914 over 217 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 4527, ROI -7.1%; CLV n 1923 over 226 games, -3.8%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 9297, ROI -3.4%; CLV n 3142 over 176 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 12795, ROI -5.3%; CLV n 4098 over 228 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1029, ROI +4.9%; CLV n 967 over 104 games, -2.5%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 461, ROI -10.9%; CLV n 448 over 149 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2027, ROI -0.8%; CLV n 1902 over 175 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 11336, ROI -5.0%; CLV n 2438 over 176 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 224 over 43 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 40 over 25 games, -5.9%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 86, ROI -11.2%; CLV n 99 over 66 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 214, ROI -14.3%; CLV n 205 over 109 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 247, ROI -8.0%; CLV n 258 over 121 games, +2.3%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1601, ROI +0.8%; CLV n 1483 over 170 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 426, ROI -6.5%; CLV n 419 over 128 games, -1.5%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1061, ROI -1.5%; CLV n 1051 over 186 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 57, ROI -16.4%; CLV n 73 over 49 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 10132, ROI -5.2%; CLV n 1263 over 174 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1610, ROI -2.6%; CLV n 865 over 172 games, -5.3%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2177, ROI -8.6%; CLV n 1523 over 175 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2562, ROI -3.4%; CLV n 630 over 167 games, -3.4%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2055, ROI -3.2%; CLV n 864 over 171 games, -4.5%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 234, ROI +10.1%; CLV n 234 over 114 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 143, ROI -13.3%; CLV n 143 over 90 games, -3.8%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 66, ROI +15.1%; CLV n 66 over 42 games, -5.5%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1667, ROI -4.0%; CLV n 346 over 140 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 954, ROI -8.2%; CLV n 77 over 54 games, -9.2%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1048, ROI -4.6%; CLV n 11 over 11 games, -16.9%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1308, ROI -5.2%; CLV n 29 over 21 games, -20.8%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 15558 | 13824 (178) | 64% | 64% | -4.6% (-6.0% to -3.2%) | 5065 (228) | -4.5% (-4.8% to -4.3%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 15160 | 13824 (178) | 64% | 64% | -4.6% (-6.0% to -3.2%) | 4788 (176) | -5.1% (-5.4% to -4.9%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 14465 | 12795 (177) | 65% | 65% | -5.3% (-6.9% to -3.7%) | 4098 (228) | -5.0% (-5.3% to -4.7%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 13271 | 12029 (178) | 66% | 66% | -4.3% (-5.9% to -2.7%) | 3091 (195) | -6.2% (-6.5% to -5.8%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 12579 | 11336 (178) | 68% | 67% | -5.0% (-6.6% to -3.4%) | 2486 (209) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 12516 | 11336 (178) | 68% | 67% | -5.0% (-6.6% to -3.4%) | 2438 (176) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 12567 | 11325 (178) | 68% | 67% | -5.0% (-6.6% to -3.5%) | 2475 (209) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 11924 | 10805 (177) | 67% | 66% | -5.3% (-7.2% to -3.5%) | 1940 (188) | -7.4% (-7.9% to -7.0%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 11202 | 10132 (171) | 68% | 68% | -5.2% (-7.1% to -3.5%) | 1263 (174) | -11.4% (-11.8% to -11.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 10175 | 9297 (178) | 65% | 64% | -3.4% (-5.1% to -1.6%) | 3142 (176) | -5.0% (-5.2% to -4.7%) | -0.0% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 9347 | 8366 (174) | 70% | 69% | -4.8% (-6.5% to -3.0%) | 952 (201) | -9.5% (-9.9% to -9.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 8972 | 7841 (154) | 66% | 65% | -3.8% (-5.6% to -2.1%) | 2222 (187) | -5.4% (-5.9% to -4.9%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 7702 | 6955 (178) | 64% | 64% | -5.2% (-7.1% to -3.4%) | 2395 (201) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 7238 | 6531 (165) | 72% | 71% | -4.4% (-6.2% to -2.6%) | 375 (142) | -9.5% (-10.1% to -8.8%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5344 | 4805 (178) | 62% | 62% | -5.7% (-7.8% to -3.6%) | 2114 (209) | -8.6% (-8.9% to -8.2%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 5383 | 4527 (175) | 63% | 65% | -7.1% (-9.5% to -4.5%) | 1923 (226) | -3.8% (-4.4% to -3.2%) | -0.5% (-0.8% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 4823 | 4331 (151) | 74% | 73% | -4.7% (-6.4% to -2.9%) | 92 (64) | -7.5% (-9.1% to -6.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 4797 | 4264 (177) | 62% | 63% | -5.2% (-7.6% to -2.9%) | 1914 (217) | -4.1% (-4.5% to -3.7%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3303 | 3039 (178) | 62% | 61% | -5.0% (-7.2% to -2.8%) | 1603 (177) | -8.1% (-8.4% to -7.8%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3123 | 2876 (177) | 55% | 55% | -1.2% (-4.8% to +2.5%) | 2739 (192) | -3.4% (-3.7% to -3.1%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2787 | 2562 (177) | 64% | 64% | -3.4% (-5.9% to -1.0%) | 630 (167) | -3.4% (-3.8% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2787 | 2562 (177) | 64% | 64% | -3.4% (-5.9% to -1.0%) | 630 (167) | -3.4% (-3.8% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2808 | 2326 (177) | 47% | 49% | -3.2% (-7.5% to +1.1%) | 2423 (219) | -0.4% (-0.7% to -0.1%) | +0.1% (-0.1% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2372 | 2177 (178) | 60% | 62% | -8.6% (-11.1% to -6.1%) | 1523 (175) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2372 | 2177 (178) | 60% | 62% | -8.6% (-11.1% to -6.1%) | 1523 (175) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2250 | 2055 (175) | 62% | 61% | -3.2% (-6.3% to -0.3%) | 864 (171) | -4.5% (-5.0% to -4.0%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2250 | 2055 (175) | 62% | 61% | -3.2% (-6.3% to -0.3%) | 864 (171) | -4.5% (-5.0% to -4.0%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2159 | 2035 (177) | 50% | 50% | -0.6% (-5.5% to +4.7%) | 1910 (175) | -1.8% (-2.1% to -1.6%) | +0.5% (+0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2150 | 2027 (177) | 49% | 50% | -0.8% (-6.0% to +4.5%) | 1902 (175) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2150 | 2027 (177) | 49% | 50% | -0.8% (-6.0% to +4.5%) | 1902 (175) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2287 | 1795 (178) | 51% | 53% | -6.5% (-10.7% to -2.5%) | 1974 (220) | -2.0% (-2.3% to -1.6%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1789 | 1719 (147) | 59% | 61% | -6.4% (-9.8% to -2.9%) | 929 (153) | -3.4% (-3.7% to -3.0%) | -0.4% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1829 | 1667 (172) | 65% | 65% | -4.0% (-6.7% to -1.2%) | 346 (140) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1829 | 1667 (172) | 65% | 65% | -4.0% (-6.7% to -1.2%) | 346 (140) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1762 | 1610 (177) | 62% | 61% | -2.6% (-6.0% to +0.9%) | 865 (172) | -5.3% (-5.7% to -4.9%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1762 | 1610 (177) | 62% | 61% | -2.6% (-6.0% to +0.9%) | 865 (172) | -5.3% (-5.7% to -4.9%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1703 | 1601 (172) | 50% | 51% | +0.8% (-5.0% to +6.3%) | 1483 (170) | -1.9% (-2.2% to -1.7%) | +0.6% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1602 | 1503 (172) | 50% | 53% | -3.2% (-8.6% to +2.2%) | 1377 (176) | -2.1% (-2.4% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1398 | 1317 (172) | 50% | 53% | -3.6% (-9.1% to +2.2%) | 1189 (173) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.3% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1441 | 1308 (150) | 68% | 68% | -5.2% (-8.2% to -2.2%) | 29 (21) | -20.8% (-22.5% to -18.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pr | 1441 | 1308 (150) | 68% | 68% | -5.2% (-8.2% to -2.2%) | 29 (21) | -20.8% (-22.5% to -18.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1510 | 1102 (176) | 44% | 46% | -2.7% (-8.3% to +2.9%) | 1321 (218) | +1.4% (+1.0% to +1.9%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1182 | 1061 (177) | 65% | 62% | -1.5% (-6.0% to +3.1%) | 1051 (186) | -6.6% (-6.9% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1160 | 1048 (151) | 69% | 69% | -4.6% (-8.0% to -1.4%) | 11 (11) | -16.9% (-20.4% to -12.8%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1160 | 1048 (151) | 69% | 69% | -4.6% (-8.0% to -1.4%) | 11 (11) | -16.9% (-20.4% to -12.8%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| status change = yes | 1093 | 1029 (106) | 56% | 53% | +4.9% (-0.4% to +10.1%) | 967 (104) | -2.5% (-2.8% to -2.2%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1059 | 954 (158) | 66% | 68% | -8.2% (-12.5% to -4.0%) | 77 (54) | -9.2% (-11.6% to -6.7%) | -2.2% (-3.5% to -1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1059 | 954 (158) | 66% | 68% | -8.2% (-12.5% to -4.0%) | 77 (54) | -9.2% (-11.6% to -6.7%) | -2.2% (-3.5% to -1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1004 | 924 (174) | 44% | 46% | -1.8% (-7.4% to +4.3%) | 932 (182) | -0.1% (-0.4% to +0.2%) | +0.4% (+0.1% to +0.7%) | hypothesis (range includes zero) |
| lane = value | 829 | 461 (152) | 41% | 48% | -10.9% (-19.4% to -2.1%) | 677 (194) | +3.6% (+2.8% to +4.6%) | -1.3% (-1.8% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 494 | 461 (152) | 41% | 48% | -10.9% (-19.4% to -2.1%) | 448 (149) | +1.4% (+1.0% to +1.9%) | -1.4% (-1.8% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 447 | 426 (128) | 46% | 49% | -6.5% (-17.1% to +4.1%) | 419 (128) | -1.5% (-1.9% to -1.1%) | +0.3% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 546 | 409 (147) | 41% | 48% | -11.4% (-20.1% to -2.4%) | 475 (179) | +1.6% (+1.1% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 275 | 247 (115) | 40% | 46% | -8.0% (-21.4% to +5.8%) | 258 (121) | +2.3% (+1.7% to +3.1%) | -1.8% (-2.4% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 263 | 234 (114) | 72% | 63% | +10.1% (+1.7% to +18.6%) | 234 (114) | -5.6% (-6.0% to -5.2%) | -0.5% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 263 | 234 (114) | 72% | 63% | +10.1% (+1.7% to +18.6%) | 234 (114) | -5.6% (-6.0% to -5.2%) | -0.5% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 238 | 214 (104) | 41% | 50% | -14.3% (-26.8% to -1.4%) | 205 (109) | +1.8% (+0.2% to +4.1%) | -1.0% (-1.7% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 168 | 162 (103) | 59% | 57% | +5.5% (-6.2% to +17.5%) | 153 (101) | -2.2% (-2.9% to -1.5%) | -0.7% (-1.3% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 158 | 143 (90) | 60% | 68% | -13.3% (-26.3% to -0.9%) | 143 (90) | -3.8% (-4.5% to -3.1%) | -0.4% (-1.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 195 | 143 (90) | 60% | 68% | -13.3% (-26.3% to -0.9%) | 172 (115) | -3.7% (-4.3% to -3.1%) | -0.2% (-0.8% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 106 | 86 (55) | 62% | 68% | -11.2% (-27.8% to +4.6%) | 99 (66) | -4.0% (-4.6% to -3.3%) | -0.5% (-1.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 106 | 86 (55) | 62% | 68% | -11.2% (-27.8% to +4.6%) | 99 (66) | -4.0% (-4.6% to -3.3%) | -0.5% (-1.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 79 | 66 (42) | 76% | 62% | +15.1% (-0.3% to +28.9%) | 66 (42) | -5.5% (-6.1% to -4.9%) | -0.8% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 79 | 66 (42) | 76% | 62% | +15.1% (-0.3% to +28.9%) | 66 (42) | -5.5% (-6.1% to -4.9%) | -0.8% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 94 | 61 (47) | 36% | 38% | -2.1% (-30.8% to +28.4%) | 81 (64) | +4.2% (+3.0% to +5.5%) | +1.0% (-0.1% to +2.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = away | 89 | 57 (35) | 58% | 68% | -16.4% (-37.1% to +5.0%) | 73 (49) | -3.4% (-4.3% to -2.3%) | +0.2% (-0.8% to +1.3%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 89 | 57 (35) | 58% | 68% | -16.4% (-37.1% to +5.0%) | 73 (49) | -3.4% (-4.3% to -2.3%) | +0.2% (-0.8% to +1.3%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 6%+ | 286 | 55 (35) | 42% | 48% | -4.5% (-33.0% to +25.6%) | 205 (79) | +8.2% (+6.0% to +11.2%) | -1.4% (-2.7% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 172 | 0 (0) | – | – | – (–) | 110 (40) | +8.4% (+6.3% to +11.0%) | +0.1% (-1.9% to +2.7%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 103 | 0 (0) | – | – | – (–) | 75 (35) | +5.3% (+4.3% to +6.2%) | -1.9% (-2.5% to -1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 53 | 0 (0) | – | – | – (–) | 40 (25) | -5.9% (-6.6% to -5.2%) | -1.0% (-1.6% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 10 | 0 (0) | – | – | – (–) | 8 (8) | -1.9% (8 games) | +3.8% (8 games) | hypothesis |
| lane = value, side = yes | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 330 | 0 (0) | – | – | – (–) | 224 (43) | +6.5% (+5.3% to +8.0%) | -1.1% (-2.3% to +0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 383 | 0 (0) | – | – | – (–) | 264 (43) | +4.6% (+3.5% to +6.0%) | -1.1% (-2.1% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 27 | 0 (0) | – | – | – (–) | 21 (17) | -3.8% (-4.6% to -3.0%) | -0.5% (-1.3% to +0.2%) | hypothesis |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 15 | 0 (0) | – | – | – (–) | 13 (9) | +24.6% (9 games) | +3.0% (9 games) | hypothesis |
| sport = soccer, stat/market = moneyline | 10 | 0 (0) | – | – | – (–) | 8 (8) | -1.9% (8 games) | +3.8% (8 games) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
