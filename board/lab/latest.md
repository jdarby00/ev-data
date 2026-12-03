# Research lab report

Built 2026-12-03T19:36:13Z UTC from 16043 logged code candidates (14664 settled, 5334 with a close, 240 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 12039, ROI -4.9%; CLV n 2622 over 221 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 491, ROI -9.5%; CLV n 707 over 203 games, +3.5%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2134, ROI -0.1%; CLV n 2005 over 186 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 14664, ROI -4.4%; CLV n 5056 over 187 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 264 over 43 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5085, ROI -5.4%; CLV n 2230 over 221 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 168, ROI +7.1%; CLV n 159 over 104 games, -2.2%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2457, ROI -2.5%; CLV n 2550 over 230 games, -0.4%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 6954, ROI -4.6%; CLV n 395 over 151 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 155, ROI -13.5%; CLV n 185 over 123 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1698, ROI -1.9%; CLV n 911 over 183 games, -5.3%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2294, ROI -8.0%; CLV n 1602 over 186 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2716, ROI -3.7%; CLV n 658 over 176 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2201, ROI -3.2%; CLV n 931 over 181 games, -4.5%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 245, ROI +9.4%; CLV n 245 over 120 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 67, ROI +15.8%; CLV n 67 over 43 games, -5.5%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1763, ROI -3.4%; CLV n 360 over 148 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1023, ROI -8.3%; CLV n 87 over 59 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1113, ROI -4.3%; CLV n 11 over 11 games, -16.9%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1389, ROI -5.6%; CLV n 29 over 21 games, -20.8%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -11.1%; CLV n 105 over 70 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3031, ROI -0.3%; CLV n 2889 over 203 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 11478, ROI -5.3%; CLV n 2046 over 199 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 64, ROI -16.8%; CLV n 80 over 53 games, -3.7%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 12777, ROI -4.2%; CLV n 3269 over 207 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1887, ROI -5.9%; CLV n 2065 over 231 games, -2.0%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 8902, ROI -4.9%; CLV n 1004 over 213 games, -9.6%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1379, ROI -3.5%; CLV n 1245 over 182 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1176, ROI -1.1%; CLV n 1397 over 229 games, +1.3%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3207, ROI -4.5%; CLV n 1688 over 188 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 7360, ROI -5.1%; CLV n 2525 over 213 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1579, ROI -3.0%; CLV n 1446 over 186 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 63, ROI -1.1%; CLV n 83 over 66 games, +4.0%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 110 over 40 games, +8.4%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 75 over 35 games, +5.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4629, ROI -4.7%; CLV n 98 over 68 games, -7.4%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 12027, ROI -5.0%; CLV n 2610 over 221 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 437, ROI -9.9%; CLV n 503 over 188 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2143, ROI +0.1%; CLV n 2014 over 186 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 57, ROI -4.0%; CLV n 207 over 81 games, +8.2%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1800, ROI -6.5%; CLV n 964 over 162 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 8221, ROI -3.7%; CLV n 2320 over 195 games, -5.5%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4643, ROI -4.7%; CLV n 2050 over 229 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 4739, ROI -6.9%; CLV n 2013 over 237 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 9925, ROI -3.2%; CLV n 3321 over 187 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 13576, ROI -5.1%; CLV n 4308 over 240 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1088, ROI +4.4%; CLV n 1026 over 112 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 491, ROI -9.5%; CLV n 478 over 158 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2134, ROI -0.1%; CLV n 2005 over 186 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 12039, ROI -4.9%; CLV n 2573 over 187 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 224 over 43 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 40 over 25 games, -5.9%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 91, ROI -11.1%; CLV n 105 over 70 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 232, ROI -11.9%; CLV n 222 over 117 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 259, ROI -7.4%; CLV n 271 over 128 games, +2.3%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1691, ROI +1.8%; CLV n 1569 over 181 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 443, ROI -7.2%; CLV n 436 over 138 games, -1.5%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1108, ROI -1.1%; CLV n 1098 over 197 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 64, ROI -16.8%; CLV n 80 over 53 games, -3.7%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 10776, ROI -5.2%; CLV n 1339 over 185 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1698, ROI -1.9%; CLV n 911 over 183 games, -5.3%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2294, ROI -8.0%; CLV n 1602 over 186 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2716, ROI -3.7%; CLV n 658 over 176 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2201, ROI -3.2%; CLV n 931 over 181 games, -4.5%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 245, ROI +9.4%; CLV n 245 over 120 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 155, ROI -13.5%; CLV n 155 over 97 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 67, ROI +15.8%; CLV n 67 over 43 games, -5.5%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1763, ROI -3.4%; CLV n 360 over 148 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1023, ROI -8.3%; CLV n 87 over 59 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1113, ROI -4.3%; CLV n 11 over 11 games, -16.9%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1389, ROI -5.6%; CLV n 29 over 21 games, -20.8%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 16043 | 14664 (189) | 64% | 64% | -4.4% (-5.8% to -3.0%) | 5334 (240) | -4.6% (-4.9% to -4.3%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 15645 | 14664 (189) | 64% | 64% | -4.4% (-5.8% to -3.0%) | 5056 (187) | -5.1% (-5.4% to -4.9%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 14898 | 13576 (188) | 65% | 65% | -5.1% (-6.6% to -3.6%) | 4308 (240) | -5.1% (-5.4% to -4.7%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 13688 | 12777 (189) | 66% | 66% | -4.2% (-5.7% to -2.6%) | 3269 (207) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 12969 | 12039 (189) | 68% | 67% | -4.9% (-6.5% to -3.4%) | 2622 (221) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 12906 | 12039 (189) | 68% | 67% | -4.9% (-6.5% to -3.4%) | 2573 (187) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 12957 | 12027 (189) | 68% | 67% | -5.0% (-6.6% to -3.4%) | 2610 (221) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 12295 | 11478 (188) | 67% | 66% | -5.3% (-7.2% to -3.5%) | 2046 (199) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 11549 | 10776 (182) | 68% | 68% | -5.2% (-6.9% to -3.5%) | 1339 (185) | -11.4% (-11.8% to -11.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 10513 | 9925 (189) | 65% | 64% | -3.2% (-4.9% to -1.5%) | 3321 (187) | -5.0% (-5.3% to -4.7%) | -0.0% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 9636 | 8902 (185) | 70% | 69% | -4.9% (-6.7% to -3.2%) | 1004 (213) | -9.6% (-9.9% to -9.2%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 9203 | 8221 (162) | 66% | 65% | -3.7% (-5.4% to -2.0%) | 2320 (195) | -5.5% (-5.9% to -5.0%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 7930 | 7360 (189) | 64% | 64% | -5.1% (-7.0% to -3.4%) | 2525 (213) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 7461 | 6954 (176) | 71% | 71% | -4.6% (-6.3% to -2.9%) | 395 (151) | -9.4% (-10.1% to -8.8%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5511 | 5085 (189) | 62% | 62% | -5.4% (-7.4% to -3.3%) | 2230 (221) | -8.6% (-9.0% to -8.3%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 5530 | 4739 (185) | 63% | 65% | -6.9% (-9.4% to -4.4%) | 2013 (237) | -3.9% (-4.5% to -3.4%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 4970 | 4643 (188) | 62% | 63% | -4.7% (-6.9% to -2.5%) | 2050 (229) | -4.1% (-4.5% to -3.8%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 4985 | 4629 (162) | 74% | 73% | -4.7% (-6.3% to -2.9%) | 98 (68) | -7.4% (-9.0% to -6.1%) | -0.3% (-0.9% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3405 | 3207 (189) | 62% | 61% | -4.5% (-6.7% to -2.2%) | 1688 (188) | -8.1% (-8.4% to -7.8%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3233 | 3031 (188) | 55% | 55% | -0.3% (-3.9% to +3.3%) | 2889 (203) | -3.4% (-3.7% to -3.2%) | -0.0% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2876 | 2716 (188) | 64% | 64% | -3.7% (-6.1% to -1.3%) | 658 (176) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2876 | 2716 (188) | 64% | 64% | -3.7% (-6.1% to -1.3%) | 658 (176) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2896 | 2457 (188) | 47% | 49% | -2.5% (-6.6% to +1.7%) | 2550 (230) | -0.4% (-0.7% to -0.1%) | +0.1% (-0.1% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2455 | 2294 (189) | 60% | 62% | -8.0% (-10.5% to -5.5%) | 1602 (186) | -5.7% (-5.9% to -5.5%) | -0.4% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2455 | 2294 (189) | 60% | 62% | -8.0% (-10.5% to -5.5%) | 1602 (186) | -5.7% (-5.9% to -5.5%) | -0.4% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2318 | 2201 (186) | 62% | 61% | -3.2% (-5.9% to -0.4%) | 931 (181) | -4.5% (-5.0% to -4.1%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2318 | 2201 (186) | 62% | 61% | -3.2% (-5.9% to -0.4%) | 931 (181) | -4.5% (-5.0% to -4.1%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2232 | 2143 (188) | 50% | 50% | +0.1% (-4.8% to +5.1%) | 2014 (186) | -1.8% (-2.1% to -1.6%) | +0.5% (+0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2223 | 2134 (188) | 50% | 50% | -0.1% (-4.9% to +5.0%) | 2005 (186) | -1.8% (-2.0% to -1.6%) | +0.5% (+0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2223 | 2134 (188) | 50% | 50% | -0.1% (-4.9% to +5.0%) | 2005 (186) | -1.8% (-2.0% to -1.6%) | +0.5% (+0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2355 | 1887 (189) | 51% | 53% | -5.9% (-9.9% to -2.0%) | 2065 (231) | -2.0% (-2.3% to -1.7%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1870 | 1800 (156) | 59% | 61% | -6.5% (-9.8% to -3.1%) | 964 (162) | -3.4% (-3.8% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1889 | 1763 (183) | 65% | 65% | -3.4% (-5.9% to -0.9%) | 360 (148) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1889 | 1763 (183) | 65% | 65% | -3.4% (-5.9% to -0.9%) | 360 (148) | -4.4% (-4.9% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1820 | 1698 (188) | 62% | 61% | -1.9% (-5.1% to +1.5%) | 911 (183) | -5.3% (-5.7% to -4.9%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1820 | 1698 (188) | 62% | 61% | -1.9% (-5.1% to +1.5%) | 911 (183) | -5.3% (-5.7% to -4.9%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1763 | 1691 (183) | 51% | 51% | +1.8% (-3.8% to +7.1%) | 1569 (181) | -1.9% (-2.2% to -1.7%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1652 | 1579 (182) | 50% | 53% | -3.0% (-8.2% to +2.4%) | 1446 (186) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1484 | 1389 (161) | 68% | 68% | -5.6% (-8.5% to -2.7%) | 29 (21) | -20.8% (-22.5% to -18.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pr | 1484 | 1389 (161) | 68% | 68% | -5.6% (-8.5% to -2.7%) | 29 (21) | -20.8% (-22.5% to -18.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = -129 to +100 | 1443 | 1379 (182) | 50% | 53% | -3.5% (-8.8% to +2.1%) | 1245 (182) | -2.4% (-2.6% to -2.1%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1559 | 1176 (187) | 45% | 46% | -1.1% (-6.6% to +4.5%) | 1397 (229) | +1.3% (+0.9% to +1.8%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1192 | 1113 (162) | 70% | 68% | -4.3% (-7.7% to -1.2%) | 11 (11) | -16.9% (-20.4% to -12.8%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1192 | 1113 (162) | 70% | 68% | -4.3% (-7.7% to -1.2%) | 11 (11) | -16.9% (-20.4% to -12.8%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1221 | 1108 (188) | 65% | 62% | -1.1% (-5.4% to +3.2%) | 1098 (197) | -6.6% (-6.9% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1145 | 1088 (114) | 56% | 53% | +4.4% (-0.6% to +9.2%) | 1026 (112) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1098 | 1023 (169) | 66% | 68% | -8.3% (-12.2% to -4.2%) | 87 (59) | -8.5% (-10.8% to -6.2%) | -2.4% (-3.5% to -1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1098 | 1023 (169) | 66% | 68% | -8.3% (-12.2% to -4.2%) | 87 (59) | -8.5% (-10.8% to -6.2%) | -2.4% (-3.5% to -1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1049 | 983 (185) | 45% | 46% | -0.1% (-5.9% to +5.9%) | 994 (193) | -0.1% (-0.4% to +0.2%) | +0.4% (+0.1% to +0.7%) | hypothesis (range includes zero) |
| lane = value | 851 | 491 (162) | 42% | 48% | -9.5% (-17.7% to -1.1%) | 707 (203) | +3.5% (+2.7% to +4.5%) | -1.3% (-1.8% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 516 | 491 (162) | 42% | 48% | -9.5% (-17.7% to -1.1%) | 478 (158) | +1.4% (+1.0% to +1.9%) | -1.4% (-1.8% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 460 | 443 (138) | 45% | 49% | -7.2% (-18.1% to +2.7%) | 436 (138) | -1.5% (-1.8% to -1.1%) | +0.3% (-0.0% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 568 | 437 (157) | 42% | 48% | -9.9% (-18.3% to -1.3%) | 503 (188) | +1.6% (+1.1% to +2.0%) | -1.3% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 286 | 259 (122) | 41% | 46% | -7.4% (-19.7% to +5.4%) | 271 (128) | +2.3% (+1.6% to +3.0%) | -1.8% (-2.4% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 268 | 245 (120) | 72% | 63% | +9.4% (+1.3% to +17.6%) | 245 (120) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 268 | 245 (120) | 72% | 63% | +9.4% (+1.3% to +17.6%) | 245 (120) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 249 | 232 (114) | 42% | 50% | -11.9% (-24.0% to +0.2%) | 222 (117) | +1.8% (+0.3% to +3.9%) | -1.0% (-1.7% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 175 | 168 (106) | 60% | 57% | +7.1% (-4.2% to +18.5%) | 159 (104) | -2.2% (-2.9% to -1.5%) | -0.7% (-1.3% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 162 | 155 (97) | 60% | 68% | -13.5% (-26.1% to -1.2%) | 155 (97) | -3.9% (-4.7% to -3.2%) | -0.5% (-1.3% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 199 | 155 (97) | 60% | 68% | -13.5% (-26.1% to -1.2%) | 185 (123) | -3.8% (-4.4% to -3.2%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 108 | 91 (58) | 62% | 67% | -11.1% (-27.9% to +4.6%) | 105 (70) | -3.9% (-4.6% to -3.2%) | -0.5% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 108 | 91 (58) | 62% | 67% | -11.1% (-27.9% to +4.6%) | 105 (70) | -3.9% (-4.6% to -3.2%) | -0.5% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 83 | 67 (43) | 76% | 62% | +15.8% (-0.1% to +29.8%) | 67 (43) | -5.5% (-6.1% to -4.9%) | -0.8% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 83 | 67 (43) | 76% | 62% | +15.8% (-0.1% to +29.8%) | 67 (43) | -5.5% (-6.1% to -4.9%) | -0.8% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 91 | 64 (39) | 58% | 68% | -16.8% (-36.8% to +3.1%) | 80 (53) | -3.7% (-4.6% to -2.7%) | -0.2% (-1.2% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 91 | 64 (39) | 58% | 68% | -16.8% (-36.8% to +3.1%) | 80 (53) | -3.7% (-4.6% to -2.7%) | -0.2% (-1.2% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 94 | 63 (49) | 37% | 38% | -1.1% (-29.8% to +29.4%) | 83 (66) | +4.0% (+2.9% to +5.3%) | +1.0% (-0.1% to +2.2%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 286 | 57 (37) | 42% | 48% | -4.0% (-32.6% to +25.0%) | 207 (81) | +8.2% (+5.9% to +10.9%) | -1.4% (-2.7% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 172 | 0 (0) | – | – | – (–) | 110 (40) | +8.4% (+6.3% to +11.0%) | +0.1% (-1.9% to +2.7%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 103 | 0 (0) | – | – | – (–) | 75 (35) | +5.3% (+4.3% to +6.2%) | -1.9% (-2.5% to -1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 53 | 0 (0) | – | – | – (–) | 40 (25) | -5.9% (-6.6% to -5.2%) | -1.0% (-1.6% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 10 | 0 (0) | – | – | – (–) | 9 (9) | -1.9% (9 games) | +3.6% (9 games) | hypothesis |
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
| sport = soccer | 15 | 0 (0) | – | – | – (–) | 14 (10) | +22.7% (-2.3% to +44.4%) | +2.9% (+1.8% to +3.8%) | hypothesis |
| sport = soccer, stat/market = moneyline | 10 | 0 (0) | – | – | – (–) | 9 (9) | -1.9% (9 games) | +3.6% (9 games) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
