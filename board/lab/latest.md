# Research lab report

Built 2026-12-24T11:12:32Z UTC from 26389 logged code candidates (24586 settled, 7858 with a close, 404 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 20757, ROI -5.4%; CLV n 4044 over 367 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 667, ROI -5.5%; CLV n 1069 over 317 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3162, ROI +2.1%; CLV n 2745 over 288 games, -1.7%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 24586, ROI -4.4%; CLV n 7294 over 291 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 527 over 86 games, +4.9%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 8718, ROI -5.5%; CLV n 3411 over 367 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 262, ROI +6.5%; CLV n 231 over 153 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 12039, ROI -5.3%; CLV n 640 over 238 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 255, ROI -11.0%; CLV n 300 over 211 games, -3.5%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2765, ROI -1.9%; CLV n 1298 over 283 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3744, ROI -5.7%; CLV n 2392 over 288 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4474, ROI -3.5%; CLV n 879 over 257 games, -3.7%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3847, ROI -4.6%; CLV n 1339 over 282 games, -5.1%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 409, ROI +3.9%; CLV n 369 over 179 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI +6.2%; CLV n 107 over 73 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2936, ROI -3.8%; CLV n 503 over 212 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1760, ROI -7.0%; CLV n 113 over 82 games, -10.2%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1924, ROI -4.8%; CLV n 17 over 15 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2354, ROI -7.0%; CLV n 43 over 31 games, -22.6%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 140, ROI -18.6%; CLV n 167 over 119 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4662, ROI +2.1%; CLV n 4126 over 329 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 19669, ROI -5.9%; CLV n 3017 over 316 games, -8.0%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 115, ROI -1.9%; CLV n 134 over 94 games, -3.3%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 21859, ROI -4.5%; CLV n 4952 over 337 games, -6.4%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2727, ROI -3.6%; CLV n 2906 over 366 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 15453, ROI -5.5%; CLV n 1621 over 357 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2025, ROI +1.8%; CLV n 1700 over 284 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1690, ROI -1.4%; CLV n 2005 over 373 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5418, ROI -4.7%; CLV n 2532 over 295 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 12654, ROI -5.4%; CLV n 3885 over 345 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2313, ROI +2.1%; CLV n 1973 over 292 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 103, ROI -5.3%; CLV n 138 over 111 games, +4.0%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 219 over 81 games, +7.5%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 141 over 69 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 8053, ROI -5.4%; CLV n 161 over 115 games, -8.0%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 20747, ROI -5.4%; CLV n 4031 over 366 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 598, ROI -5.6%; CLV n 685 over 286 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3169, ROI +2.3%; CLV n 2755 over 289 games, -1.7%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 72, ROI -3.2%; CLV n 387 over 137 games, +7.7%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2295, ROI -5.7%; CLV n 1133 over 204 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 15239, ROI -4.2%; CLV n 3946 over 341 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7052, ROI -4.4%; CLV n 2779 over 361 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7780, ROI -6.5%; CLV n 3058 over 401 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 16806, ROI -3.5%; CLV n 4800 over 291 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 23112, ROI -5.1%; CLV n 6581 over 404 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1474, ROI +5.8%; CLV n 1277 over 164 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 667, ROI -5.5%; CLV n 602 over 225 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3162, ROI +2.1%; CLV n 2745 over 288 games, -1.7%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 20757, ROI -5.4%; CLV n 3947 over 291 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 454 over 86 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 73 over 52 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 140, ROI -18.6%; CLV n 167 over 119 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 320, ROI -2.8%; CLV n 312 over 175 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 347, ROI -8.0%; CLV n 341 over 180 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2546, ROI +4.3%; CLV n 2181 over 274 games, -1.8%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 616, ROI -6.9%; CLV n 564 over 197 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1796, ROI -0.2%; CLV n 1633 over 307 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 115, ROI -1.9%; CLV n 132 over 92 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 18706, ROI -5.8%; CLV n 2112 over 290 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2765, ROI -1.9%; CLV n 1298 over 283 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3744, ROI -5.7%; CLV n 2392 over 288 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4474, ROI -3.5%; CLV n 879 over 257 games, -3.7%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3847, ROI -4.6%; CLV n 1339 over 282 games, -5.1%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 409, ROI +3.9%; CLV n 369 over 179 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 255, ROI -11.0%; CLV n 234 over 153 games, -3.6%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI +6.2%; CLV n 107 over 73 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2936, ROI -3.8%; CLV n 503 over 212 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1760, ROI -7.0%; CLV n 113 over 82 games, -10.2%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 42 over 34 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1924, ROI -4.8%; CLV n 17 over 15 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2354, ROI -7.0%; CLV n 43 over 31 games, -22.6%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 26389 | 24586 (318) | 65% | 64% | -4.4% (-5.4% to -3.4%) | 7858 (404) | -4.6% (-4.9% to -4.4%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 25691 | 24586 (318) | 65% | 64% | -4.4% (-5.4% to -3.4%) | 7294 (291) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 24849 | 23112 (317) | 65% | 65% | -5.1% (-6.2% to -4.0%) | 6581 (404) | -5.0% (-5.3% to -4.8%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 22922 | 21859 (318) | 66% | 66% | -4.5% (-5.7% to -3.4%) | 4952 (337) | -6.4% (-6.7% to -6.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 21846 | 20757 (318) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 4044 (367) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 21733 | 20757 (318) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 3947 (291) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 21835 | 20747 (318) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 4031 (366) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 20623 | 19669 (317) | 66% | 67% | -5.9% (-7.3% to -4.6%) | 3017 (316) | -8.0% (-8.4% to -7.6%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 19596 | 18706 (311) | 68% | 68% | -5.8% (-7.1% to -4.5%) | 2112 (290) | -11.5% (-11.8% to -11.1%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 17396 | 16806 (318) | 65% | 64% | -3.5% (-4.7% to -2.3%) | 4800 (291) | -5.2% (-5.5% to -5.0%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 16320 | 15453 (314) | 69% | 69% | -5.5% (-6.7% to -4.3%) | 1621 (357) | -9.4% (-9.8% to -9.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 16514 | 15239 (286) | 66% | 66% | -4.2% (-5.5% to -3.0%) | 3946 (341) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 13323 | 12654 (318) | 64% | 64% | -5.4% (-6.8% to -4.0%) | 3885 (345) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 12607 | 12039 (305) | 71% | 71% | -5.3% (-6.7% to -4.0%) | 640 (238) | -9.5% (-10.3% to -8.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 9246 | 8718 (318) | 62% | 62% | -5.5% (-7.1% to -4.0%) | 3411 (367) | -8.7% (-8.9% to -8.4%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 8470 | 8053 (291) | 73% | 73% | -5.4% (-6.8% to -4.0%) | 161 (115) | -8.0% (-9.6% to -6.5%) | -0.1% (-0.6% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 8993 | 7780 (313) | 64% | 65% | -6.5% (-8.4% to -4.7%) | 3058 (401) | -3.7% (-4.2% to -3.2%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7497 | 7052 (311) | 63% | 63% | -4.4% (-6.1% to -2.8%) | 2779 (361) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5647 | 5418 (318) | 62% | 61% | -4.7% (-6.6% to -2.9%) | 2532 (295) | -8.2% (-8.4% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4902 | 4662 (317) | 57% | 55% | +2.1% (-0.7% to +4.8%) | 4126 (329) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4661 | 4474 (317) | 65% | 64% | -3.5% (-5.2% to -1.7%) | 879 (257) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4661 | 4474 (317) | 65% | 64% | -3.5% (-5.2% to -1.7%) | 879 (257) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3989 | 3847 (315) | 62% | 63% | -4.6% (-6.7% to -2.6%) | 1339 (282) | -5.1% (-5.5% to -4.8%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3989 | 3847 (315) | 62% | 63% | -4.6% (-6.7% to -2.6%) | 1339 (282) | -5.1% (-5.5% to -4.8%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3911 | 3744 (318) | 62% | 63% | -5.7% (-7.6% to -3.7%) | 2392 (288) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3911 | 3744 (318) | 62% | 63% | -5.7% (-7.6% to -3.7%) | 2392 (288) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4263 | 3567 (315) | 49% | 49% | +0.4% (-3.1% to +3.6%) | 3576 (378) | -0.1% (-0.4% to +0.2%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3277 | 3169 (315) | 51% | 50% | +2.3% (-1.9% to +5.9%) | 2755 (289) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3269 | 3162 (315) | 51% | 50% | +2.1% (-1.8% to +5.8%) | 2745 (288) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3269 | 3162 (315) | 51% | 50% | +2.1% (-1.8% to +5.8%) | 2745 (288) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3072 | 2936 (312) | 65% | 65% | -3.8% (-5.8% to -1.8%) | 503 (212) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3072 | 2936 (312) | 65% | 65% | -3.8% (-5.8% to -1.8%) | 503 (212) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2905 | 2765 (317) | 63% | 62% | -1.9% (-4.3% to +0.6%) | 1298 (283) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2905 | 2765 (317) | 63% | 62% | -1.9% (-4.3% to +0.6%) | 1298 (283) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3467 | 2727 (303) | 53% | 54% | -3.6% (-6.7% to -0.4%) | 2906 (366) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2625 | 2546 (300) | 52% | 51% | +4.3% (+0.2% to +8.5%) | 2181 (274) | -1.8% (-2.1% to -1.6%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2461 | 2354 (290) | 67% | 68% | -7.0% (-9.2% to -4.6%) | 43 (31) | -22.6% (-24.8% to -20.4%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2461 | 2354 (290) | 67% | 68% | -7.0% (-9.2% to -4.6%) | 43 (31) | -22.6% (-24.8% to -20.4%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2403 | 2313 (304) | 53% | 53% | +2.1% (-2.1% to +6.1%) | 1973 (292) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2378 | 2295 (202) | 60% | 61% | -5.7% (-8.7% to -2.8%) | 1133 (204) | -3.5% (-3.8% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2097 | 2025 (304) | 53% | 53% | +1.8% (-2.7% to +6.3%) | 1700 (284) | -2.4% (-2.5% to -2.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2024 | 1924 (291) | 69% | 68% | -4.8% (-7.3% to -2.4%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2024 | 1924 (291) | 69% | 68% | -4.8% (-7.3% to -2.4%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1916 | 1796 (313) | 66% | 62% | -0.2% (-3.6% to +2.9%) | 1633 (307) | -6.5% (-6.7% to -6.4%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1844 | 1760 (298) | 67% | 68% | -7.0% (-9.9% to -4.2%) | 113 (82) | -10.2% (-12.2% to -8.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1844 | 1760 (298) | 67% | 68% | -7.0% (-9.9% to -4.2%) | 113 (82) | -10.2% (-12.2% to -8.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2325 | 1690 (309) | 45% | 46% | -1.4% (-6.0% to +3.2%) | 2005 (373) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1540 | 1474 (184) | 57% | 54% | +5.8% (+1.7% to +10.2%) | 1277 (164) | -2.6% (-2.9% to -2.4%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1508 | 1413 (303) | 45% | 46% | -0.8% (-5.8% to +4.1%) | 1334 (302) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1274 | 667 (246) | 43% | 48% | -5.5% (-12.7% to +1.5%) | 1069 (317) | +3.9% (+3.3% to +4.6%) | -1.6% (-2.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 689 | 667 (246) | 43% | 48% | -5.5% (-12.7% to +1.5%) | 602 (225) | +1.5% (+1.1% to +1.9%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 644 | 616 (212) | 45% | 49% | -6.9% (-15.5% to +1.3%) | 564 (197) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 795 | 598 (239) | 44% | 48% | -5.6% (-12.5% to +1.9%) | 685 (286) | +1.8% (+1.4% to +2.1%) | -1.1% (-1.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 432 | 409 (196) | 68% | 63% | +3.9% (-2.7% to +10.6%) | 369 (179) | -5.7% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 432 | 409 (196) | 68% | 63% | +3.9% (-2.7% to +10.6%) | 369 (179) | -5.7% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 383 | 347 (179) | 41% | 46% | -8.0% (-18.8% to +3.7%) | 341 (180) | +2.2% (+1.6% to +2.8%) | -2.0% (-2.6% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 361 | 320 (166) | 47% | 50% | -2.8% (-12.7% to +7.2%) | 312 (175) | +1.7% (+0.6% to +3.2%) | -1.8% (-3.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 273 | 262 (166) | 60% | 57% | +6.5% (-3.0% to +15.7%) | 231 (153) | -2.1% (-2.6% to -1.5%) | -0.8% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 261 | 255 (166) | 62% | 68% | -11.0% (-20.9% to -1.8%) | 234 (153) | -3.6% (-4.1% to -3.0%) | -0.2% (-0.7% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 335 | 255 (166) | 62% | 68% | -11.0% (-20.9% to -1.8%) | 300 (211) | -3.5% (-3.9% to -3.0%) | +0.1% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 181 | 140 (93) | 57% | 68% | -18.6% (-31.0% to -5.3%) | 167 (119) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 181 | 140 (93) | 57% | 68% | -18.6% (-31.0% to -5.3%) | 167 (119) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 131 | 118 (82) | 70% | 62% | +6.2% (-6.4% to +18.4%) | 107 (73) | -5.3% (-5.8% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 131 | 118 (82) | 70% | 62% | +6.2% (-6.4% to +18.4%) | 107 (73) | -5.3% (-5.8% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 153 | 115 (73) | 68% | 67% | -1.9% (-15.9% to +12.6%) | 132 (92) | -3.4% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 155 | 115 (73) | 68% | 67% | -1.9% (-15.9% to +12.6%) | 134 (94) | -3.3% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 161 | 103 (83) | 35% | 38% | -5.3% (-26.2% to +16.5%) | 138 (111) | +4.0% (+3.3% to +4.9%) | +0.7% (-0.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 482 | 72 (49) | 43% | 48% | -3.2% (-27.4% to +20.9%) | 387 (137) | +7.7% (+6.3% to +9.3%) | -2.5% (-4.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 292 | 0 (0) | – | – | – (–) | 219 (81) | +7.5% (+6.2% to +9.0%) | -1.1% (-2.4% to +0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 170 | 0 (0) | – | – | – (–) | 141 (69) | +6.3% (+5.4% to +7.2%) | -1.4% (-2.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 88 | 0 (0) | – | – | – (–) | 73 (52) | -5.5% (-6.1% to -5.0%) | -0.6% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 528 | 0 (0) | – | – | – (–) | 414 (86) | +7.0% (+6.2% to +7.9%) | -1.1% (-1.9% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 572 | 0 (0) | – | – | – (–) | 454 (86) | +6.5% (+5.8% to +7.4%) | -1.4% (-2.0% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 528 | 0 (0) | – | – | – (–) | 414 (86) | +7.0% (+6.2% to +7.9%) | -1.1% (-1.9% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 660 | 0 (0) | – | – | – (–) | 527 (86) | +4.9% (+4.1% to +5.7%) | -1.2% (-1.8% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 528 | 0 (0) | – | – | – (–) | 414 (86) | +7.0% (+6.2% to +7.9%) | -1.1% (-1.9% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| sport = nfl, stat/market = moneyline | 49 | 0 (0) | – | – | – (–) | 42 (34) | -3.7% (-4.3% to -3.1%) | -0.4% (-0.8% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 37 | 0 (0) | – | – | – (–) | 31 (23) | -3.2% (-5.2% to -1.5%) | -2.5% (-3.6% to -1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 38 | 0 (0) | – | – | – (–) | 37 (27) | +7.3% (-2.2% to +20.0%) | -8.2% (-23.4% to +3.2%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 528 | 0 (0) | – | – | – (–) | 414 (86) | +7.0% (+6.2% to +7.9%) | -1.1% (-1.9% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| stat/market = receptions | 37 | 0 (0) | – | – | – (–) | 31 (23) | -3.2% (-5.2% to -1.5%) | -2.5% (-3.6% to -1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
