# Research lab report

Built 2026-12-11T19:36:39Z UTC from 18848 logged code candidates (17556 settled, 6294 with a close, 294 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 14519, ROI -4.9%; CLV n 3109 over 271 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 554, ROI -9.1%; CLV n 855 over 247 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2483, ROI +0.8%; CLV n 2330 over 219 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 17556, ROI -4.2%; CLV n 5906 over 220 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 368 over 58 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6091, ROI -4.7%; CLV n 2635 over 271 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 195, ROI +6.9%; CLV n 185 over 121 games, -2.3%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2842, ROI -1.5%; CLV n 2997 over 278 games, -0.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 8428, ROI -5.0%; CLV n 477 over 180 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI -11.9%; CLV n 231 over 157 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2032, ROI -2.6%; CLV n 1069 over 215 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2720, ROI -7.0%; CLV n 1891 over 219 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3226, ROI -3.4%; CLV n 747 over 203 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2661, ROI -2.5%; CLV n 1073 over 214 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 293, ROI +9.8%; CLV n 293 over 143 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2124, ROI -3.3%; CLV n 430 over 174 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1238, ROI -6.4%; CLV n 93 over 65 games, -8.2%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1339, ROI -5.9%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1656, ROI -6.2%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 103, ROI -13.3%; CLV n 126 over 86 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3559, ROI +1.5%; CLV n 3398 over 241 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13814, ROI -5.5%; CLV n 2370 over 238 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 80, ROI -10.1%; CLV n 105 over 71 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 15385, ROI -4.2%; CLV n 3860 over 252 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2171, ROI -4.4%; CLV n 2434 over 279 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 10779, ROI -5.1%; CLV n 1214 over 262 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1608, ROI -1.0%; CLV n 1450 over 214 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1349, ROI -2.1%; CLV n 1655 over 276 games, +1.5%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3820, ROI -3.6%; CLV n 1975 over 221 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 8841, ROI -4.8%; CLV n 2988 over 255 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1828, ROI -0.6%; CLV n 1671 over 219 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -9.7%; CLV n 106 over 84 games, +4.1%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 156 over 54 games, +8.1%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 101 over 48 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5628, ROI -4.9%; CLV n 122 over 87 games, -6.9%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 14508, ROI -4.9%; CLV n 3098 over 271 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 492, ROI -9.3%; CLV n 577 over 226 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2491, ROI +1.0%; CLV n 2338 over 219 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 65, ROI -5.7%; CLV n 281 over 102 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2005, ROI -6.7%; CLV n 1044 over 186 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 10424, ROI -3.5%; CLV n 2971 over 243 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5127, ROI -4.5%; CLV n 2279 over 276 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5641, ROI -7.0%; CLV n 2388 over 291 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 11915, ROI -2.9%; CLV n 3906 over 220 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 16394, ROI -4.9%; CLV n 5197 over 294 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1162, ROI +5.3%; CLV n 1097 over 127 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 554, ROI -9.1%; CLV n 538 over 187 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2483, ROI +0.8%; CLV n 2330 over 219 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 14519, ROI -4.9%; CLV n 3038 over 220 games, -8.8%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 312 over 58 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 56 over 36 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 103, ROI -13.3%; CLV n 126 over 86 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 262, ROI -8.6%; CLV n 253 over 138 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 292, ROI -9.6%; CLV n 307 over 153 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1991, ROI +2.7%; CLV n 1847 over 212 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 492, ROI -6.9%; CLV n 483 over 158 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1306, ROI +1.5%; CLV n 1298 over 232 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 80, ROI -10.1%; CLV n 105 over 71 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13030, ROI -5.4%; CLV n 1580 over 220 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2032, ROI -2.6%; CLV n 1069 over 215 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2720, ROI -7.0%; CLV n 1891 over 219 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3226, ROI -3.4%; CLV n 747 over 203 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2661, ROI -2.5%; CLV n 1073 over 214 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 293, ROI +9.8%; CLV n 293 over 143 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI -11.9%; CLV n 183 over 115 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2124, ROI -3.3%; CLV n 430 over 174 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1238, ROI -6.4%; CLV n 93 over 65 games, -8.2%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 33 over 27 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1339, ROI -5.9%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1656, ROI -6.2%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 18848 | 17556 (222) | 64% | 64% | -4.2% (-5.4% to -2.9%) | 6294 (294) | -4.5% (-4.7% to -4.2%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 18339 | 17556 (222) | 64% | 64% | -4.2% (-5.4% to -2.9%) | 5906 (220) | -5.1% (-5.3% to -4.9%) | -0.1% (-0.2% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 17633 | 16394 (221) | 65% | 65% | -4.9% (-6.2% to -3.6%) | 5197 (294) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 16122 | 15385 (222) | 66% | 66% | -4.2% (-5.5% to -2.8%) | 3860 (252) | -6.2% (-6.4% to -5.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 15288 | 14519 (222) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 3109 (271) | -8.8% (-9.0% to -8.5%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 15203 | 14519 (222) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 3038 (220) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 15277 | 14508 (222) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 3098 (271) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 14472 | 13814 (221) | 67% | 67% | -5.5% (-7.1% to -3.9%) | 2370 (238) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 13642 | 13030 (215) | 68% | 68% | -5.4% (-7.0% to -3.8%) | 1580 (220) | -11.3% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 12389 | 11915 (222) | 65% | 64% | -2.9% (-4.3% to -1.4%) | 3906 (220) | -5.0% (-5.2% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 11390 | 10779 (218) | 70% | 69% | -5.1% (-6.6% to -3.6%) | 1214 (262) | -9.2% (-9.6% to -8.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 11303 | 10424 (194) | 66% | 65% | -3.5% (-5.0% to -2.1%) | 2971 (243) | -5.3% (-5.6% to -4.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 9309 | 8841 (222) | 64% | 64% | -4.8% (-6.5% to -3.2%) | 2988 (255) | -8.8% (-9.0% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 8827 | 8428 (209) | 71% | 71% | -5.0% (-6.4% to -3.4%) | 477 (180) | -9.2% (-9.8% to -8.6%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6464 | 6091 (222) | 63% | 62% | -4.7% (-6.6% to -2.9%) | 2635 (271) | -8.6% (-8.9% to -8.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6459 | 5641 (218) | 63% | 65% | -7.0% (-9.3% to -4.8%) | 2388 (291) | -3.6% (-4.1% to -3.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5925 | 5628 (195) | 73% | 73% | -4.9% (-6.5% to -3.4%) | 122 (87) | -6.9% (-8.2% to -5.8%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5466 | 5127 (221) | 63% | 63% | -4.5% (-6.6% to -2.5%) | 2279 (276) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3981 | 3820 (222) | 62% | 61% | -3.6% (-5.7% to -1.6%) | 1975 (221) | -8.1% (-8.4% to -7.8%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3734 | 3559 (221) | 56% | 55% | +1.5% (-1.8% to +4.7%) | 3398 (241) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3349 | 3226 (221) | 64% | 64% | -3.4% (-5.5% to -1.3%) | 747 (203) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3349 | 3226 (221) | 64% | 64% | -3.4% (-5.5% to -1.3%) | 747 (203) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3357 | 2842 (221) | 48% | 49% | -1.5% (-5.3% to +2.2%) | 2997 (278) | -0.3% (-0.6% to -0.0%) | +0.2% (-0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2843 | 2720 (222) | 61% | 62% | -7.0% (-9.3% to -4.7%) | 1891 (219) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2843 | 2720 (222) | 61% | 62% | -7.0% (-9.3% to -4.7%) | 1891 (219) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2756 | 2661 (219) | 63% | 62% | -2.5% (-5.0% to +0.0%) | 1073 (214) | -4.8% (-5.2% to -4.3%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2756 | 2661 (219) | 63% | 62% | -2.5% (-5.0% to +0.0%) | 1073 (214) | -4.8% (-5.2% to -4.3%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2569 | 2491 (221) | 50% | 50% | +1.0% (-3.3% to +5.4%) | 2338 (219) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2561 | 2483 (221) | 50% | 50% | +0.8% (-3.4% to +5.2%) | 2330 (219) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2561 | 2483 (221) | 50% | 50% | +0.8% (-3.4% to +5.2%) | 2330 (219) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2726 | 2171 (222) | 52% | 54% | -4.4% (-8.2% to -0.8%) | 2434 (279) | -1.8% (-2.2% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2223 | 2124 (216) | 65% | 65% | -3.3% (-5.7% to -0.9%) | 430 (174) | -4.2% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2223 | 2124 (216) | 65% | 65% | -3.3% (-5.7% to -0.9%) | 430 (174) | -4.2% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2136 | 2032 (221) | 62% | 61% | -2.6% (-5.6% to +0.5%) | 1069 (215) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2136 | 2032 (221) | 62% | 61% | -2.6% (-5.6% to +0.5%) | 1069 (215) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2079 | 2005 (180) | 59% | 61% | -6.7% (-9.8% to -3.5%) | 1044 (186) | -3.4% (-3.8% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2051 | 1991 (214) | 51% | 51% | +2.7% (-2.2% to +7.8%) | 1847 (212) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1893 | 1828 (215) | 52% | 53% | -0.6% (-5.5% to +4.4%) | 1671 (219) | -2.1% (-2.4% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1734 | 1656 (194) | 68% | 68% | -6.2% (-8.8% to -3.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1734 | 1656 (194) | 68% | 68% | -6.2% (-8.8% to -3.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1662 | 1608 (215) | 51% | 53% | -1.0% (-5.9% to +4.1%) | 1450 (214) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1815 | 1349 (219) | 44% | 46% | -2.1% (-7.4% to +3.1%) | 1655 (276) | +1.5% (+1.1% to +2.0%) | +0.2% (-0.0% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1405 | 1339 (195) | 68% | 68% | -5.9% (-8.9% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1405 | 1339 (195) | 68% | 68% | -5.9% (-8.9% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1402 | 1306 (221) | 67% | 62% | +1.5% (-2.4% to +5.5%) | 1298 (232) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1295 | 1238 (202) | 68% | 68% | -6.4% (-9.9% to -2.9%) | 93 (65) | -8.2% (-10.4% to -6.1%) | -2.5% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1295 | 1238 (202) | 68% | 68% | -6.4% (-9.9% to -2.9%) | 93 (65) | -8.2% (-10.4% to -6.1%) | -2.5% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1215 | 1162 (129) | 56% | 53% | +5.3% (+0.4% to +10.1%) | 1097 (127) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1198 | 1134 (217) | 45% | 46% | -1.1% (-6.6% to +4.1%) | 1147 (229) | +0.0% (-0.2% to +0.3%) | +0.6% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 999 | 554 (191) | 42% | 48% | -9.1% (-16.9% to -1.5%) | 855 (247) | +3.7% (+3.0% to +4.5%) | -1.3% (-1.8% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 575 | 554 (191) | 42% | 48% | -9.1% (-16.9% to -1.5%) | 538 (187) | +1.4% (+1.0% to +1.8%) | -1.5% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 3-6% | 639 | 492 (185) | 42% | 48% | -9.3% (-16.8% to -1.4%) | 577 (226) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 510 | 492 (159) | 45% | 49% | -6.9% (-16.7% to +2.5%) | 483 (158) | -1.4% (-1.7% to -0.9%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = stl | 313 | 293 (143) | 72% | 63% | +9.8% (+2.2% to +17.0%) | 293 (143) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 313 | 293 (143) | 72% | 63% | +9.8% (+2.2% to +17.0%) | 293 (143) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 320 | 292 (144) | 40% | 46% | -9.6% (-21.3% to +2.6%) | 307 (153) | +2.1% (+1.5% to +2.8%) | -1.9% (-2.4% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 281 | 262 (132) | 44% | 50% | -8.6% (-19.5% to +2.5%) | 253 (138) | +1.8% (+0.4% to +3.6%) | -1.0% (-1.6% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 200 | 195 (124) | 60% | 57% | +6.9% (-3.7% to +17.1%) | 185 (121) | -2.3% (-2.9% to -1.7%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 189 | 183 (115) | 61% | 68% | -11.9% (-23.6% to -0.9%) | 183 (115) | -3.9% (-4.5% to -3.3%) | -0.5% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 244 | 183 (115) | 61% | 68% | -11.9% (-23.6% to -0.9%) | 231 (157) | -3.8% (-4.3% to -3.3%) | -0.3% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 129 | 103 (66) | 60% | 68% | -13.3% (-28.5% to +1.9%) | 126 (86) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 129 | 103 (66) | 60% | 68% | -13.3% (-28.5% to +1.9%) | 126 (86) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 115 | 80 (49) | 62% | 68% | -10.1% (-29.4% to +7.0%) | 105 (71) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 115 | 80 (49) | 62% | 68% | -10.1% (-29.4% to +7.0%) | 105 (71) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 117 | 75 (60) | 33% | 38% | -9.7% (-36.0% to +16.8%) | 106 (84) | +4.1% (+3.2% to +5.1%) | +0.9% (-0.0% to +1.9%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 363 | 65 (43) | 42% | 48% | -5.7% (-31.2% to +20.3%) | 281 (102) | +7.8% (+6.0% to +9.8%) | -1.5% (-2.6% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 219 | 0 (0) | – | – | – (–) | 156 (54) | +8.1% (+6.4% to +10.1%) | -0.5% (-2.1% to +1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 129 | 0 (0) | – | – | – (–) | 101 (48) | +5.7% (+4.7% to +6.7%) | -1.6% (-2.4% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 69 | 0 (0) | – | – | – (–) | 56 (36) | -5.5% (-6.2% to -4.9%) | -0.7% (-1.2% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| lane = value, side = yes | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 419 | 0 (0) | – | – | – (–) | 312 (58) | +6.6% (+5.6% to +7.8%) | -1.2% (-2.1% to +0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 488 | 0 (0) | – | – | – (–) | 368 (58) | +4.7% (+3.8% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 39 | 0 (0) | – | – | – (–) | 33 (27) | -4.0% (-4.4% to -3.5%) | -0.5% (-1.0% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 19 | 0 (0) | – | – | – (–) | 14 (12) | -5.6% (-7.6% to -3.3%) | -1.8% (-3.7% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 21 | 0 (0) | – | – | – (–) | 20 (16) | +15.3% (-2.3% to +33.4%) | +3.1% (+2.4% to +3.8%) | hypothesis |
| sport = soccer, stat/market = moneyline | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 398 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 19 | 0 (0) | – | – | – (–) | 14 (12) | -5.6% (-7.6% to -3.3%) | -1.8% (-3.7% to +0.2%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
