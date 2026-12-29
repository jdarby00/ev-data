# Research lab report

Built 2026-12-29T19:37:52Z UTC from 29060 logged code candidates (26655 settled, 8863 with a close, 464 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 22544, ROI -5.3%; CLV n 4575 over 424 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 714, ROI -3.9%; CLV n 1201 over 362 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3397, ROI +2.0%; CLV n 3087 over 331 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 26655, ROI -4.3%; CLV n 8225 over 335 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 600 over 101 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 9450, ROI -5.5%; CLV n 3837 over 424 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 285, ROI +6.1%; CLV n 260 over 171 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 13094, ROI -5.1%; CLV n 745 over 275 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 281, ROI -9.7%; CLV n 345 over 240 games, -3.3%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2971, ROI -2.0%; CLV n 1446 over 326 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4016, ROI -5.4%; CLV n 2669 over 331 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4840, ROI -3.2%; CLV n 994 over 295 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4204, ROI -4.6%; CLV n 1531 over 324 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 448, ROI +2.8%; CLV n 428 over 206 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 125, ROI +4.8%; CLV n 122 over 83 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3189, ROI -4.5%; CLV n 565 over 241 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1914, ROI -6.5%; CLV n 131 over 95 games, -10.3%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2095, ROI -3.9%; CLV n 21 over 19 games, -20.4%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2572, ROI -6.4%; CLV n 47 over 35 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 155, ROI -17.4%; CLV n 190 over 135 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5022, ROI +2.0%; CLV n 4683 over 382 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21352, ROI -5.7%; CLV n 3371 over 364 games, -8.1%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 126, ROI -0.3%; CLV n 156 over 107 games, -3.0%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 23729, ROI -4.4%; CLV n 5577 over 386 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2926, ROI -3.5%; CLV n 3286 over 425 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 16817, ROI -5.3%; CLV n 1846 over 412 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2186, ROI +1.7%; CLV n 1922 over 327 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1806, ROI -0.8%; CLV n 2249 over 429 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5846, ROI -4.7%; CLV n 2846 over 339 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 13722, ROI -5.4%; CLV n 4391 over 401 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2493, ROI +1.8%; CLV n 2224 over 335 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 113, ROI -1.2%; CLV n 154 over 125 games, +3.5%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 252 over 93 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 153 over 79 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 8772, ROI -5.1%; CLV n 186 over 133 games, -7.7%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 22534, ROI -5.3%; CLV n 4563 over 423 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 642, ROI -4.0%; CLV n 782 over 331 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3404, ROI +2.2%; CLV n 3096 over 332 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 422 over 154 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2467, ROI -5.8%; CLV n 1202 over 217 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 16736, ROI -4.0%; CLV n 4515 over 397 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7452, ROI -4.4%; CLV n 3146 over 407 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8348, ROI -6.3%; CLV n 3420 over 459 games, -3.8%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 18307, ROI -3.4%; CLV n 5443 over 335 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 25125, ROI -4.9%; CLV n 7466 over 464 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1530, ROI +5.2%; CLV n 1397 over 186 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 714, ROI -3.9%; CLV n 681 over 256 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3397, ROI +2.0%; CLV n 3087 over 331 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 22544, ROI -5.3%; CLV n 4457 over 335 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 507 over 100 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 93 over 64 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 155, ROI -17.4%; CLV n 190 over 135 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 346, ROI -0.9%; CLV n 348 over 198 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 368, ROI -6.7%; CLV n 388 over 206 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2756, ROI +4.3%; CLV n 2481 over 315 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 641, ROI -7.7%; CLV n 606 over 217 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1920, ROI -0.7%; CLV n 1854 over 358 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 126, ROI -0.3%; CLV n 154 over 105 games, -3.1%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 20343, ROI -5.6%; CLV n 2377 over 336 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2971, ROI -2.0%; CLV n 1446 over 326 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4016, ROI -5.4%; CLV n 2669 over 331 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4840, ROI -3.2%; CLV n 994 over 295 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4204, ROI -4.6%; CLV n 1531 over 324 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 448, ROI +2.8%; CLV n 428 over 206 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 281, ROI -9.7%; CLV n 271 over 176 games, -3.4%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 125, ROI +4.8%; CLV n 122 over 83 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3189, ROI -4.5%; CLV n 565 over 241 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1914, ROI -6.5%; CLV n 131 over 95 games, -10.3%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2095, ROI -3.9%; CLV n 21 over 19 games, -20.4%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2572, ROI -6.4%; CLV n 47 over 35 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 29060 | 26655 (347) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8863 (464) | -4.7% (-4.9% to -4.5%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 28285 | 26655 (347) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8225 (335) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 27464 | 25125 (346) | 65% | 65% | -4.9% (-5.9% to -3.9%) | 7466 (464) | -5.1% (-5.3% to -4.8%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 25295 | 23729 (347) | 66% | 66% | -4.4% (-5.5% to -3.4%) | 5577 (386) | -6.5% (-6.7% to -6.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 24141 | 22544 (347) | 67% | 67% | -5.3% (-6.4% to -4.2%) | 4575 (424) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 24007 | 22544 (347) | 67% | 67% | -5.3% (-6.4% to -4.2%) | 4457 (335) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 24129 | 22534 (347) | 67% | 67% | -5.3% (-6.4% to -4.2%) | 4563 (423) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 22768 | 21352 (346) | 67% | 67% | -5.7% (-7.0% to -4.5%) | 3371 (364) | -8.1% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 21689 | 20343 (340) | 68% | 68% | -5.6% (-6.9% to -4.3%) | 2377 (336) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 19255 | 18307 (347) | 65% | 64% | -3.4% (-4.6% to -2.3%) | 5443 (335) | -5.2% (-5.4% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 18081 | 16817 (343) | 69% | 69% | -5.3% (-6.5% to -4.1%) | 1846 (412) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 18585 | 16736 (312) | 66% | 66% | -4.0% (-5.2% to -2.9%) | 4515 (397) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 14697 | 13722 (347) | 64% | 64% | -5.4% (-6.7% to -4.1%) | 4391 (401) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 13942 | 13094 (334) | 71% | 71% | -5.1% (-6.3% to -3.8%) | 745 (275) | -9.5% (-10.2% to -8.8%) | -0.4% (-0.6% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10206 | 9450 (347) | 62% | 62% | -5.5% (-7.0% to -4.1%) | 3837 (424) | -8.7% (-8.9% to -8.4%) | -0.7% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9391 | 8772 (320) | 73% | 73% | -5.1% (-6.4% to -3.8%) | 186 (133) | -7.7% (-9.3% to -6.4%) | +0.1% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 9805 | 8348 (341) | 64% | 65% | -6.3% (-8.2% to -4.4%) | 3420 (459) | -3.8% (-4.2% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7923 | 7452 (330) | 63% | 63% | -4.4% (-6.0% to -2.8%) | 3146 (407) | -4.2% (-4.4% to -3.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6188 | 5846 (347) | 62% | 61% | -4.7% (-6.5% to -3.0%) | 2846 (339) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5337 | 5022 (346) | 57% | 55% | +2.0% (-0.7% to +4.7%) | 4683 (382) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5127 | 4840 (346) | 65% | 64% | -3.2% (-4.9% to -1.6%) | 994 (295) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5127 | 4840 (346) | 65% | 64% | -3.2% (-4.9% to -1.6%) | 994 (295) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4441 | 4204 (344) | 62% | 63% | -4.6% (-6.6% to -2.8%) | 1531 (324) | -5.2% (-5.5% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4441 | 4204 (344) | 62% | 63% | -4.6% (-6.6% to -2.8%) | 1531 (324) | -5.2% (-5.5% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4244 | 4016 (347) | 62% | 63% | -5.4% (-7.2% to -3.5%) | 2669 (331) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4244 | 4016 (347) | 62% | 63% | -5.4% (-7.2% to -3.5%) | 2669 (331) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4614 | 3826 (343) | 49% | 49% | +0.6% (-2.7% to +3.8%) | 4021 (435) | -0.1% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3550 | 3404 (343) | 51% | 50% | +2.2% (-1.7% to +5.7%) | 3096 (332) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3541 | 3397 (343) | 51% | 50% | +2.0% (-1.7% to +5.5%) | 3087 (331) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3541 | 3397 (343) | 51% | 50% | +2.0% (-1.7% to +5.5%) | 3087 (331) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3380 | 3189 (341) | 65% | 65% | -4.5% (-6.4% to -2.5%) | 565 (241) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3380 | 3189 (341) | 65% | 65% | -4.5% (-6.4% to -2.5%) | 565 (241) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3156 | 2971 (346) | 63% | 62% | -2.0% (-4.3% to +0.3%) | 1446 (326) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3156 | 2971 (346) | 63% | 62% | -2.0% (-4.3% to +0.3%) | 1446 (326) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3765 | 2926 (332) | 53% | 54% | -3.5% (-6.5% to -0.5%) | 3286 (425) | -1.6% (-1.9% to -1.3%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2868 | 2756 (327) | 52% | 51% | +4.3% (+0.2% to +8.2%) | 2481 (315) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2743 | 2572 (319) | 68% | 68% | -6.4% (-8.4% to -4.1%) | 47 (35) | -22.7% (-24.7% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2743 | 2572 (319) | 68% | 68% | -6.4% (-8.4% to -4.1%) | 47 (35) | -22.7% (-24.7% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2607 | 2493 (331) | 53% | 53% | +1.8% (-2.2% to +5.9%) | 2224 (335) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2552 | 2467 (211) | 60% | 62% | -5.8% (-8.6% to -2.9%) | 1202 (217) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2280 | 2186 (331) | 53% | 53% | +1.7% (-2.6% to +6.0%) | 1922 (327) | -2.4% (-2.5% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2242 | 2095 (319) | 70% | 68% | -3.9% (-6.5% to -1.5%) | 21 (19) | -20.4% (-23.4% to -16.8%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2242 | 2095 (319) | 70% | 68% | -3.9% (-6.5% to -1.5%) | 21 (19) | -20.4% (-23.4% to -16.8%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 2079 | 1920 (341) | 65% | 62% | -0.7% (-4.1% to +2.4%) | 1854 (358) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 2038 | 1914 (326) | 68% | 68% | -6.5% (-9.2% to -3.7%) | 131 (95) | -10.3% (-12.2% to -8.5%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2038 | 1914 (326) | 68% | 68% | -6.5% (-9.2% to -3.7%) | 131 (95) | -10.3% (-12.2% to -8.5%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2511 | 1806 (336) | 45% | 46% | -0.8% (-5.0% to +3.7%) | 2249 (429) | +1.7% (+1.4% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1596 | 1530 (196) | 57% | 54% | +5.2% (+1.0% to +9.5%) | 1397 (186) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1620 | 1505 (329) | 45% | 46% | -0.2% (-5.1% to +4.4%) | 1496 (348) | +0.1% (-0.1% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1378 | 714 (266) | 44% | 48% | -3.9% (-10.9% to +2.9%) | 1201 (362) | +3.8% (+3.3% to +4.4%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 737 | 714 (266) | 44% | 48% | -3.9% (-10.9% to +2.9%) | 681 (256) | +1.5% (+1.1% to +1.8%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 3-6% | 863 | 642 (259) | 44% | 48% | -4.0% (-10.8% to +2.7%) | 782 (331) | +1.8% (+1.5% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 673 | 641 (226) | 45% | 49% | -7.7% (-15.9% to +0.3%) | 606 (217) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = stl | 482 | 448 (214) | 68% | 63% | +2.8% (-3.5% to +8.7%) | 428 (206) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 482 | 448 (214) | 68% | 63% | +2.8% (-3.5% to +8.7%) | 428 (206) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 406 | 368 (191) | 41% | 46% | -6.7% (-17.2% to +4.3%) | 388 (206) | +2.1% (+1.6% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 390 | 346 (182) | 47% | 50% | -0.9% (-10.0% to +8.8%) | 348 (198) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.5% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 298 | 285 (178) | 60% | 57% | +6.1% (-3.5% to +15.2%) | 260 (171) | -2.2% (-2.7% to -1.7%) | -0.8% (-1.2% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 292 | 281 (182) | 63% | 68% | -9.7% (-18.7% to -0.4%) | 271 (176) | -3.4% (-3.9% to -2.9%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 374 | 281 (182) | 63% | 68% | -9.7% (-18.7% to -0.4%) | 345 (240) | -3.3% (-3.7% to -2.9%) | +0.2% (-0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 203 | 155 (103) | 58% | 68% | -17.4% (-30.0% to -5.1%) | 190 (135) | -3.6% (-4.1% to -3.1%) | -0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 203 | 155 (103) | 58% | 68% | -17.4% (-30.0% to -5.1%) | 190 (135) | -3.6% (-4.1% to -3.1%) | -0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 170 | 126 (79) | 69% | 67% | -0.3% (-12.9% to +12.8%) | 154 (105) | -3.1% (-3.8% to -2.3%) | +0.5% (-0.2% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 172 | 126 (79) | 69% | 67% | -0.3% (-12.9% to +12.8%) | 156 (107) | -3.0% (-3.7% to -2.3%) | +0.5% (-0.2% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 140 | 125 (86) | 69% | 62% | +4.8% (-8.0% to +16.6%) | 122 (83) | -5.1% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 140 | 125 (86) | 69% | 62% | +4.8% (-8.0% to +16.6%) | 122 (83) | -5.1% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 173 | 113 (92) | 36% | 38% | -1.2% (-21.6% to +20.8%) | 154 (125) | +3.5% (+2.8% to +4.4%) | +0.3% (-0.4% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 518 | 75 (51) | 44% | 48% | -1.2% (-23.7% to +23.1%) | 422 (154) | +7.5% (+6.3% to +9.0%) | -2.5% (-4.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 327 | 0 (0) | – | – | – (–) | 252 (93) | +7.3% (+6.1% to +8.7%) | -1.2% (-2.3% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 183 | 0 (0) | – | – | – (–) | 153 (79) | +6.2% (+5.4% to +7.1%) | -1.4% (-1.9% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 108 | 0 (0) | – | – | – (–) | 93 (64) | -5.4% (-5.9% to -4.9%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 580 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 628 | 0 (0) | – | – | – (–) | 507 (100) | +6.4% (+5.7% to +7.2%) | -1.4% (-2.0% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 580 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 736 | 0 (0) | – | – | – (–) | 600 (101) | +4.6% (+3.9% to +5.3%) | -1.2% (-1.7% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 580 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| sport = nfl, stat/market = moneyline | 56 | 0 (0) | – | – | – (–) | 49 (39) | -3.6% (-4.1% to -3.1%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = receptions | 43 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| sport = soccer | 39 | 0 (0) | – | – | – (–) | 38 (28) | +7.1% (-2.2% to +19.9%) | -8.0% (-23.1% to +3.1%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 580 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = receptions | 43 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
