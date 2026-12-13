# Research lab report

Built 2026-12-13T19:36:49Z UTC from 19990 logged code candidates (18216 settled, 6514 with a close, 318 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 15115, ROI -5.0%; CLV n 3207 over 288 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 564, ROI -8.5%; CLV n 923 over 266 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2537, ROI +1.0%; CLV n 2384 over 227 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 18216, ROI -4.2%; CLV n 6060 over 229 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 422 over 67 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6323, ROI -4.9%; CLV n 2724 over 288 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 202, ROI +6.6%; CLV n 196 over 128 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 8792, ROI -5.0%; CLV n 490 over 188 games, -9.1%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 185, ROI -11.4%; CLV n 238 over 164 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2104, ROI -3.0%; CLV n 1099 over 224 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2806, ROI -7.0%; CLV n 1943 over 228 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3342, ROI -3.7%; CLV n 761 over 209 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2781, ROI -2.5%; CLV n 1112 over 223 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2202, ROI -3.4%; CLV n 439 over 178 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1290, ROI -6.2%; CLV n 97 over 68 games, -8.2%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 333 over 67 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1400, ROI -6.0%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1726, ROI -5.8%; CLV n 32 over 24 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 104, ROI -13.0%; CLV n 132 over 92 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3631, ROI +1.6%; CLV n 3489 over 260 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 14400, ROI -5.6%; CLV n 2453 over 251 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 81, ROI -9.4%; CLV n 107 over 73 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 333 over 67 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 16035, ROI -4.2%; CLV n 4012 over 265 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2181, ROI -4.3%; CLV n 2502 over 292 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 11243, ROI -5.1%; CLV n 1261 over 279 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1643, ROI -0.6%; CLV n 1489 over 226 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1374, ROI -2.1%; CLV n 1731 over 298 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3956, ROI -4.0%; CLV n 2033 over 232 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 9191, ROI -4.9%; CLV n 3084 over 271 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1873, ROI +0.1%; CLV n 1724 over 233 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 77, ROI -12.0%; CLV n 114 over 90 games, +4.3%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 177 over 62 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 112 over 55 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5874, ROI -5.0%; CLV n 125 over 90 games, -6.9%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 15104, ROI -5.0%; CLV n 3196 over 288 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 500, ROI -9.1%; CLV n 602 over 241 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2545, ROI +1.1%; CLV n 2392 over 227 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 67, ROI -2.1%; CLV n 324 over 115 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2095, ROI -6.3%; CLV n 1072 over 191 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 10919, ROI -3.7%; CLV n 3130 over 262 games, -5.1%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5202, ROI -4.5%; CLV n 2312 over 292 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5867, ROI -7.1%; CLV n 2497 over 315 games, -3.4%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 12349, ROI -2.9%; CLV n 4017 over 229 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 17040, ROI -4.9%; CLV n 5402 over 318 games, -4.8%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1176, ROI +5.2%; CLV n 1112 over 131 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 564, ROI -8.5%; CLV n 548 over 193 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2537, ROI +1.0%; CLV n 2384 over 227 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 15115, ROI -5.0%; CLV n 3128 over 229 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 362 over 67 games, +6.9%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 60 over 40 games, -5.6%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 104, ROI -13.0%; CLV n 132 over 92 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 268, ROI -8.4%; CLV n 274 over 152 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 296, ROI -8.6%; CLV n 315 over 159 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2032, ROI +3.0%; CLV n 1888 over 220 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 505, ROI -7.2%; CLV n 496 over 163 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1331, ROI +1.6%; CLV n 1327 over 243 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 81, ROI -9.4%; CLV n 106 over 72 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13599, ROI -5.5%; CLV n 1642 over 229 games, -11.2%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 333 over 67 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2104, ROI -3.0%; CLV n 1099 over 224 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2806, ROI -7.0%; CLV n 1943 over 228 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3342, ROI -3.7%; CLV n 761 over 209 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2781, ROI -2.5%; CLV n 1112 over 223 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 185, ROI -11.4%; CLV n 185 over 117 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2202, ROI -3.4%; CLV n 439 over 178 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1290, ROI -6.2%; CLV n 97 over 68 games, -8.2%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 333 over 67 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 34 over 28 games, -3.9%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1400, ROI -6.0%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1726, ROI -5.8%; CLV n 32 over 24 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 19990 | 18216 (231) | 64% | 64% | -4.2% (-5.4% to -3.0%) | 6514 (318) | -4.4% (-4.7% to -4.2%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 19390 | 18216 (231) | 64% | 64% | -4.2% (-5.4% to -3.0%) | 6060 (229) | -5.1% (-5.3% to -5.0%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 18754 | 17040 (230) | 65% | 65% | -4.9% (-6.2% to -3.7%) | 5402 (318) | -4.8% (-5.1% to -4.5%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 17172 | 16035 (231) | 66% | 66% | -4.2% (-5.5% to -2.9%) | 4012 (265) | -6.2% (-6.4% to -5.9%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 16255 | 15115 (231) | 68% | 67% | -5.0% (-6.3% to -3.6%) | 3207 (288) | -8.8% (-9.0% to -8.5%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 16160 | 15115 (231) | 68% | 67% | -5.0% (-6.3% to -3.6%) | 3128 (229) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 16243 | 15104 (231) | 68% | 67% | -5.0% (-6.4% to -3.7%) | 3196 (288) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 15406 | 14400 (230) | 66% | 67% | -5.6% (-7.2% to -4.0%) | 2453 (251) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 14553 | 13599 (224) | 68% | 68% | -5.5% (-7.1% to -4.0%) | 1642 (229) | -11.2% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 13104 | 12349 (231) | 65% | 64% | -2.9% (-4.3% to -1.6%) | 4017 (229) | -5.0% (-5.2% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 12144 | 11243 (227) | 70% | 69% | -5.1% (-6.5% to -3.7%) | 1261 (279) | -9.2% (-9.5% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 12168 | 10919 (202) | 66% | 65% | -3.7% (-5.1% to -2.4%) | 3130 (262) | -5.1% (-5.5% to -4.7%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 9884 | 9191 (231) | 64% | 64% | -4.9% (-6.6% to -3.4%) | 3084 (271) | -8.8% (-9.0% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 9416 | 8792 (218) | 71% | 71% | -5.0% (-6.5% to -3.6%) | 490 (188) | -9.1% (-9.7% to -8.6%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6846 | 6323 (231) | 63% | 62% | -4.9% (-6.7% to -3.1%) | 2724 (288) | -8.6% (-8.8% to -8.2%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6318 | 5874 (204) | 73% | 73% | -5.0% (-6.5% to -3.5%) | 125 (90) | -6.9% (-8.1% to -5.8%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6886 | 5867 (227) | 63% | 65% | -7.1% (-9.2% to -5.0%) | 2497 (315) | -3.4% (-3.9% to -2.9%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5602 | 5202 (229) | 63% | 63% | -4.5% (-6.6% to -2.5%) | 2312 (292) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4204 | 3956 (231) | 62% | 61% | -4.0% (-6.0% to -2.1%) | 2033 (232) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3873 | 3631 (230) | 57% | 55% | +1.6% (-1.6% to +4.8%) | 3489 (260) | -3.4% (-3.6% to -3.1%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3535 | 3342 (230) | 64% | 64% | -3.7% (-5.7% to -1.7%) | 761 (209) | -3.6% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3535 | 3342 (230) | 64% | 64% | -3.7% (-5.7% to -1.7%) | 761 (209) | -3.6% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3512 | 2899 (230) | 48% | 49% | -1.3% (-5.0% to +2.5%) | 3104 (299) | -0.2% (-0.4% to +0.1%) | +0.2% (-0.0% to +0.3%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2979 | 2806 (231) | 61% | 62% | -7.0% (-9.3% to -4.8%) | 1943 (228) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2979 | 2806 (231) | 61% | 62% | -7.0% (-9.3% to -4.8%) | 1943 (228) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2943 | 2781 (228) | 63% | 62% | -2.5% (-5.0% to -0.1%) | 1112 (223) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2943 | 2781 (228) | 63% | 62% | -2.5% (-5.0% to -0.1%) | 1112 (223) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2650 | 2545 (229) | 50% | 50% | +1.1% (-3.2% to +5.7%) | 2392 (227) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2641 | 2537 (229) | 50% | 50% | +1.0% (-3.3% to +5.5%) | 2384 (227) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2641 | 2537 (229) | 50% | 50% | +1.0% (-3.3% to +5.5%) | 2384 (227) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2354 | 2202 (225) | 65% | 65% | -3.4% (-5.7% to -0.9%) | 439 (178) | -4.2% (-4.6% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2354 | 2202 (225) | 65% | 65% | -3.4% (-5.7% to -0.9%) | 439 (178) | -4.2% (-4.6% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2818 | 2181 (223) | 52% | 54% | -4.3% (-8.0% to -0.6%) | 2502 (292) | -1.6% (-1.9% to -1.3%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2250 | 2104 (230) | 62% | 61% | -3.0% (-5.9% to -0.0%) | 1099 (224) | -5.1% (-5.5% to -4.7%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2250 | 2104 (230) | 62% | 61% | -3.0% (-5.9% to -0.0%) | 1099 (224) | -5.1% (-5.5% to -4.7%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2220 | 2095 (185) | 60% | 61% | -6.3% (-9.2% to -3.4%) | 1072 (191) | -3.4% (-3.7% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2118 | 2032 (222) | 52% | 51% | +3.0% (-1.9% to +7.6%) | 1888 (220) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1969 | 1873 (223) | 52% | 53% | +0.1% (-4.6% to +4.8%) | 1724 (233) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1846 | 1726 (203) | 68% | 68% | -5.8% (-8.4% to -3.1%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1846 | 1726 (203) | 68% | 68% | -5.8% (-8.4% to -3.1%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1721 | 1643 (223) | 52% | 53% | -0.6% (-5.5% to +4.4%) | 1489 (226) | -2.4% (-2.6% to -2.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1498 | 1400 (204) | 68% | 68% | -6.0% (-8.8% to -3.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1498 | 1400 (204) | 68% | 68% | -6.0% (-8.8% to -3.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1921 | 1374 (228) | 44% | 46% | -2.1% (-7.4% to +2.8%) | 1731 (298) | +1.7% (+1.3% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1445 | 1331 (229) | 67% | 62% | +1.6% (-2.3% to +5.5%) | 1327 (243) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1378 | 1290 (211) | 68% | 68% | -6.2% (-9.7% to -2.7%) | 97 (68) | -8.2% (-10.4% to -6.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1378 | 1290 (211) | 68% | 68% | -6.2% (-9.7% to -2.7%) | 97 (68) | -8.2% (-10.4% to -6.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1236 | 1176 (133) | 56% | 53% | +5.2% (+0.6% to +10.0%) | 1112 (131) | -2.6% (-2.8% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1236 | 1151 (226) | 45% | 46% | -1.4% (-6.9% to +4.0%) | 1171 (244) | +0.0% (-0.2% to +0.3%) | +0.6% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1094 | 564 (197) | 42% | 48% | -8.5% (-16.0% to -0.8%) | 923 (266) | +3.9% (+3.1% to +4.6%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 589 | 564 (197) | 42% | 48% | -8.5% (-16.0% to -0.8%) | 548 (193) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 523 | 505 (164) | 45% | 49% | -7.2% (-16.6% to +2.0%) | 496 (163) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 677 | 500 (191) | 42% | 48% | -9.1% (-16.8% to -1.3%) | 602 (241) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 330 | 296 (146) | 41% | 46% | -8.6% (-20.0% to +3.9%) | 315 (159) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.7% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 316 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 316 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 310 | 268 (137) | 44% | 50% | -8.4% (-19.3% to +2.6%) | 274 (152) | +1.7% (+0.5% to +3.4%) | -2.2% (-4.5% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 216 | 202 (128) | 60% | 57% | +6.6% (-4.0% to +16.6%) | 196 (128) | -2.1% (-2.7% to -1.5%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 195 | 185 (117) | 62% | 68% | -11.4% (-22.6% to -0.1%) | 185 (117) | -4.0% (-4.6% to -3.4%) | -0.6% (-1.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 258 | 185 (117) | 62% | 68% | -11.4% (-22.6% to -0.1%) | 238 (164) | -3.8% (-4.3% to -3.3%) | -0.2% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 139 | 104 (67) | 61% | 68% | -13.0% (-28.2% to +2.0%) | 132 (92) | -4.0% (-4.6% to -3.4%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 139 | 104 (67) | 61% | 68% | -13.0% (-28.2% to +2.0%) | 132 (92) | -4.0% (-4.6% to -3.4%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 118 | 81 (50) | 63% | 68% | -9.4% (-27.6% to +7.4%) | 106 (72) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 120 | 81 (50) | 63% | 68% | -9.4% (-27.6% to +7.4%) | 107 (73) | -3.6% (-4.3% to -2.8%) | -0.1% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 128 | 77 (62) | 32% | 38% | -12.0% (-36.5% to +13.2%) | 114 (90) | +4.3% (+3.4% to +5.3%) | +0.9% (-0.0% to +1.8%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 420 | 67 (44) | 43% | 48% | -2.1% (-28.0% to +23.8%) | 324 (115) | +7.9% (+6.4% to +9.8%) | -2.6% (-5.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 246 | 0 (0) | – | – | – (–) | 177 (62) | +8.0% (+6.5% to +9.9%) | -0.7% (-2.2% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 147 | 0 (0) | – | – | – (–) | 112 (55) | +6.2% (+5.1% to +7.3%) | -1.6% (-2.3% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 75 | 0 (0) | – | – | – (–) | 60 (40) | -5.6% (-6.2% to -4.9%) | -0.6% (-1.1% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| lane = value, side = yes | 452 | 0 (0) | – | – | – (–) | 333 (67) | +7.3% (+6.3% to +8.4%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 492 | 0 (0) | – | – | – (–) | 362 (67) | +6.9% (+5.9% to +7.9%) | -1.2% (-2.0% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 452 | 0 (0) | – | – | – (–) | 333 (67) | +7.3% (+6.3% to +8.4%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 567 | 0 (0) | – | – | – (–) | 422 (67) | +5.1% (+4.2% to +6.0%) | -1.1% (-1.8% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 452 | 0 (0) | – | – | – (–) | 333 (67) | +7.3% (+6.3% to +8.4%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 11 | 0 (0) | – | – | – (–) | 9 (9) | +1.2% (9 games) | -1.7% (9 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 43 | 0 (0) | – | – | – (–) | 34 (28) | -3.9% (-4.4% to -3.4%) | -0.4% (-0.9% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 17 (17) | -5.0% (-6.3% to -3.4%) | -0.9% (-1.8% to -0.2%) | hypothesis |
| sport = nfl, stat/market = receptions | 32 | 0 (0) | – | – | – (–) | 23 (18) | -3.1% (-5.5% to -0.9%) | -2.5% (-3.8% to -1.0%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 33 | 0 (0) | – | – | – (–) | 32 (22) | +8.8% (-2.2% to +23.1%) | -10.1% (-26.3% to +3.0%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 452 | 0 (0) | – | – | – (–) | 333 (67) | +7.3% (+6.3% to +8.4%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 11 | 0 (0) | – | – | – (–) | 9 (9) | +1.2% (9 games) | -1.7% (9 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 17 (17) | -5.0% (-6.3% to -3.4%) | -0.9% (-1.8% to -0.2%) | hypothesis |
| stat/market = receptions | 32 | 0 (0) | – | – | – (–) | 23 (18) | -3.1% (-5.5% to -0.9%) | -2.5% (-3.8% to -1.0%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
