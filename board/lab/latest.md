# Research lab report

Built 2026-12-13T11:11:49Z UTC from 19599 logged code candidates (18216 settled, 6451 with a close, 306 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 15115, ROI -5.0%; CLV n 3201 over 282 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 564, ROI -8.5%; CLV n 866 over 254 games, +3.6%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2537, ROI +1.0%; CLV n 2384 over 227 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 18216, ROI -4.2%; CLV n 6060 over 229 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 368 over 58 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6323, ROI -4.9%; CLV n 2714 over 282 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 202, ROI +6.6%; CLV n 192 over 125 games, -2.3%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2899, ROI -1.3%; CLV n 3055 over 288 games, -0.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 8792, ROI -5.0%; CLV n 490 over 188 games, -9.1%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 185, ROI -11.4%; CLV n 235 over 161 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2104, ROI -3.0%; CLV n 1099 over 224 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2806, ROI -7.0%; CLV n 1943 over 228 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3342, ROI -3.7%; CLV n 761 over 209 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2781, ROI -2.5%; CLV n 1112 over 223 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2202, ROI -3.4%; CLV n 439 over 178 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1290, ROI -6.2%; CLV n 97 over 68 games, -8.2%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1400, ROI -6.0%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1726, ROI -5.8%; CLV n 32 over 24 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 104, ROI -13.0%; CLV n 129 over 89 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3631, ROI +1.6%; CLV n 3471 over 250 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 14400, ROI -5.6%; CLV n 2450 over 248 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 81, ROI -9.4%; CLV n 106 over 72 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 16035, ROI -4.2%; CLV n 4006 over 263 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2181, ROI -4.3%; CLV n 2445 over 281 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 11243, ROI -5.1%; CLV n 1254 over 273 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1643, ROI -0.6%; CLV n 1485 over 222 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1374, ROI -2.1%; CLV n 1681 over 286 games, +1.5%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3956, ROI -4.0%; CLV n 2031 over 230 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 9191, ROI -4.9%; CLV n 3079 over 266 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1873, ROI +0.1%; CLV n 1716 over 227 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 77, ROI -12.0%; CLV n 108 over 86 games, +4.1%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 156 over 54 games, +8.1%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 101 over 48 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5874, ROI -5.0%; CLV n 123 over 88 games, -6.9%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 15104, ROI -5.0%; CLV n 3190 over 282 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 500, ROI -9.1%; CLV n 586 over 233 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2545, ROI +1.1%; CLV n 2392 over 227 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 67, ROI -2.1%; CLV n 283 over 103 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2095, ROI -6.3%; CLV n 1070 over 190 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 10919, ROI -3.7%; CLV n 3075 over 252 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5202, ROI -4.5%; CLV n 2306 over 286 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5867, ROI -7.1%; CLV n 2434 over 303 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 12349, ROI -2.9%; CLV n 4017 over 229 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 17040, ROI -4.9%; CLV n 5339 over 306 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1176, ROI +5.2%; CLV n 1112 over 131 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 564, ROI -8.5%; CLV n 548 over 193 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2537, ROI +1.0%; CLV n 2384 over 227 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 15115, ROI -5.0%; CLV n 3128 over 229 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 312 over 58 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 56 over 36 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 104, ROI -13.0%; CLV n 129 over 89 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 268, ROI -8.4%; CLV n 259 over 143 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 296, ROI -8.6%; CLV n 312 over 156 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2032, ROI +3.0%; CLV n 1888 over 220 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 505, ROI -7.2%; CLV n 496 over 163 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1331, ROI +1.6%; CLV n 1324 over 240 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 81, ROI -9.4%; CLV n 106 over 72 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 13599, ROI -5.5%; CLV n 1642 over 229 games, -11.2%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2104, ROI -3.0%; CLV n 1099 over 224 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2806, ROI -7.0%; CLV n 1943 over 228 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3342, ROI -3.7%; CLV n 761 over 209 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2781, ROI -2.5%; CLV n 1112 over 223 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 296, ROI +9.7%; CLV n 296 over 144 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 185, ROI -11.4%; CLV n 185 over 117 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 84, ROI +10.2%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2202, ROI -3.4%; CLV n 439 over 178 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1290, ROI -6.2%; CLV n 97 over 68 games, -8.2%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 295 over 58 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 33 over 27 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1400, ROI -6.0%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1726, ROI -5.8%; CLV n 32 over 24 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 19599 | 18216 (231) | 64% | 64% | -4.2% (-5.4% to -3.0%) | 6451 (306) | -4.5% (-4.8% to -4.3%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 19014 | 18216 (231) | 64% | 64% | -4.2% (-5.4% to -3.0%) | 6060 (229) | -5.1% (-5.3% to -5.0%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 18368 | 17040 (230) | 65% | 65% | -4.9% (-6.2% to -3.7%) | 5339 (306) | -4.9% (-5.2% to -4.6%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 16795 | 16035 (231) | 66% | 66% | -4.2% (-5.5% to -2.9%) | 4006 (263) | -6.2% (-6.4% to -5.9%) | -0.0% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 15906 | 15115 (231) | 68% | 67% | -5.0% (-6.3% to -3.6%) | 3201 (282) | -8.8% (-9.0% to -8.5%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 15812 | 15115 (231) | 68% | 67% | -5.0% (-6.3% to -3.6%) | 3128 (229) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 15894 | 15104 (231) | 68% | 67% | -5.0% (-6.4% to -3.7%) | 3190 (282) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 15075 | 14400 (230) | 66% | 67% | -5.6% (-7.2% to -4.0%) | 2450 (248) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 14223 | 13599 (224) | 68% | 68% | -5.5% (-7.1% to -4.0%) | 1642 (229) | -11.2% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 12832 | 12349 (231) | 65% | 64% | -2.9% (-4.3% to -1.6%) | 4017 (229) | -5.0% (-5.2% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 11873 | 11243 (227) | 70% | 69% | -5.1% (-6.5% to -3.7%) | 1254 (273) | -9.2% (-9.6% to -8.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 11886 | 10919 (202) | 66% | 65% | -3.7% (-5.1% to -2.4%) | 3075 (252) | -5.3% (-5.7% to -4.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 9677 | 9191 (231) | 64% | 64% | -4.9% (-6.6% to -3.4%) | 3079 (266) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 9197 | 8792 (218) | 71% | 71% | -5.0% (-6.5% to -3.6%) | 490 (188) | -9.1% (-9.7% to -8.6%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6716 | 6323 (231) | 63% | 62% | -4.9% (-6.7% to -3.1%) | 2714 (282) | -8.6% (-8.9% to -8.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6176 | 5874 (204) | 73% | 73% | -5.0% (-6.5% to -3.5%) | 123 (88) | -6.9% (-8.2% to -5.8%) | -0.3% (-0.8% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6767 | 5867 (227) | 63% | 65% | -7.1% (-9.2% to -5.0%) | 2434 (303) | -3.7% (-4.1% to -3.2%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5544 | 5202 (229) | 63% | 63% | -4.5% (-6.6% to -2.5%) | 2306 (286) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4123 | 3956 (231) | 62% | 61% | -4.0% (-6.0% to -2.1%) | 2031 (230) | -8.2% (-8.4% to -7.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3825 | 3631 (230) | 57% | 55% | +1.6% (-1.6% to +4.8%) | 3471 (250) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3467 | 3342 (230) | 64% | 64% | -3.7% (-5.7% to -1.7%) | 761 (209) | -3.6% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3467 | 3342 (230) | 64% | 64% | -3.7% (-5.7% to -1.7%) | 761 (209) | -3.6% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3476 | 2899 (230) | 48% | 49% | -1.3% (-5.0% to +2.5%) | 3055 (288) | -0.3% (-0.6% to -0.0%) | +0.2% (-0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2929 | 2806 (231) | 61% | 62% | -7.0% (-9.3% to -4.8%) | 1943 (228) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2929 | 2806 (231) | 61% | 62% | -7.0% (-9.3% to -4.8%) | 1943 (228) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2878 | 2781 (228) | 63% | 62% | -2.5% (-5.0% to -0.1%) | 1112 (223) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2878 | 2781 (228) | 63% | 62% | -2.5% (-5.0% to -0.1%) | 1112 (223) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2626 | 2545 (229) | 50% | 50% | +1.1% (-3.2% to +5.7%) | 2392 (227) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2617 | 2537 (229) | 50% | 50% | +1.0% (-3.3% to +5.5%) | 2384 (227) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2617 | 2537 (229) | 50% | 50% | +1.0% (-3.3% to +5.5%) | 2384 (227) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2303 | 2202 (225) | 65% | 65% | -3.4% (-5.7% to -0.9%) | 439 (178) | -4.2% (-4.6% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2303 | 2202 (225) | 65% | 65% | -3.4% (-5.7% to -0.9%) | 439 (178) | -4.2% (-4.6% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2804 | 2181 (223) | 52% | 54% | -4.3% (-8.0% to -0.6%) | 2445 (281) | -1.8% (-2.1% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2211 | 2104 (230) | 62% | 61% | -3.0% (-5.9% to -0.0%) | 1099 (224) | -5.1% (-5.5% to -4.7%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2211 | 2104 (230) | 62% | 61% | -3.0% (-5.9% to -0.0%) | 1099 (224) | -5.1% (-5.5% to -4.7%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2169 | 2095 (185) | 60% | 61% | -6.3% (-9.2% to -3.4%) | 1070 (190) | -3.4% (-3.8% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2094 | 2032 (222) | 52% | 51% | +3.0% (-1.9% to +7.6%) | 1888 (220) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1947 | 1873 (223) | 52% | 53% | +0.1% (-4.6% to +4.8%) | 1716 (227) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1806 | 1726 (203) | 68% | 68% | -5.8% (-8.4% to -3.1%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1806 | 1726 (203) | 68% | 68% | -5.8% (-8.4% to -3.1%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1704 | 1643 (223) | 52% | 53% | -0.6% (-5.5% to +4.4%) | 1485 (222) | -2.4% (-2.6% to -2.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1468 | 1400 (204) | 68% | 68% | -6.0% (-8.8% to -3.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1468 | 1400 (204) | 68% | 68% | -6.0% (-8.8% to -3.1%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1899 | 1374 (228) | 44% | 46% | -2.1% (-7.4% to +2.8%) | 1681 (286) | +1.5% (+1.1% to +1.9%) | +0.2% (-0.0% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1431 | 1331 (229) | 67% | 62% | +1.6% (-2.3% to +5.5%) | 1324 (240) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1349 | 1290 (211) | 68% | 68% | -6.2% (-9.7% to -2.7%) | 97 (68) | -8.2% (-10.4% to -6.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1349 | 1290 (211) | 68% | 68% | -6.2% (-9.7% to -2.7%) | 97 (68) | -8.2% (-10.4% to -6.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1231 | 1176 (133) | 56% | 53% | +5.2% (+0.6% to +10.0%) | 1112 (131) | -2.6% (-2.8% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1223 | 1151 (226) | 45% | 46% | -1.4% (-6.9% to +4.0%) | 1165 (239) | +0.0% (-0.2% to +0.3%) | +0.6% (+0.3% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1076 | 564 (197) | 42% | 48% | -8.5% (-16.0% to -0.8%) | 866 (254) | +3.6% (+2.9% to +4.5%) | -1.3% (-1.7% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 585 | 564 (197) | 42% | 48% | -8.5% (-16.0% to -0.8%) | 548 (193) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 523 | 505 (164) | 45% | 49% | -7.2% (-16.6% to +2.0%) | 496 (163) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 665 | 500 (191) | 42% | 48% | -9.1% (-16.8% to -1.3%) | 586 (233) | +1.6% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 329 | 296 (146) | 41% | 46% | -8.6% (-20.0% to +3.9%) | 312 (156) | +2.1% (+1.6% to +2.8%) | -1.9% (-2.4% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 316 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 316 | 296 (144) | 72% | 63% | +9.7% (+2.0% to +17.0%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 300 | 268 (137) | 44% | 50% | -8.4% (-19.3% to +2.6%) | 259 (143) | +1.7% (+0.4% to +3.5%) | -0.9% (-1.5% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 210 | 202 (128) | 60% | 57% | +6.6% (-4.0% to +16.6%) | 192 (125) | -2.3% (-2.9% to -1.6%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 191 | 185 (117) | 62% | 68% | -11.4% (-22.6% to -0.1%) | 185 (117) | -4.0% (-4.6% to -3.4%) | -0.6% (-1.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 253 | 185 (117) | 62% | 68% | -11.4% (-22.6% to -0.1%) | 235 (161) | -3.8% (-4.3% to -3.3%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 136 | 104 (67) | 61% | 68% | -13.0% (-28.2% to +2.0%) | 129 (89) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 136 | 104 (67) | 61% | 68% | -13.0% (-28.2% to +2.0%) | 129 (89) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 96 | 84 (54) | 73% | 62% | +10.2% (-5.0% to +23.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 116 | 81 (50) | 63% | 68% | -9.4% (-27.6% to +7.4%) | 106 (72) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 117 | 81 (50) | 63% | 68% | -9.4% (-27.6% to +7.4%) | 106 (72) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 126 | 77 (62) | 32% | 38% | -12.0% (-36.5% to +13.2%) | 108 (86) | +4.1% (+3.2% to +5.1%) | +0.9% (+0.0% to +1.9%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 414 | 67 (44) | 43% | 48% | -2.1% (-28.0% to +23.8%) | 283 (103) | +7.8% (+6.1% to +9.9%) | -1.5% (-2.5% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 242 | 0 (0) | – | – | – (–) | 156 (54) | +8.1% (+6.4% to +10.1%) | -0.5% (-2.1% to +1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 146 | 0 (0) | – | – | – (–) | 101 (48) | +5.7% (+4.7% to +6.7%) | -1.6% (-2.4% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 75 | 0 (0) | – | – | – (–) | 56 (36) | -5.5% (-6.2% to -4.9%) | -0.7% (-1.2% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 19 | 0 (0) | – | – | – (–) | 17 (17) | -2.1% (-3.2% to -1.1%) | +3.5% (+2.6% to +4.3%) | hypothesis |
| lane = value, side = away | 1 | 0 (0) | – | – | – (–) | 0 (0) | – (–) | – (–) | no data |
| lane = value, side = yes | 446 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 481 | 0 (0) | – | – | – (–) | 312 (58) | +6.6% (+5.6% to +7.8%) | -1.2% (-2.1% to +0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 10 | 0 (0) | – | – | – (–) | 6 (3) | +56.0% (3 games) | +1.1% (3 games) | hypothesis |
| side = yes | 446 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 556 | 0 (0) | – | – | – (–) | 368 (58) | +4.7% (+3.8% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 446 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 10 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 43 | 0 (0) | – | – | – (–) | 33 (27) | -4.0% (-4.4% to -3.5%) | -0.5% (-1.0% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 20 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 30 | 0 (0) | – | – | – (–) | 14 (12) | -5.6% (-7.6% to -3.3%) | -1.8% (-3.7% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 29 | 0 (0) | – | – | – (–) | 23 (19) | +13.1% (-2.1% to +29.9%) | +2.8% (+2.0% to +3.6%) | hypothesis |
| sport = soccer, stat/market = moneyline | 19 | 0 (0) | – | – | – (–) | 17 (17) | -2.1% (-3.2% to -1.1%) | +3.5% (+2.6% to +4.3%) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| sport = soccer, stat/market = total | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.9% (–) | -2.1% (–) | hypothesis |
| stat/market = anytime_td | 446 | 0 (0) | – | – | – (–) | 295 (58) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 10 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 20 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 30 | 0 (0) | – | – | – (–) | 14 (12) | -5.6% (-7.6% to -3.3%) | -1.8% (-3.7% to +0.2%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = total | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.9% (–) | -2.1% (–) | hypothesis |
