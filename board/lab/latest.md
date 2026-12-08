# Research lab report

Built 2026-12-08T11:11:31Z UTC from 17755 logged code candidates (16323 settled, 5942 with a close, 278 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 13440, ROI -4.9%; CLV n 2913 over 255 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 529, ROI -8.4%; CLV n 826 over 233 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2354, ROI +0.4%; CLV n 2203 over 204 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16323, ROI -4.2%; CLV n 5559 over 205 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 363 over 57 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5652, ROI -4.9%; CLV n 2467 over 255 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 187, ROI +7.6%; CLV n 177 over 115 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 7788, ROI -4.8%; CLV n 449 over 168 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 168, ROI -10.7%; CLV n 215 over 146 games, -3.9%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1882, ROI -2.3%; CLV n 994 over 201 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2556, ROI -7.3%; CLV n 1785 over 204 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3011, ROI -3.6%; CLV n 718 over 191 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2461, ROI -2.8%; CLV n 1008 over 199 games, -4.7%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 268, ROI +9.9%; CLV n 268 over 132 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 78, ROI +8.9%; CLV n 78 over 49 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1981, ROI -3.3%; CLV n 408 over 164 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1145, ROI -7.6%; CLV n 89 over 61 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1234, ROI -4.6%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1539, ROI -5.7%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI -9.8%; CLV n 122 over 83 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3365, ROI +0.6%; CLV n 3206 over 225 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12790, ROI -5.4%; CLV n 2228 over 222 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 93 over 63 games, -3.7%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 14256, ROI -4.1%; CLV n 3618 over 237 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2067, ROI -5.0%; CLV n 2324 over 263 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 9965, ROI -5.0%; CLV n 1142 over 247 games, -9.3%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1530, ROI -2.1%; CLV n 1375 over 199 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1276, ROI -1.3%; CLV n 1577 over 260 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3552, ROI -3.9%; CLV n 1848 over 206 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 8212, ROI -4.8%; CLV n 2800 over 239 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1743, ROI -1.4%; CLV n 1588 over 203 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 69, ROI -5.6%; CLV n 100 over 79 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 154 over 53 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 101 over 48 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5178, ROI -4.9%; CLV n 114 over 81 games, -7.0%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 13428, ROI -4.9%; CLV n 2901 over 255 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 469, ROI -8.9%; CLV n 552 over 212 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2363, ROI +0.7%; CLV n 2212 over 204 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 63, ROI -2.7%; CLV n 277 over 99 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1943, ROI -6.4%; CLV n 1026 over 179 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 9393, ROI -3.6%; CLV n 2697 over 228 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4987, ROI -4.4%; CLV n 2219 over 260 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5253, ROI -6.7%; CLV n 2268 over 275 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 11070, ROI -3.0%; CLV n 3674 over 205 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 15194, ROI -4.9%; CLV n 4877 over 278 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1129, ROI +5.1%; CLV n 1065 over 120 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 529, ROI -8.4%; CLV n 513 over 174 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2354, ROI +0.4%; CLV n 2203 over 204 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 13440, ROI -4.9%; CLV n 2843 over 205 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 308 over 57 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 55 over 35 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI -9.8%; CLV n 122 over 83 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 253, ROI -9.3%; CLV n 243 over 131 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 276, ROI -7.5%; CLV n 290 over 143 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1881, ROI +2.2%; CLV n 1740 over 198 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 473, ROI -6.6%; CLV n 463 over 149 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1231, ROI +0.1%; CLV n 1223 over 217 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 93 over 63 games, -3.7%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12041, ROI -5.3%; CLV n 1475 over 205 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1882, ROI -2.3%; CLV n 994 over 201 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2556, ROI -7.3%; CLV n 1785 over 204 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3011, ROI -3.6%; CLV n 718 over 191 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2461, ROI -2.8%; CLV n 1008 over 199 games, -4.7%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 268, ROI +9.9%; CLV n 268 over 132 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 168, ROI -10.7%; CLV n 168 over 105 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 78, ROI +8.9%; CLV n 78 over 49 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1981, ROI -3.3%; CLV n 408 over 164 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1145, ROI -7.6%; CLV n 89 over 61 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 32 over 26 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1234, ROI -4.6%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1539, ROI -5.7%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 17755 | 16323 (207) | 64% | 64% | -4.2% (-5.5% to -2.9%) | 5942 (278) | -4.5% (-4.7% to -4.2%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 17251 | 16323 (207) | 64% | 64% | -4.2% (-5.5% to -2.9%) | 5559 (205) | -5.1% (-5.3% to -5.0%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 16573 | 15194 (206) | 65% | 65% | -4.9% (-6.3% to -3.5%) | 4877 (278) | -4.9% (-5.2% to -4.5%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 15129 | 14256 (207) | 66% | 66% | -4.1% (-5.5% to -2.7%) | 3618 (237) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 14349 | 13440 (207) | 68% | 67% | -4.9% (-6.3% to -3.4%) | 2913 (255) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 14265 | 13440 (207) | 68% | 67% | -4.9% (-6.3% to -3.4%) | 2843 (205) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.9% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 14337 | 13428 (207) | 68% | 67% | -4.9% (-6.4% to -3.5%) | 2901 (255) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 13577 | 12790 (206) | 67% | 67% | -5.4% (-7.1% to -3.6%) | 2228 (222) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 12783 | 12041 (200) | 68% | 68% | -5.3% (-7.0% to -3.6%) | 1475 (205) | -11.4% (-11.7% to -11.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 11609 | 11070 (207) | 65% | 64% | -3.0% (-4.6% to -1.5%) | 3674 (205) | -5.0% (-5.2% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 10674 | 9965 (203) | 70% | 69% | -5.0% (-6.5% to -3.4%) | 1142 (247) | -9.3% (-9.7% to -9.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 10417 | 9393 (179) | 66% | 65% | -3.6% (-5.2% to -2.1%) | 2697 (228) | -5.3% (-5.7% to -4.8%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 8778 | 8212 (207) | 64% | 64% | -4.8% (-6.5% to -3.1%) | 2800 (239) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 8254 | 7788 (194) | 71% | 71% | -4.8% (-6.4% to -3.2%) | 449 (168) | -9.3% (-9.9% to -8.7%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6098 | 5652 (207) | 63% | 62% | -4.9% (-6.8% to -2.9%) | 2467 (255) | -8.6% (-8.9% to -8.3%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6146 | 5253 (203) | 63% | 65% | -6.7% (-9.1% to -4.4%) | 2268 (275) | -3.6% (-4.1% to -3.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5517 | 5178 (180) | 73% | 73% | -4.9% (-6.6% to -3.2%) | 114 (81) | -7.0% (-8.4% to -5.8%) | -0.4% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5321 | 4987 (206) | 63% | 63% | -4.4% (-6.5% to -2.2%) | 2219 (260) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3754 | 3552 (207) | 62% | 61% | -3.9% (-6.1% to -1.8%) | 1848 (206) | -8.2% (-8.5% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3552 | 3365 (206) | 56% | 55% | +0.6% (-2.8% to +3.9%) | 3206 (225) | -3.4% (-3.7% to -3.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3155 | 3011 (206) | 64% | 64% | -3.6% (-5.9% to -1.3%) | 718 (191) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3155 | 3011 (206) | 64% | 64% | -3.6% (-5.9% to -1.3%) | 718 (191) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3212 | 2696 (206) | 48% | 49% | -1.8% (-5.7% to +2.1%) | 2849 (262) | -0.3% (-0.6% to +0.1%) | +0.1% (-0.1% to +0.3%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2700 | 2556 (207) | 61% | 62% | -7.3% (-9.8% to -5.0%) | 1785 (204) | -5.8% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2700 | 2556 (207) | 61% | 62% | -7.3% (-9.8% to -5.0%) | 1785 (204) | -5.8% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2576 | 2461 (204) | 62% | 62% | -2.8% (-5.5% to -0.1%) | 1008 (199) | -4.7% (-5.1% to -4.2%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2576 | 2461 (204) | 62% | 62% | -2.8% (-5.5% to -0.1%) | 1008 (199) | -4.7% (-5.1% to -4.2%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2444 | 2363 (206) | 50% | 50% | +0.7% (-3.9% to +5.2%) | 2212 (204) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2435 | 2354 (206) | 50% | 50% | +0.4% (-4.2% to +5.0%) | 2203 (204) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2435 | 2354 (206) | 50% | 50% | +0.4% (-4.2% to +5.0%) | 2203 (204) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2626 | 2067 (207) | 52% | 54% | -5.0% (-8.8% to -1.2%) | 2324 (263) | -1.8% (-2.1% to -1.4%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2093 | 1981 (201) | 65% | 65% | -3.3% (-5.8% to -0.6%) | 408 (164) | -4.2% (-4.7% to -3.8%) | +0.4% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2093 | 1981 (201) | 65% | 65% | -3.3% (-5.8% to -0.6%) | 408 (164) | -4.2% (-4.7% to -3.8%) | +0.4% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2017 | 1943 (172) | 59% | 61% | -6.4% (-9.6% to -3.2%) | 1026 (179) | -3.4% (-3.7% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2004 | 1882 (206) | 62% | 61% | -2.3% (-5.4% to +0.9%) | 994 (201) | -5.2% (-5.6% to -4.8%) | -0.3% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2004 | 1882 (206) | 62% | 61% | -2.3% (-5.4% to +0.9%) | 994 (201) | -5.2% (-5.6% to -4.8%) | -0.3% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1944 | 1881 (200) | 51% | 51% | +2.2% (-2.7% to +7.3%) | 1740 (198) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1809 | 1743 (200) | 51% | 53% | -1.4% (-6.6% to +3.6%) | 1588 (203) | -2.1% (-2.4% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1636 | 1539 (179) | 68% | 68% | -5.7% (-8.4% to -2.8%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1636 | 1539 (179) | 68% | 68% | -5.7% (-8.4% to -2.8%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1587 | 1530 (200) | 51% | 53% | -2.1% (-7.3% to +3.2%) | 1375 (199) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1740 | 1276 (204) | 45% | 46% | -1.3% (-6.7% to +4.0%) | 1577 (260) | +1.6% (+1.1% to +2.0%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1314 | 1234 (180) | 69% | 68% | -4.6% (-7.7% to -1.7%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1314 | 1234 (180) | 69% | 68% | -4.6% (-7.7% to -1.7%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1336 | 1231 (206) | 66% | 62% | +0.1% (-3.9% to +4.2%) | 1223 (217) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1212 | 1145 (187) | 67% | 68% | -7.6% (-11.3% to -3.9%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1212 | 1145 (187) | 67% | 68% | -7.6% (-11.3% to -3.9%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1182 | 1129 (122) | 56% | 53% | +5.1% (+0.2% to +10.0%) | 1065 (120) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1135 | 1071 (202) | 45% | 46% | -0.5% (-6.0% to +5.1%) | 1082 (213) | +0.0% (-0.3% to +0.3%) | +0.5% (+0.2% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 971 | 529 (178) | 42% | 48% | -8.4% (-16.1% to -0.8%) | 826 (233) | +3.7% (+3.0% to +4.6%) | -1.3% (-1.8% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 551 | 529 (178) | 42% | 48% | -8.4% (-16.1% to -0.8%) | 513 (174) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 491 | 473 (150) | 45% | 49% | -6.6% (-16.5% to +3.0%) | 463 (149) | -1.4% (-1.8% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 615 | 469 (172) | 42% | 48% | -8.9% (-17.3% to -0.7%) | 552 (212) | +1.7% (+1.2% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 303 | 276 (135) | 41% | 46% | -7.5% (-19.2% to +5.2%) | 290 (143) | +2.2% (+1.6% to +2.9%) | -1.8% (-2.3% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 293 | 268 (132) | 72% | 63% | +9.9% (+1.7% to +17.6%) | 268 (132) | -5.7% (-6.0% to -5.3%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 293 | 268 (132) | 72% | 63% | +9.9% (+1.7% to +17.6%) | 268 (132) | -5.7% (-6.0% to -5.3%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 272 | 253 (126) | 43% | 50% | -9.3% (-21.2% to +2.6%) | 243 (131) | +1.7% (+0.3% to +3.6%) | -1.1% (-1.7% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 191 | 187 (118) | 60% | 57% | +7.6% (-2.9% to +18.0%) | 177 (115) | -2.3% (-3.0% to -1.6%) | -0.9% (-1.5% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 176 | 168 (105) | 62% | 68% | -10.7% (-22.5% to +1.0%) | 168 (105) | -4.0% (-4.7% to -3.3%) | -0.6% (-1.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 230 | 168 (105) | 62% | 68% | -10.7% (-22.5% to +1.0%) | 215 (146) | -3.9% (-4.3% to -3.3%) | -0.3% (-0.8% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 125 | 99 (63) | 63% | 68% | -9.8% (-25.2% to +4.7%) | 122 (83) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 125 | 99 (63) | 63% | 68% | -9.8% (-25.2% to +4.7%) | 122 (83) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 92 | 78 (49) | 72% | 62% | +8.9% (-6.6% to +23.6%) | 78 (49) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.1% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 92 | 78 (49) | 72% | 62% | +8.9% (-6.6% to +23.6%) | 78 (49) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.1% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 112 | 69 (55) | 35% | 38% | -5.6% (-32.6% to +21.5%) | 100 (79) | +4.2% (+3.2% to +5.3%) | +0.9% (+0.0% to +2.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = away | 105 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 93 (63) | -3.7% (-4.5% to -2.8%) | -0.1% (-1.0% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 105 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 93 (63) | -3.7% (-4.5% to -2.8%) | -0.1% (-1.0% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 6%+ | 359 | 63 (41) | 43% | 48% | -2.7% (-28.5% to +23.4%) | 277 (99) | +7.8% (+6.0% to +10.0%) | -1.5% (-2.6% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 217 | 0 (0) | – | – | – (–) | 154 (53) | +8.0% (+6.3% to +10.0%) | -0.5% (-2.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 129 | 0 (0) | – | – | – (–) | 101 (48) | +5.7% (+4.7% to +6.7%) | -1.6% (-2.4% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 68 | 0 (0) | – | – | – (–) | 55 (35) | -5.5% (-6.2% to -4.9%) | -0.7% (-1.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| lane = value, side = yes | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 415 | 0 (0) | – | – | – (–) | 308 (57) | +6.6% (+5.6% to +7.8%) | -1.2% (-2.1% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 483 | 0 (0) | – | – | – (–) | 363 (57) | +4.7% (+3.7% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 38 | 0 (0) | – | – | – (–) | 32 (26) | -4.0% (-4.4% to -3.5%) | -0.5% (-1.0% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 21 | 0 (0) | – | – | – (–) | 20 (16) | +15.3% (-2.3% to +33.4%) | +3.1% (+2.4% to +3.8%) | hypothesis |
| sport = soccer, stat/market = moneyline | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
