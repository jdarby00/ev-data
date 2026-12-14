# Research lab report

Built 2026-12-14T22:50:57Z UTC from 21007 logged code candidates (18613 settled, 6633 with a close, 328 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 15474, ROI -4.8%; CLV n 3266 over 296 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 569, ROI -7.8%; CLV n 951 over 274 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2570, ROI +0.7%; CLV n 2416 over 233 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 18613, ROI -4.1%; CLV n 6154 over 235 games, -5.2%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 447 over 71 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6456, ROI -4.7%; CLV n 2771 over 296 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 208, ROI +6.1%; CLV n 203 over 132 games, -2.0%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 9018, ROI -4.8%; CLV n 502 over 192 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 189, ROI -10.2%; CLV n 245 over 170 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2148, ROI -2.9%; CLV n 1113 over 230 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2860, ROI -6.7%; CLV n 1979 over 234 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3413, ROI -3.6%; CLV n 769 over 214 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2854, ROI -2.6%; CLV n 1136 over 228 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2253, ROI -3.1%; CLV n 446 over 182 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1316, ROI -5.7%; CLV n 98 over 69 games, -8.6%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1431, ROI -5.6%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1769, ROI -5.6%; CLV n 32 over 24 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 106, ROI -11.8%; CLV n 136 over 96 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3680, ROI +1.5%; CLV n 3542 over 267 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 14744, ROI -5.4%; CLV n 2496 over 258 games, -7.6%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 83, ROI -8.1%; CLV n 110 over 76 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 16432, ROI -4.1%; CLV n 4107 over 272 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2181, ROI -4.3%; CLV n 2526 over 296 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 11521, ROI -4.9%; CLV n 1284 over 286 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1665, ROI -0.7%; CLV n 1513 over 232 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1387, ROI -2.2%; CLV n 1763 over 308 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4040, ROI -3.8%; CLV n 2073 over 239 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 9408, ROI -4.7%; CLV n 3139 over 278 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1898, ROI -0.0%; CLV n 1752 over 240 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 78, ROI -13.1%; CLV n 117 over 93 games, +4.4%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 183 over 66 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 119 over 58 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6016, ROI -4.8%; CLV n 129 over 93 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 15463, ROI -4.8%; CLV n 3254 over 295 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 504, ROI -8.6%; CLV n 615 over 247 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2578, ROI +0.8%; CLV n 2425 over 234 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 339 over 120 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2171, ROI -5.8%; CLV n 1092 over 195 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 11168, ROI -3.6%; CLV n 3208 over 272 games, -5.0%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5274, ROI -4.4%; CLV n 2333 over 298 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5962, ROI -6.9%; CLV n 2544 over 325 games, -3.4%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 12651, ROI -2.8%; CLV n 4089 over 235 games, -5.1%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 17431, ROI -4.7%; CLV n 5516 over 328 games, -4.8%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1182, ROI +5.0%; CLV n 1117 over 133 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 569, ROI -7.8%; CLV n 553 over 197 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2570, ROI +0.7%; CLV n 2416 over 233 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 15474, ROI -4.8%; CLV n 3185 over 235 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 385 over 71 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 106, ROI -11.8%; CLV n 136 over 96 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 272, ROI -7.5%; CLV n 283 over 157 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 297, ROI -8.2%; CLV n 317 over 161 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2062, ROI +2.6%; CLV n 1917 over 226 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 508, ROI -7.3%; CLV n 499 over 165 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1346, ROI +1.5%; CLV n 1342 over 248 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 83, ROI -8.1%; CLV n 108 over 74 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13939, ROI -5.3%; CLV n 1680 over 235 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2148, ROI -2.9%; CLV n 1113 over 230 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2860, ROI -6.7%; CLV n 1979 over 234 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3413, ROI -3.6%; CLV n 769 over 214 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2854, ROI -2.6%; CLV n 1136 over 228 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 189, ROI -10.2%; CLV n 189 over 121 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2253, ROI -3.1%; CLV n 446 over 182 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1316, ROI -5.7%; CLV n 98 over 69 games, -8.6%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1431, ROI -5.6%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1769, ROI -5.6%; CLV n 32 over 24 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 21007 | 18613 (237) | 65% | 64% | -4.1% (-5.2% to -3.0%) | 6633 (328) | -4.4% (-4.7% to -4.2%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 20395 | 18613 (237) | 65% | 64% | -4.1% (-5.2% to -3.0%) | 6154 (235) | -5.2% (-5.4% to -5.0%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 19708 | 17431 (236) | 65% | 65% | -4.7% (-5.9% to -3.5%) | 5516 (328) | -4.8% (-5.1% to -4.5%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 18064 | 16432 (237) | 66% | 66% | -4.1% (-5.3% to -2.8%) | 4107 (272) | -6.2% (-6.4% to -5.9%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 17114 | 15474 (237) | 68% | 67% | -4.8% (-6.1% to -3.4%) | 3266 (296) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 17017 | 15474 (237) | 68% | 67% | -4.8% (-6.1% to -3.4%) | 3185 (235) | -8.9% (-9.1% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 17104 | 15463 (237) | 68% | 67% | -4.8% (-6.1% to -3.5%) | 3254 (295) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 16209 | 14744 (236) | 67% | 67% | -5.4% (-7.0% to -3.9%) | 2496 (258) | -7.6% (-8.0% to -7.2%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 15318 | 13939 (230) | 68% | 68% | -5.3% (-6.8% to -3.8%) | 1680 (235) | -11.3% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 13800 | 12651 (237) | 65% | 64% | -2.8% (-4.2% to -1.5%) | 4089 (235) | -5.1% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 12754 | 11521 (233) | 70% | 69% | -4.9% (-6.3% to -3.5%) | 1284 (286) | -9.2% (-9.6% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 12783 | 11168 (208) | 66% | 66% | -3.6% (-5.0% to -2.3%) | 3208 (272) | -5.0% (-5.4% to -4.6%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 10420 | 9408 (237) | 64% | 64% | -4.7% (-6.3% to -3.2%) | 3139 (278) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 9880 | 9018 (224) | 71% | 71% | -4.8% (-6.2% to -3.4%) | 502 (192) | -9.3% (-9.8% to -8.7%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 7241 | 6456 (237) | 63% | 62% | -4.7% (-6.5% to -2.9%) | 2771 (296) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6641 | 6016 (210) | 73% | 73% | -4.8% (-6.2% to -3.3%) | 129 (93) | -7.3% (-8.7% to -5.9%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7207 | 5962 (233) | 63% | 65% | -6.9% (-9.0% to -4.8%) | 2544 (325) | -3.4% (-3.8% to -2.9%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5950 | 5274 (235) | 63% | 63% | -4.4% (-6.3% to -2.3%) | 2333 (298) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4460 | 4040 (237) | 62% | 61% | -3.8% (-5.8% to -1.9%) | 2073 (239) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4065 | 3680 (236) | 57% | 55% | +1.5% (-1.8% to +4.8%) | 3542 (267) | -3.4% (-3.6% to -3.1%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3719 | 3413 (236) | 64% | 64% | -3.6% (-5.7% to -1.6%) | 769 (214) | -3.5% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3719 | 3413 (236) | 64% | 64% | -3.6% (-5.7% to -1.6%) | 769 (214) | -3.5% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3653 | 2931 (236) | 48% | 49% | -1.4% (-5.0% to +2.4%) | 3157 (309) | -0.1% (-0.4% to +0.2%) | +0.2% (-0.0% to +0.3%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 3133 | 2860 (237) | 61% | 62% | -6.7% (-9.0% to -4.6%) | 1979 (234) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3133 | 2860 (237) | 61% | 62% | -6.7% (-9.0% to -4.6%) | 1979 (234) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3119 | 2854 (234) | 63% | 62% | -2.6% (-5.0% to -0.2%) | 1136 (228) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3119 | 2854 (234) | 63% | 62% | -2.6% (-5.0% to -0.2%) | 1136 (228) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2780 | 2578 (235) | 50% | 50% | +0.8% (-3.3% to +5.3%) | 2425 (234) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2773 | 2570 (235) | 50% | 50% | +0.7% (-3.7% to +5.2%) | 2416 (233) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2773 | 2570 (235) | 50% | 50% | +0.7% (-3.7% to +5.2%) | 2416 (233) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2469 | 2253 (231) | 66% | 65% | -3.1% (-5.5% to -0.8%) | 446 (182) | -4.3% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2469 | 2253 (231) | 66% | 65% | -3.1% (-5.5% to -0.8%) | 446 (182) | -4.3% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2943 | 2181 (223) | 52% | 54% | -4.3% (-8.0% to -0.6%) | 2526 (296) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2171 (190) | 60% | 61% | -5.8% (-8.8% to -2.8%) | 1092 (195) | -3.5% (-3.9% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2358 | 2148 (236) | 62% | 61% | -2.9% (-5.7% to -0.0%) | 1113 (230) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2358 | 2148 (236) | 62% | 61% | -2.9% (-5.7% to -0.0%) | 1113 (230) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2217 | 2062 (228) | 51% | 51% | +2.6% (-2.1% to +7.2%) | 1917 (226) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2065 | 1898 (228) | 52% | 53% | -0.0% (-4.7% to +4.7%) | 1752 (240) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1934 | 1769 (209) | 68% | 68% | -5.6% (-8.1% to -3.0%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1934 | 1769 (209) | 68% | 68% | -5.6% (-8.1% to -3.0%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1804 | 1665 (228) | 52% | 53% | -0.7% (-5.5% to +4.4%) | 1513 (232) | -2.4% (-2.5% to -2.1%) | -0.0% (-0.3% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1573 | 1431 (210) | 69% | 68% | -5.6% (-8.5% to -2.7%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1573 | 1431 (210) | 69% | 68% | -5.6% (-8.5% to -2.7%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1989 | 1387 (234) | 44% | 46% | -2.2% (-7.4% to +2.7%) | 1763 (308) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1527 | 1346 (234) | 67% | 62% | +1.5% (-2.5% to +5.4%) | 1342 (248) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1450 | 1316 (217) | 68% | 68% | -5.7% (-9.2% to -2.2%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1450 | 1316 (217) | 68% | 68% | -5.7% (-9.2% to -2.2%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1299 | 1182 (135) | 56% | 53% | +5.0% (+0.3% to +9.7%) | 1117 (133) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1282 | 1163 (232) | 45% | 46% | -1.4% (-6.6% to +3.6%) | 1187 (252) | +0.0% (-0.2% to +0.3%) | +0.5% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1120 | 569 (201) | 43% | 48% | -7.8% (-15.3% to -0.0%) | 951 (274) | +3.9% (+3.2% to +4.7%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 605 | 569 (201) | 43% | 48% | -7.8% (-15.3% to -0.0%) | 553 (197) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 556 | 508 (166) | 45% | 49% | -7.3% (-16.8% to +2.0%) | 499 (165) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 692 | 504 (194) | 42% | 48% | -8.6% (-16.2% to -0.8%) | 615 (247) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 335 | 297 (147) | 41% | 46% | -8.2% (-19.5% to +4.2%) | 317 (161) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.8% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 335 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 335 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 321 | 272 (141) | 44% | 50% | -7.5% (-17.9% to +3.4%) | 283 (157) | +1.7% (+0.5% to +3.3%) | -2.2% (-4.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 233 | 208 (131) | 60% | 57% | +6.1% (-4.2% to +15.6%) | 203 (132) | -2.0% (-2.6% to -1.4%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 206 | 189 (121) | 62% | 68% | -10.2% (-21.5% to +0.9%) | 189 (121) | -3.9% (-4.5% to -3.3%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 270 | 189 (121) | 62% | 68% | -10.2% (-21.5% to +0.9%) | 245 (170) | -3.7% (-4.2% to -3.2%) | -0.2% (-0.6% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 147 | 106 (69) | 61% | 68% | -11.8% (-26.7% to +2.5%) | 136 (96) | -3.9% (-4.5% to -3.3%) | -0.3% (-0.9% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 147 | 106 (69) | 61% | 68% | -11.8% (-26.7% to +2.5%) | 136 (96) | -3.9% (-4.5% to -3.3%) | -0.3% (-0.9% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 99 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 99 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 122 | 83 (52) | 64% | 68% | -8.1% (-25.7% to +8.9%) | 108 (74) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 124 | 83 (52) | 64% | 68% | -8.1% (-25.7% to +8.9%) | 110 (76) | -3.5% (-4.2% to -2.7%) | -0.0% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 134 | 78 (63) | 32% | 38% | -13.1% (-37.5% to +12.0%) | 117 (93) | +4.4% (+3.5% to +5.3%) | +0.9% (+0.1% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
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
