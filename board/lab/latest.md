# Research lab report

Built 2026-12-23T19:37:22Z UTC from 25948 logged code candidates (23433 settled, 7858 with a close, 404 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 19764, ROI -5.0%; CLV n 4044 over 367 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 633, ROI -7.0%; CLV n 1069 over 317 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3036, ROI +1.1%; CLV n 2745 over 288 games, -1.7%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 23433, ROI -4.2%; CLV n 7294 over 291 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 527 over 86 games, +4.9%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 8308, ROI -5.0%; CLV n 3411 over 367 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 252, ROI +5.1%; CLV n 231 over 153 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 11456, ROI -5.0%; CLV n 640 over 238 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 244, ROI -9.8%; CLV n 300 over 211 games, -3.5%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2636, ROI -2.0%; CLV n 1298 over 283 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3579, ROI -5.9%; CLV n 2392 over 288 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4265, ROI -3.5%; CLV n 879 over 257 games, -3.7%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3652, ROI -3.8%; CLV n 1339 over 282 games, -5.1%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 389, ROI +3.7%; CLV n 369 over 179 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 110, ROI +7.2%; CLV n 107 over 73 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2812, ROI -3.8%; CLV n 503 over 212 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1673, ROI -6.3%; CLV n 113 over 82 games, -10.2%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1830, ROI -4.6%; CLV n 17 over 15 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2243, ROI -6.2%; CLV n 43 over 31 games, -22.6%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 136, ROI -16.2%; CLV n 167 over 119 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4455, ROI +1.5%; CLV n 4126 over 329 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 18734, ROI -5.5%; CLV n 3017 over 316 games, -8.0%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 108, ROI -1.9%; CLV n 134 over 94 games, -3.3%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 20826, ROI -4.3%; CLV n 4952 over 337 games, -6.4%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2607, ROI -3.8%; CLV n 2906 over 366 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 14698, ROI -5.1%; CLV n 1621 over 357 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1944, ROI +0.3%; CLV n 1700 over 284 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1614, ROI -2.1%; CLV n 2005 over 373 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5177, ROI -4.1%; CLV n 2532 over 295 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 12052, ROI -4.9%; CLV n 3885 over 345 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2222, ROI +0.7%; CLV n 1973 over 292 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 98, ROI -5.8%; CLV n 138 over 111 games, +4.0%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 219 over 81 games, +7.5%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 141 over 69 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 7662, ROI -5.0%; CLV n 161 over 115 games, -8.0%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 19753, ROI -5.0%; CLV n 4031 over 366 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 566, ROI -7.2%; CLV n 685 over 286 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3044, ROI +1.2%; CLV n 2755 over 289 games, -1.7%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 70, ROI -3.2%; CLV n 387 over 137 games, +7.7%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2284, ROI -6.0%; CLV n 1133 over 204 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 14490, ROI -3.9%; CLV n 3946 over 341 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 6659, ROI -4.4%; CLV n 2779 over 361 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7462, ROI -6.5%; CLV n 3058 over 401 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 15971, ROI -3.2%; CLV n 4800 over 291 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 22026, ROI -4.8%; CLV n 6581 over 404 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1407, ROI +4.4%; CLV n 1277 over 164 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 633, ROI -7.0%; CLV n 602 over 225 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3036, ROI +1.1%; CLV n 2745 over 288 games, -1.7%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 19764, ROI -5.0%; CLV n 3947 over 291 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 454 over 86 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 73 over 52 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 136, ROI -16.2%; CLV n 167 over 119 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 310, ROI -3.8%; CLV n 312 over 175 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 323, ROI -10.0%; CLV n 341 over 180 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2436, ROI +3.1%; CLV n 2181 over 274 games, -1.8%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 600, ROI -7.1%; CLV n 564 over 197 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1709, ROI +0.1%; CLV n 1633 over 307 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 108, ROI -1.9%; CLV n 132 over 92 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 17811, ROI -5.4%; CLV n 2112 over 290 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2636, ROI -2.0%; CLV n 1298 over 283 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3579, ROI -5.9%; CLV n 2392 over 288 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4265, ROI -3.5%; CLV n 879 over 257 games, -3.7%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3652, ROI -3.8%; CLV n 1339 over 282 games, -5.1%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 389, ROI +3.7%; CLV n 369 over 179 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 244, ROI -9.8%; CLV n 234 over 153 games, -3.6%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 110, ROI +7.2%; CLV n 107 over 73 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2812, ROI -3.8%; CLV n 503 over 212 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1673, ROI -6.3%; CLV n 113 over 82 games, -10.2%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 42 over 34 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1830, ROI -4.6%; CLV n 17 over 15 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2243, ROI -6.2%; CLV n 43 over 31 games, -22.6%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 25948 | 23433 (303) | 65% | 64% | -4.2% (-5.2% to -3.3%) | 7858 (404) | -4.6% (-4.9% to -4.4%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 25250 | 23433 (303) | 65% | 64% | -4.2% (-5.2% to -3.3%) | 7294 (291) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 24478 | 22026 (302) | 65% | 65% | -4.8% (-5.9% to -3.7%) | 6581 (404) | -5.0% (-5.3% to -4.8%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 22557 | 20826 (303) | 66% | 66% | -4.3% (-5.5% to -3.2%) | 4952 (337) | -6.4% (-6.7% to -6.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 21520 | 19764 (303) | 68% | 67% | -5.0% (-6.2% to -3.8%) | 4044 (367) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 21407 | 19764 (303) | 68% | 67% | -5.0% (-6.2% to -3.8%) | 3947 (291) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 21509 | 19753 (303) | 68% | 67% | -5.0% (-6.2% to -3.9%) | 4031 (366) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 20303 | 18734 (302) | 67% | 67% | -5.5% (-6.9% to -4.2%) | 3017 (316) | -8.0% (-8.4% to -7.6%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 19309 | 17811 (296) | 68% | 68% | -5.4% (-6.7% to -4.0%) | 2112 (290) | -11.5% (-11.8% to -11.1%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 17090 | 15971 (303) | 65% | 64% | -3.2% (-4.5% to -2.0%) | 4800 (291) | -5.2% (-5.5% to -5.0%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 16088 | 14698 (299) | 70% | 69% | -5.1% (-6.4% to -3.9%) | 1621 (357) | -9.4% (-9.8% to -9.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 16482 | 14490 (271) | 66% | 66% | -3.9% (-5.1% to -2.6%) | 3946 (341) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 13125 | 12052 (303) | 64% | 64% | -4.9% (-6.4% to -3.5%) | 3885 (345) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 12415 | 11456 (290) | 71% | 71% | -5.0% (-6.3% to -3.6%) | 640 (238) | -9.5% (-10.3% to -8.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 9112 | 8308 (303) | 63% | 62% | -5.0% (-6.6% to -3.5%) | 3411 (367) | -8.7% (-8.9% to -8.4%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 8342 | 7662 (276) | 73% | 73% | -5.0% (-6.3% to -3.7%) | 161 (115) | -8.0% (-9.6% to -6.5%) | -0.1% (-0.6% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 8858 | 7462 (298) | 64% | 65% | -6.5% (-8.3% to -4.5%) | 3058 (401) | -3.7% (-4.2% to -3.2%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7101 | 6659 (296) | 63% | 63% | -4.4% (-6.1% to -2.8%) | 2779 (361) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5551 | 5177 (303) | 62% | 61% | -4.1% (-5.9% to -2.1%) | 2532 (295) | -8.2% (-8.4% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4785 | 4455 (302) | 57% | 55% | +1.5% (-1.4% to +4.3%) | 4126 (329) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4564 | 4265 (302) | 65% | 64% | -3.5% (-5.3% to -1.7%) | 879 (257) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4564 | 4265 (302) | 65% | 64% | -3.5% (-5.3% to -1.7%) | 879 (257) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3910 | 3652 (300) | 63% | 62% | -3.8% (-5.9% to -1.9%) | 1339 (282) | -5.1% (-5.5% to -4.8%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3910 | 3652 (300) | 63% | 62% | -3.8% (-5.9% to -1.9%) | 1339 (282) | -5.1% (-5.5% to -4.8%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3853 | 3579 (303) | 62% | 63% | -5.9% (-7.9% to -3.9%) | 2392 (288) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3853 | 3579 (303) | 62% | 63% | -5.9% (-7.9% to -3.9%) | 2392 (288) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4156 | 3417 (300) | 48% | 49% | -0.7% (-4.3% to +2.8%) | 3576 (378) | -0.1% (-0.4% to +0.2%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3189 | 3044 (300) | 51% | 50% | +1.2% (-2.9% to +5.1%) | 2755 (289) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3181 | 3036 (300) | 50% | 50% | +1.1% (-2.8% to +4.8%) | 2745 (288) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3181 | 3036 (300) | 50% | 50% | +1.1% (-2.8% to +4.8%) | 2745 (288) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3026 | 2812 (297) | 65% | 65% | -3.8% (-5.9% to -1.8%) | 503 (212) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3026 | 2812 (297) | 65% | 65% | -3.8% (-5.9% to -1.8%) | 503 (212) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2853 | 2636 (302) | 63% | 62% | -2.0% (-4.5% to +0.5%) | 1298 (283) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2853 | 2636 (302) | 63% | 62% | -2.0% (-4.5% to +0.5%) | 1298 (283) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3391 | 2607 (288) | 53% | 54% | -3.8% (-6.9% to -0.7%) | 2906 (366) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2551 | 2436 (286) | 52% | 51% | +3.1% (-1.3% to +7.3%) | 2181 (274) | -1.8% (-2.1% to -1.6%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2365 | 2284 (199) | 60% | 61% | -6.0% (-8.9% to -2.9%) | 1133 (204) | -3.5% (-3.8% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2421 | 2243 (275) | 68% | 68% | -6.2% (-8.5% to -3.9%) | 43 (31) | -22.6% (-24.8% to -20.4%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2421 | 2243 (275) | 68% | 68% | -6.2% (-8.5% to -3.9%) | 43 (31) | -22.6% (-24.8% to -20.4%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2333 | 2222 (289) | 52% | 53% | +0.7% (-3.6% to +4.8%) | 1973 (292) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2035 | 1944 (289) | 52% | 53% | +0.3% (-4.3% to +4.9%) | 1700 (284) | -2.4% (-2.5% to -2.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1995 | 1830 (276) | 69% | 69% | -4.6% (-7.1% to -2.1%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1995 | 1830 (276) | 69% | 69% | -4.6% (-7.1% to -2.1%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1881 | 1709 (298) | 66% | 62% | +0.1% (-3.5% to +3.4%) | 1633 (307) | -6.5% (-6.7% to -6.4%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1817 | 1673 (283) | 68% | 68% | -6.3% (-9.3% to -3.5%) | 113 (82) | -10.2% (-12.2% to -8.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1817 | 1673 (283) | 68% | 68% | -6.3% (-9.3% to -3.5%) | 113 (82) | -10.2% (-12.2% to -8.2%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2274 | 1614 (294) | 44% | 46% | -2.1% (-6.7% to +2.5%) | 2005 (373) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1470 | 1407 (174) | 56% | 54% | +4.4% (+0.1% to +8.8%) | 1277 (164) | -2.6% (-2.9% to -2.4%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1467 | 1349 (288) | 45% | 46% | -1.6% (-6.5% to +3.5%) | 1334 (302) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1247 | 633 (234) | 43% | 48% | -7.0% (-13.9% to -0.1%) | 1069 (317) | +3.9% (+3.3% to +4.6%) | -1.6% (-2.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 662 | 633 (234) | 43% | 48% | -7.0% (-13.9% to -0.1%) | 602 (225) | +1.5% (+1.1% to +1.9%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 630 | 600 (206) | 45% | 49% | -7.1% (-15.7% to +1.2%) | 564 (197) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 770 | 566 (227) | 43% | 48% | -7.2% (-14.5% to +0.5%) | 685 (286) | +1.8% (+1.4% to +2.1%) | -1.1% (-1.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 424 | 389 (187) | 69% | 63% | +3.7% (-3.0% to +10.6%) | 369 (179) | -5.7% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 424 | 389 (187) | 69% | 63% | +3.7% (-3.0% to +10.6%) | 369 (179) | -5.7% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 364 | 323 (167) | 40% | 46% | -10.0% (-20.8% to +1.7%) | 341 (180) | +2.2% (+1.6% to +2.8%) | -2.0% (-2.6% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 353 | 310 (160) | 46% | 50% | -3.8% (-14.1% to +6.6%) | 312 (175) | +1.7% (+0.6% to +3.2%) | -1.8% (-3.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 265 | 252 (159) | 59% | 57% | +5.1% (-4.8% to +14.6%) | 231 (153) | -2.1% (-2.6% to -1.5%) | -0.8% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 257 | 244 (159) | 63% | 68% | -9.8% (-19.6% to -0.5%) | 234 (153) | -3.6% (-4.1% to -3.0%) | -0.2% (-0.7% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 331 | 244 (159) | 63% | 68% | -9.8% (-19.6% to -0.5%) | 300 (211) | -3.5% (-3.9% to -3.0%) | +0.1% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 180 | 136 (90) | 59% | 68% | -16.2% (-28.9% to -3.5%) | 167 (119) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 180 | 136 (90) | 59% | 68% | -16.2% (-28.9% to -3.5%) | 167 (119) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 130 | 110 (76) | 71% | 62% | +7.2% (-5.6% to +19.4%) | 107 (73) | -5.3% (-5.8% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 130 | 110 (76) | 71% | 62% | +7.2% (-5.6% to +19.4%) | 107 (73) | -5.3% (-5.8% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 150 | 108 (69) | 68% | 67% | -1.9% (-16.0% to +11.7%) | 132 (92) | -3.4% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 152 | 108 (69) | 68% | 67% | -1.9% (-16.0% to +11.7%) | 134 (94) | -3.3% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 157 | 98 (80) | 35% | 38% | -5.8% (-28.8% to +17.3%) | 138 (111) | +4.0% (+3.3% to +4.9%) | +0.7% (-0.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 480 | 70 (47) | 43% | 48% | -3.2% (-28.2% to +21.0%) | 387 (137) | +7.7% (+6.3% to +9.3%) | -2.5% (-4.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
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
