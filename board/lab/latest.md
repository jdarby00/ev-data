# Research lab report

Built 2026-12-11T11:11:41Z UTC from 18848 logged code candidates (17556 settled, 6016 with a close, 280 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 14519, ROI -4.9%; CLV n 2970 over 257 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 554, ROI -9.1%; CLV n 828 over 234 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2483, ROI +0.8%; CLV n 2218 over 206 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 17556, ROI -4.2%; CLV n 5633 over 207 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 363 over 57 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6091, ROI -4.7%; CLV n 2517 over 257 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 195, ROI +6.9%; CLV n 177 over 115 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 8428, ROI -5.0%; CLV n 456 over 170 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI -11.9%; CLV n 219 over 148 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2032, ROI -2.6%; CLV n 1010 over 203 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2720, ROI -7.0%; CLV n 1809 over 206 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3226, ROI -3.4%; CLV n 723 over 193 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2661, ROI -2.5%; CLV n 1018 over 201 games, -4.7%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 293, ROI +9.8%; CLV n 279 over 134 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 81 over 51 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2124, ROI -3.3%; CLV n 409 over 165 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1238, ROI -6.4%; CLV n 89 over 61 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1339, ROI -5.9%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1656, ROI -6.2%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 103, ROI -13.3%; CLV n 122 over 83 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3559, ROI +1.5%; CLV n 3232 over 227 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13814, ROI -5.5%; CLV n 2272 over 224 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 80, ROI -10.1%; CLV n 97 over 65 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 15385, ROI -4.2%; CLV n 3671 over 239 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2171, ROI -4.4%; CLV n 2345 over 265 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 10779, ROI -5.1%; CLV n 1166 over 249 games, -9.3%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1608, ROI -1.0%; CLV n 1381 over 201 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1349, ROI -2.1%; CLV n 1588 over 262 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3820, ROI -3.6%; CLV n 1881 over 208 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 8841, ROI -4.8%; CLV n 2855 over 241 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1828, ROI -0.6%; CLV n 1594 over 205 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -9.7%; CLV n 102 over 81 games, +4.3%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 154 over 53 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 101 over 48 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5628, ROI -4.9%; CLV n 116 over 82 games, -6.9%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 14508, ROI -4.9%; CLV n 2958 over 257 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 492, ROI -9.3%; CLV n 554 over 213 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2491, ROI +1.0%; CLV n 2227 over 206 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 65, ROI -5.7%; CLV n 277 over 99 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2005, ROI -6.7%; CLV n 1027 over 180 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 10424, ROI -3.5%; CLV n 2760 over 230 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5127, ROI -4.5%; CLV n 2229 over 262 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5641, ROI -7.0%; CLV n 2310 over 277 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 11915, ROI -2.9%; CLV n 3706 over 207 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 16394, ROI -4.9%; CLV n 4940 over 280 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1162, ROI +5.3%; CLV n 1076 over 121 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 554, ROI -9.1%; CLV n 515 over 175 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2483, ROI +0.8%; CLV n 2218 over 206 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 14519, ROI -4.9%; CLV n 2900 over 207 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 308 over 57 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 55 over 35 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 103, ROI -13.3%; CLV n 122 over 83 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 262, ROI -8.6%; CLV n 245 over 132 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 292, ROI -9.6%; CLV n 290 over 143 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1991, ROI +2.7%; CLV n 1746 over 199 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 492, ROI -6.9%; CLV n 472 over 151 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1306, ROI +1.5%; CLV n 1241 over 219 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 80, ROI -10.1%; CLV n 97 over 65 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13030, ROI -5.4%; CLV n 1510 over 207 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2032, ROI -2.6%; CLV n 1010 over 203 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2720, ROI -7.0%; CLV n 1809 over 206 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3226, ROI -3.4%; CLV n 723 over 193 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2661, ROI -2.5%; CLV n 1018 over 201 games, -4.7%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 293, ROI +9.8%; CLV n 279 over 134 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI -11.9%; CLV n 172 over 107 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 81 over 51 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2124, ROI -3.3%; CLV n 409 over 165 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1238, ROI -6.4%; CLV n 89 over 61 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 32 over 26 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1339, ROI -5.9%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1656, ROI -6.2%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 18848 | 17556 (222) | 64% | 64% | -4.2% (-5.4% to -2.9%) | 6016 (280) | -4.5% (-4.8% to -4.2%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 18339 | 17556 (222) | 64% | 64% | -4.2% (-5.4% to -2.9%) | 5633 (207) | -5.1% (-5.3% to -5.0%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 17633 | 16394 (221) | 65% | 65% | -4.9% (-6.2% to -3.6%) | 4940 (280) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 16122 | 15385 (222) | 66% | 66% | -4.2% (-5.5% to -2.8%) | 3671 (239) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 15288 | 14519 (222) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 2970 (257) | -8.8% (-9.0% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 15203 | 14519 (222) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 2900 (207) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 15277 | 14508 (222) | 68% | 67% | -4.9% (-6.3% to -3.5%) | 2958 (257) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 14472 | 13814 (221) | 67% | 67% | -5.5% (-7.1% to -3.9%) | 2272 (224) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 13642 | 13030 (215) | 68% | 68% | -5.4% (-7.0% to -3.8%) | 1510 (207) | -11.3% (-11.7% to -10.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 12389 | 11915 (222) | 65% | 64% | -2.9% (-4.3% to -1.4%) | 3706 (207) | -5.0% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 11390 | 10779 (218) | 70% | 69% | -5.1% (-6.6% to -3.6%) | 1166 (249) | -9.3% (-9.7% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 11303 | 10424 (194) | 66% | 65% | -3.5% (-5.0% to -2.1%) | 2760 (230) | -5.3% (-5.7% to -4.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 9309 | 8841 (222) | 64% | 64% | -4.8% (-6.5% to -3.2%) | 2855 (241) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 8827 | 8428 (209) | 71% | 71% | -5.0% (-6.4% to -3.4%) | 456 (170) | -9.2% (-9.8% to -8.6%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6464 | 6091 (222) | 63% | 62% | -4.7% (-6.6% to -2.9%) | 2517 (257) | -8.6% (-8.9% to -8.2%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6459 | 5641 (218) | 63% | 65% | -7.0% (-9.3% to -4.8%) | 2310 (277) | -3.6% (-4.1% to -3.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5925 | 5628 (195) | 73% | 73% | -4.9% (-6.5% to -3.4%) | 116 (82) | -6.9% (-8.2% to -5.8%) | -0.3% (-0.8% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5466 | 5127 (221) | 63% | 63% | -4.5% (-6.6% to -2.5%) | 2229 (262) | -4.0% (-4.4% to -3.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3981 | 3820 (222) | 62% | 61% | -3.6% (-5.7% to -1.6%) | 1881 (208) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3734 | 3559 (221) | 56% | 55% | +1.5% (-1.8% to +4.7%) | 3232 (227) | -3.4% (-3.7% to -3.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3349 | 3226 (221) | 64% | 64% | -3.4% (-5.5% to -1.3%) | 723 (193) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3349 | 3226 (221) | 64% | 64% | -3.4% (-5.5% to -1.3%) | 723 (193) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3357 | 2842 (221) | 48% | 49% | -1.5% (-5.3% to +2.2%) | 2866 (264) | -0.3% (-0.6% to +0.0%) | +0.2% (-0.0% to +0.4%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2843 | 2720 (222) | 61% | 62% | -7.0% (-9.3% to -4.7%) | 1809 (206) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2843 | 2720 (222) | 61% | 62% | -7.0% (-9.3% to -4.7%) | 1809 (206) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2756 | 2661 (219) | 63% | 62% | -2.5% (-5.0% to +0.0%) | 1018 (201) | -4.7% (-5.2% to -4.3%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2756 | 2661 (219) | 63% | 62% | -2.5% (-5.0% to +0.0%) | 1018 (201) | -4.7% (-5.2% to -4.3%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2569 | 2491 (221) | 50% | 50% | +1.0% (-3.3% to +5.4%) | 2227 (206) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2561 | 2483 (221) | 50% | 50% | +0.8% (-3.4% to +5.2%) | 2218 (206) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2561 | 2483 (221) | 50% | 50% | +0.8% (-3.4% to +5.2%) | 2218 (206) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2726 | 2171 (222) | 52% | 54% | -4.4% (-8.2% to -0.8%) | 2345 (265) | -1.8% (-2.1% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2223 | 2124 (216) | 65% | 65% | -3.3% (-5.7% to -0.9%) | 409 (165) | -4.2% (-4.7% to -3.7%) | +0.4% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2223 | 2124 (216) | 65% | 65% | -3.3% (-5.7% to -0.9%) | 409 (165) | -4.2% (-4.7% to -3.7%) | +0.4% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2136 | 2032 (221) | 62% | 61% | -2.6% (-5.6% to +0.5%) | 1010 (203) | -5.2% (-5.5% to -4.8%) | -0.3% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2136 | 2032 (221) | 62% | 61% | -2.6% (-5.6% to +0.5%) | 1010 (203) | -5.2% (-5.5% to -4.8%) | -0.3% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2079 | 2005 (180) | 59% | 61% | -6.7% (-9.8% to -3.5%) | 1027 (180) | -3.4% (-3.7% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2051 | 1991 (214) | 51% | 51% | +2.7% (-2.2% to +7.8%) | 1746 (199) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1893 | 1828 (215) | 52% | 53% | -0.6% (-5.5% to +4.4%) | 1594 (205) | -2.1% (-2.4% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1734 | 1656 (194) | 68% | 68% | -6.2% (-8.8% to -3.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1734 | 1656 (194) | 68% | 68% | -6.2% (-8.8% to -3.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1662 | 1608 (215) | 51% | 53% | -1.0% (-5.9% to +4.1%) | 1381 (201) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1815 | 1349 (219) | 44% | 46% | -2.1% (-7.4% to +3.1%) | 1588 (262) | +1.6% (+1.1% to +2.0%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1405 | 1339 (195) | 68% | 68% | -5.9% (-8.9% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1405 | 1339 (195) | 68% | 68% | -5.9% (-8.9% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1402 | 1306 (221) | 67% | 62% | +1.5% (-2.4% to +5.5%) | 1241 (219) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1295 | 1238 (202) | 68% | 68% | -6.4% (-9.9% to -2.9%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1295 | 1238 (202) | 68% | 68% | -6.4% (-9.9% to -2.9%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1215 | 1162 (129) | 56% | 53% | +5.3% (+0.4% to +10.1%) | 1076 (121) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1198 | 1134 (217) | 45% | 46% | -1.1% (-6.6% to +4.1%) | 1091 (215) | +0.0% (-0.3% to +0.3%) | +0.5% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 999 | 554 (191) | 42% | 48% | -9.1% (-16.9% to -1.5%) | 828 (234) | +3.7% (+3.0% to +4.6%) | -1.3% (-1.7% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 575 | 554 (191) | 42% | 48% | -9.1% (-16.9% to -1.5%) | 515 (175) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 3-6% | 639 | 492 (185) | 42% | 48% | -9.3% (-16.8% to -1.4%) | 554 (213) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 510 | 492 (159) | 45% | 49% | -6.9% (-16.7% to +2.5%) | 472 (151) | -1.4% (-1.8% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = stl | 313 | 293 (143) | 72% | 63% | +9.8% (+2.2% to +17.0%) | 279 (134) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 313 | 293 (143) | 72% | 63% | +9.8% (+2.2% to +17.0%) | 279 (134) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 320 | 292 (144) | 40% | 46% | -9.6% (-21.3% to +2.6%) | 290 (143) | +2.2% (+1.6% to +2.9%) | -1.8% (-2.3% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 281 | 262 (132) | 44% | 50% | -8.6% (-19.5% to +2.5%) | 245 (132) | +1.7% (+0.4% to +3.6%) | -1.1% (-1.7% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 200 | 195 (124) | 60% | 57% | +6.9% (-3.7% to +17.1%) | 177 (115) | -2.3% (-3.0% to -1.6%) | -0.9% (-1.5% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 189 | 183 (115) | 61% | 68% | -11.9% (-23.6% to -0.9%) | 172 (107) | -4.0% (-4.6% to -3.3%) | -0.6% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 244 | 183 (115) | 61% | 68% | -11.9% (-23.6% to -0.9%) | 219 (148) | -3.8% (-4.3% to -3.3%) | -0.3% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 129 | 103 (66) | 60% | 68% | -13.3% (-28.5% to +1.9%) | 122 (83) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 129 | 103 (66) | 60% | 68% | -13.3% (-28.5% to +1.9%) | 122 (83) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 81 (51) | -5.2% (-5.8% to -4.7%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 81 (51) | -5.2% (-5.8% to -4.7%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 115 | 80 (49) | 62% | 68% | -10.1% (-29.4% to +7.0%) | 97 (65) | -3.6% (-4.4% to -2.8%) | -0.1% (-0.9% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 115 | 80 (49) | 62% | 68% | -10.1% (-29.4% to +7.0%) | 97 (65) | -3.6% (-4.4% to -2.8%) | -0.1% (-0.9% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 117 | 75 (60) | 33% | 38% | -9.7% (-36.0% to +16.8%) | 102 (81) | +4.3% (+3.3% to +5.3%) | +1.1% (+0.1% to +2.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 363 | 65 (43) | 42% | 48% | -5.7% (-31.2% to +20.3%) | 277 (99) | +7.8% (+6.0% to +10.0%) | -1.5% (-2.6% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 219 | 0 (0) | – | – | – (–) | 154 (53) | +8.0% (+6.3% to +10.0%) | -0.5% (-2.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 129 | 0 (0) | – | – | – (–) | 101 (48) | +5.7% (+4.7% to +6.7%) | -1.6% (-2.4% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 69 | 0 (0) | – | – | – (–) | 55 (35) | -5.5% (-6.2% to -4.9%) | -0.7% (-1.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| lane = value, side = yes | 398 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 419 | 0 (0) | – | – | – (–) | 308 (57) | +6.6% (+5.6% to +7.8%) | -1.2% (-2.1% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 398 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 488 | 0 (0) | – | – | – (–) | 363 (57) | +4.7% (+3.7% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 398 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 39 | 0 (0) | – | – | – (–) | 32 (26) | -4.0% (-4.4% to -3.5%) | -0.5% (-1.0% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 19 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 21 | 0 (0) | – | – | – (–) | 20 (16) | +15.3% (-2.3% to +33.4%) | +3.1% (+2.4% to +3.8%) | hypothesis |
| sport = soccer, stat/market = moneyline | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 398 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 19 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
