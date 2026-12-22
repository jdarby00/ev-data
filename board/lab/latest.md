# Research lab report

Built 2026-12-22T19:37:13Z UTC from 25123 logged code candidates (23190 settled, 7795 with a close, 401 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 19550, ROI -5.1%; CLV n 4006 over 364 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 630, ROI -6.5%; CLV n 1066 over 315 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3010, ROI +1.1%; CLV n 2723 over 285 games, -1.7%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 23190, ROI -4.3%; CLV n 7231 over 288 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 527 over 86 games, +4.9%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 8224, ROI -5.0%; CLV n 3383 over 364 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +5.2%; CLV n 229 over 152 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 11326, ROI -5.1%; CLV n 630 over 236 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 244, ROI -9.8%; CLV n 300 over 211 games, -3.5%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2609, ROI -1.9%; CLV n 1288 over 280 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3545, ROI -5.8%; CLV n 2368 over 285 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4220, ROI -3.7%; CLV n 870 over 254 games, -3.7%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3613, ROI -3.8%; CLV n 1329 over 279 games, -5.1%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 386, ROI +3.8%; CLV n 366 over 177 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 109, ROI +8.2%; CLV n 106 over 72 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2778, ROI -3.8%; CLV n 499 over 210 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1658, ROI -6.6%; CLV n 112 over 81 games, -10.0%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1806, ROI -4.9%; CLV n 17 over 15 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2222, ROI -6.4%; CLV n 42 over 30 games, -22.4%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 136, ROI -16.2%; CLV n 167 over 119 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4413, ROI +1.6%; CLV n 4091 over 326 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 18533, ROI -5.6%; CLV n 2989 over 313 games, -8.0%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 108, ROI -1.9%; CLV n 134 over 94 games, -3.3%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 20604, ROI -4.4%; CLV n 4906 over 334 games, -6.4%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2586, ROI -3.7%; CLV n 2889 over 363 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 14540, ROI -5.2%; CLV n 1604 over 354 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1931, ROI +0.4%; CLV n 1688 over 281 games, -2.3%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1600, ROI -1.9%; CLV n 1994 over 370 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5119, ROI -4.1%; CLV n 2509 over 292 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 11916, ROI -5.0%; CLV n 3848 over 342 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2206, ROI +0.8%; CLV n 1958 over 289 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 97, ROI -4.8%; CLV n 137 over 110 games, +4.1%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 219 over 81 games, +7.5%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 141 over 69 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 7584, ROI -5.1%; CLV n 160 over 114 games, -7.8%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 19538, ROI -5.1%; CLV n 3992 over 363 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 563, ROI -6.7%; CLV n 682 over 284 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3019, ROI +1.3%; CLV n 2734 over 286 games, -1.7%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 70, ROI -3.2%; CLV n 387 over 137 games, +7.7%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2278, ROI -6.0%; CLV n 1130 over 203 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 14311, ROI -4.0%; CLV n 3910 over 338 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 6601, ROI -4.4%; CLV n 2755 over 358 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7408, ROI -6.4%; CLV n 3043 over 398 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 15782, ROI -3.3%; CLV n 4752 over 288 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 21795, ROI -4.9%; CLV n 6529 over 401 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1395, ROI +4.7%; CLV n 1266 over 161 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 630, ROI -6.5%; CLV n 599 over 223 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3010, ROI +1.1%; CLV n 2723 over 285 games, -1.7%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 19550, ROI -5.1%; CLV n 3909 over 288 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 454 over 86 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 73 over 52 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 136, ROI -16.2%; CLV n 167 over 119 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 308, ROI -3.1%; CLV n 310 over 173 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 322, ROI -9.8%; CLV n 340 over 179 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2414, ROI +3.2%; CLV n 2165 over 271 games, -1.8%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 596, ROI -7.1%; CLV n 558 over 194 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1691, ROI +0.3%; CLV n 1616 over 304 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 108, ROI -1.9%; CLV n 132 over 92 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 17615, ROI -5.5%; CLV n 2091 over 287 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2609, ROI -1.9%; CLV n 1288 over 280 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3545, ROI -5.8%; CLV n 2368 over 285 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4220, ROI -3.7%; CLV n 870 over 254 games, -3.7%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3613, ROI -3.8%; CLV n 1329 over 279 games, -5.1%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 386, ROI +3.8%; CLV n 366 over 177 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 244, ROI -9.8%; CLV n 234 over 153 games, -3.6%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 109, ROI +8.2%; CLV n 106 over 72 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2778, ROI -3.8%; CLV n 499 over 210 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1658, ROI -6.6%; CLV n 112 over 81 games, -10.0%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 414 over 86 games, +7.0%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 42 over 34 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1806, ROI -4.9%; CLV n 17 over 15 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2222, ROI -6.4%; CLV n 42 over 30 games, -22.4%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 25123 | 23190 (300) | 65% | 64% | -4.3% (-5.3% to -3.3%) | 7795 (401) | -4.6% (-4.9% to -4.4%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 24425 | 23190 (300) | 65% | 64% | -4.3% (-5.3% to -3.3%) | 7231 (288) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 23666 | 21795 (299) | 65% | 65% | -4.9% (-6.0% to -3.8%) | 6529 (401) | -5.0% (-5.3% to -4.7%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 21795 | 20604 (300) | 66% | 66% | -4.4% (-5.5% to -3.3%) | 4906 (334) | -6.4% (-6.7% to -6.2%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 20765 | 19550 (300) | 68% | 67% | -5.1% (-6.2% to -3.9%) | 4006 (364) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 20652 | 19550 (300) | 68% | 67% | -5.1% (-6.2% to -3.9%) | 3909 (288) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 20753 | 19538 (300) | 68% | 67% | -5.1% (-6.2% to -3.9%) | 3992 (363) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 19603 | 18533 (299) | 67% | 67% | -5.6% (-7.0% to -4.3%) | 2989 (313) | -8.0% (-8.4% to -7.6%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 18624 | 17615 (293) | 68% | 68% | -5.5% (-6.8% to -4.1%) | 2091 (287) | -11.5% (-11.8% to -11.1%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 16488 | 15782 (300) | 65% | 64% | -3.3% (-4.6% to -2.1%) | 4752 (288) | -5.2% (-5.4% to -5.0%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 15500 | 14540 (296) | 69% | 69% | -5.2% (-6.5% to -4.0%) | 1604 (354) | -9.4% (-9.8% to -9.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 15721 | 14311 (268) | 66% | 66% | -4.0% (-5.2% to -2.7%) | 3910 (338) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 12668 | 11916 (300) | 64% | 64% | -5.0% (-6.4% to -3.6%) | 3848 (342) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 11973 | 11326 (287) | 71% | 71% | -5.1% (-6.4% to -3.8%) | 630 (236) | -9.4% (-10.2% to -8.8%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 8799 | 8224 (300) | 63% | 62% | -5.0% (-6.7% to -3.5%) | 3383 (364) | -8.7% (-8.9% to -8.4%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 8044 | 7584 (273) | 73% | 73% | -5.1% (-6.5% to -3.7%) | 160 (114) | -7.8% (-9.4% to -6.4%) | -0.1% (-0.6% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 8635 | 7408 (296) | 64% | 65% | -6.4% (-8.3% to -4.5%) | 3043 (398) | -3.7% (-4.1% to -3.2%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7043 | 6601 (293) | 63% | 63% | -4.4% (-6.2% to -2.8%) | 2755 (358) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5382 | 5119 (300) | 62% | 61% | -4.1% (-6.0% to -2.2%) | 2509 (292) | -8.2% (-8.4% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4667 | 4413 (299) | 57% | 55% | +1.6% (-1.2% to +4.5%) | 4091 (326) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4430 | 4220 (299) | 64% | 64% | -3.7% (-5.5% to -1.9%) | 870 (254) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4430 | 4220 (299) | 64% | 64% | -3.7% (-5.5% to -1.9%) | 870 (254) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3773 | 3613 (297) | 63% | 62% | -3.8% (-5.9% to -1.8%) | 1329 (279) | -5.1% (-5.5% to -4.7%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3773 | 3613 (297) | 63% | 62% | -3.8% (-5.9% to -1.8%) | 1329 (279) | -5.1% (-5.5% to -4.7%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3728 | 3545 (300) | 62% | 63% | -5.8% (-7.8% to -3.8%) | 2368 (285) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3728 | 3545 (300) | 62% | 63% | -5.8% (-7.8% to -3.8%) | 2368 (285) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4089 | 3390 (297) | 48% | 49% | -0.6% (-4.3% to +2.9%) | 3553 (375) | -0.1% (-0.3% to +0.2%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3129 | 3019 (297) | 51% | 50% | +1.3% (-2.8% to +5.2%) | 2734 (286) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3120 | 3010 (297) | 50% | 50% | +1.1% (-2.9% to +5.0%) | 2723 (285) | -1.7% (-1.9% to -1.5%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3120 | 3010 (297) | 50% | 50% | +1.1% (-2.9% to +5.0%) | 2723 (285) | -1.7% (-1.9% to -1.5%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2938 | 2778 (294) | 65% | 65% | -3.8% (-5.9% to -1.8%) | 499 (210) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2938 | 2778 (294) | 65% | 65% | -3.8% (-5.9% to -1.8%) | 499 (210) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2764 | 2609 (299) | 63% | 62% | -1.9% (-4.5% to +0.5%) | 1288 (280) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2764 | 2609 (299) | 63% | 62% | -1.9% (-4.5% to +0.5%) | 1288 (280) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3328 | 2586 (285) | 53% | 54% | -3.7% (-6.9% to -0.5%) | 2889 (363) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2499 | 2414 (283) | 52% | 51% | +3.2% (-1.0% to +7.4%) | 2165 (271) | -1.8% (-2.0% to -1.6%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2359 | 2278 (198) | 60% | 61% | -6.0% (-8.9% to -3.0%) | 1130 (203) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2341 | 2222 (272) | 68% | 68% | -6.4% (-8.6% to -4.0%) | 42 (30) | -22.4% (-24.5% to -20.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2341 | 2222 (272) | 68% | 68% | -6.4% (-8.6% to -4.0%) | 42 (30) | -22.4% (-24.5% to -20.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2301 | 2206 (287) | 52% | 53% | +0.8% (-3.5% to +5.0%) | 1958 (289) | -2.1% (-2.2% to -1.9%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2006 | 1931 (287) | 52% | 53% | +0.4% (-4.2% to +5.1%) | 1688 (281) | -2.3% (-2.5% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1918 | 1806 (273) | 69% | 68% | -4.9% (-7.6% to -2.4%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1918 | 1806 (273) | 69% | 68% | -4.9% (-7.6% to -2.4%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1818 | 1691 (295) | 66% | 62% | +0.3% (-3.3% to +3.6%) | 1616 (304) | -6.5% (-6.7% to -6.3%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1749 | 1658 (280) | 67% | 68% | -6.6% (-9.6% to -3.7%) | 112 (81) | -10.0% (-12.1% to -8.1%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1749 | 1658 (280) | 67% | 68% | -6.6% (-9.6% to -3.7%) | 112 (81) | -10.0% (-12.1% to -8.1%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2235 | 1600 (291) | 44% | 46% | -1.9% (-6.5% to +2.8%) | 1994 (370) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1457 | 1395 (172) | 56% | 53% | +4.7% (+0.5% to +9.1%) | 1266 (161) | -2.6% (-2.9% to -2.4%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1432 | 1337 (285) | 45% | 46% | -1.5% (-6.3% to +3.5%) | 1325 (299) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1238 | 630 (232) | 43% | 48% | -6.5% (-14.0% to +0.5%) | 1066 (315) | +3.9% (+3.3% to +4.6%) | -1.6% (-2.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 653 | 630 (232) | 43% | 48% | -6.5% (-14.0% to +0.5%) | 599 (223) | +1.5% (+1.1% to +1.9%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 621 | 596 (204) | 45% | 49% | -7.1% (-15.5% to +1.2%) | 558 (194) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 761 | 563 (225) | 43% | 48% | -6.7% (-14.0% to +1.1%) | 682 (284) | +1.8% (+1.4% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 411 | 386 (185) | 69% | 63% | +3.8% (-2.8% to +10.8%) | 366 (177) | -5.7% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 411 | 386 (185) | 69% | 63% | +3.8% (-2.8% to +10.8%) | 366 (177) | -5.7% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 358 | 322 (166) | 40% | 46% | -9.8% (-20.8% to +2.1%) | 340 (179) | +2.2% (+1.6% to +2.8%) | -2.0% (-2.6% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 350 | 308 (158) | 46% | 50% | -3.1% (-13.0% to +7.2%) | 310 (173) | +1.7% (+0.6% to +3.2%) | -1.8% (-3.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 262 | 250 (158) | 59% | 57% | +5.2% (-5.0% to +14.5%) | 229 (152) | -2.1% (-2.6% to -1.5%) | -0.8% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 250 | 244 (159) | 63% | 68% | -9.8% (-19.6% to -0.5%) | 234 (153) | -3.6% (-4.1% to -3.0%) | -0.2% (-0.7% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 324 | 244 (159) | 63% | 68% | -9.8% (-19.6% to -0.5%) | 300 (211) | -3.5% (-3.9% to -3.0%) | +0.1% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 177 | 136 (90) | 59% | 68% | -16.2% (-28.9% to -3.5%) | 167 (119) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 177 | 136 (90) | 59% | 68% | -16.2% (-28.9% to -3.5%) | 167 (119) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 123 | 109 (75) | 72% | 62% | +8.2% (-5.0% to +20.7%) | 106 (72) | -5.3% (-5.8% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 123 | 109 (75) | 72% | 62% | +8.2% (-5.0% to +20.7%) | 106 (72) | -5.3% (-5.8% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 146 | 108 (69) | 68% | 67% | -1.9% (-16.0% to +11.7%) | 132 (92) | -3.4% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 148 | 108 (69) | 68% | 67% | -1.9% (-16.0% to +11.7%) | 134 (94) | -3.3% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 154 | 97 (79) | 35% | 38% | -4.8% (-27.7% to +19.2%) | 137 (110) | +4.1% (+3.3% to +4.9%) | +0.7% (-0.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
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
