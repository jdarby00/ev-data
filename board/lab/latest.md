# Research lab report

Built 2026-12-30T11:12:52Z UTC from 29319 logged code candidates (27330 settled, 8863 with a close, 464 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 23135, ROI -5.2%; CLV n 4575 over 424 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 721, ROI -4.5%; CLV n 1201 over 362 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3474, ROI +1.6%; CLV n 3087 over 331 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 27330, ROI -4.3%; CLV n 8225 over 335 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 600 over 101 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 9687, ROI -5.7%; CLV n 3837 over 424 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 289, ROI +6.5%; CLV n 260 over 171 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 13448, ROI -5.0%; CLV n 745 over 275 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 289, ROI -8.3%; CLV n 345 over 240 games, -3.3%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3034, ROI -1.7%; CLV n 1446 over 326 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4100, ROI -5.5%; CLV n 2669 over 331 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4977, ROI -3.4%; CLV n 994 over 295 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4317, ROI -4.8%; CLV n 1531 over 324 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 461, ROI +2.8%; CLV n 428 over 206 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 130, ROI +4.4%; CLV n 122 over 83 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3260, ROI -4.5%; CLV n 565 over 241 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1961, ROI -6.3%; CLV n 131 over 95 games, -10.3%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2159, ROI -4.2%; CLV n 21 over 19 games, -20.4%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2642, ROI -6.4%; CLV n 47 over 35 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 159, ROI -16.1%; CLV n 190 over 135 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5126, ROI +1.7%; CLV n 4683 over 382 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21915, ROI -5.7%; CLV n 3371 over 364 games, -8.1%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 130, ROI +1.1%; CLV n 156 over 107 games, -3.0%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 24343, ROI -4.4%; CLV n 5577 over 386 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2987, ROI -3.6%; CLV n 3286 over 425 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 17273, ROI -5.3%; CLV n 1846 over 412 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2234, ROI +1.3%; CLV n 1922 over 327 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1840, ROI -1.4%; CLV n 2249 over 429 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5983, ROI -4.6%; CLV n 2846 over 339 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 14066, ROI -5.4%; CLV n 4391 over 401 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2546, ROI +1.5%; CLV n 2224 over 335 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 114, ROI -2.1%; CLV n 154 over 125 games, +3.5%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 252 over 93 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 153 over 79 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 9019, ROI -4.9%; CLV n 186 over 133 games, -7.7%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 23124, ROI -5.3%; CLV n 4563 over 423 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 649, ROI -4.7%; CLV n 782 over 331 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3482, ROI +1.8%; CLV n 3096 over 332 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 422 over 154 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2467, ROI -5.8%; CLV n 1202 over 217 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 17178, ROI -4.1%; CLV n 4515 over 397 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7685, ROI -4.4%; CLV n 3146 over 407 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8595, ROI -6.1%; CLV n 3420 over 459 games, -3.8%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 18735, ROI -3.5%; CLV n 5443 over 335 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 25775, ROI -4.9%; CLV n 7466 over 464 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1555, ROI +4.9%; CLV n 1397 over 186 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 721, ROI -4.5%; CLV n 681 over 256 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3474, ROI +1.6%; CLV n 3087 over 331 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 23135, ROI -5.2%; CLV n 4457 over 335 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 507 over 100 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 93 over 64 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 159, ROI -16.1%; CLV n 190 over 135 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 350, ROI -1.4%; CLV n 348 over 198 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 371, ROI -7.4%; CLV n 388 over 206 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2819, ROI +3.8%; CLV n 2481 over 315 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 655, ROI -7.8%; CLV n 606 over 217 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1957, ROI -0.7%; CLV n 1854 over 358 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 130, ROI +1.1%; CLV n 154 over 105 games, -3.1%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 20889, ROI -5.6%; CLV n 2377 over 336 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3034, ROI -1.7%; CLV n 1446 over 326 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4100, ROI -5.5%; CLV n 2669 over 331 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4977, ROI -3.4%; CLV n 994 over 295 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4317, ROI -4.8%; CLV n 1531 over 324 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 461, ROI +2.8%; CLV n 428 over 206 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 289, ROI -8.3%; CLV n 271 over 176 games, -3.4%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 130, ROI +4.4%; CLV n 122 over 83 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3260, ROI -4.5%; CLV n 565 over 241 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1961, ROI -6.3%; CLV n 131 over 95 games, -10.3%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2159, ROI -4.2%; CLV n 21 over 19 games, -20.4%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2642, ROI -6.4%; CLV n 47 over 35 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 29319 | 27330 (356) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8863 (464) | -4.7% (-4.9% to -4.5%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 28544 | 27330 (356) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8225 (335) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 27698 | 25775 (355) | 65% | 65% | -4.9% (-5.9% to -3.9%) | 7466 (464) | -5.1% (-5.3% to -4.8%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 25511 | 24343 (356) | 66% | 66% | -4.4% (-5.5% to -3.4%) | 5577 (386) | -6.5% (-6.7% to -6.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 24343 | 23135 (356) | 67% | 67% | -5.2% (-6.3% to -4.2%) | 4575 (424) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 24209 | 23135 (356) | 67% | 67% | -5.2% (-6.3% to -4.2%) | 4457 (335) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 24330 | 23124 (356) | 67% | 67% | -5.3% (-6.4% to -4.2%) | 4563 (423) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 22967 | 21915 (355) | 67% | 67% | -5.7% (-7.0% to -4.4%) | 3371 (364) | -8.1% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 21875 | 20889 (349) | 68% | 68% | -5.6% (-6.9% to -4.3%) | 2377 (336) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 19398 | 18735 (356) | 65% | 64% | -3.5% (-4.7% to -2.4%) | 5443 (335) | -5.2% (-5.4% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 18230 | 17273 (352) | 69% | 69% | -5.3% (-6.4% to -4.2%) | 1846 (412) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 18611 | 17178 (321) | 66% | 66% | -4.1% (-5.2% to -3.0%) | 4515 (397) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 14819 | 14066 (356) | 64% | 64% | -5.4% (-6.7% to -4.2%) | 4391 (401) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 14066 | 13448 (343) | 71% | 71% | -5.0% (-6.2% to -3.7%) | 745 (275) | -9.5% (-10.2% to -8.8%) | -0.4% (-0.6% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10284 | 9687 (356) | 62% | 62% | -5.7% (-7.1% to -4.2%) | 3837 (424) | -8.7% (-8.9% to -8.4%) | -0.7% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9471 | 9019 (329) | 73% | 73% | -4.9% (-6.2% to -3.6%) | 186 (133) | -7.7% (-9.3% to -6.4%) | +0.1% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 9921 | 8595 (350) | 64% | 65% | -6.1% (-7.9% to -4.3%) | 3420 (459) | -3.8% (-4.2% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 8156 | 7685 (338) | 63% | 63% | -4.4% (-6.0% to -2.8%) | 3146 (407) | -4.2% (-4.4% to -3.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6241 | 5983 (356) | 62% | 61% | -4.6% (-6.4% to -2.8%) | 2846 (339) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5394 | 5126 (355) | 57% | 55% | +1.7% (-1.0% to +4.3%) | 4683 (382) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5184 | 4977 (355) | 65% | 64% | -3.4% (-5.0% to -1.8%) | 994 (295) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5184 | 4977 (355) | 65% | 64% | -3.4% (-5.0% to -1.8%) | 994 (295) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4479 | 4317 (353) | 62% | 63% | -4.8% (-6.7% to -3.0%) | 1531 (324) | -5.2% (-5.5% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4479 | 4317 (353) | 62% | 63% | -4.8% (-6.7% to -3.0%) | 1531 (324) | -5.2% (-5.5% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4283 | 4100 (356) | 62% | 63% | -5.5% (-7.3% to -3.6%) | 2669 (331) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4283 | 4100 (356) | 62% | 63% | -5.5% (-7.3% to -3.6%) | 2669 (331) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4669 | 3906 (352) | 49% | 49% | +0.1% (-3.1% to +3.2%) | 4021 (435) | -0.1% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3602 | 3482 (352) | 51% | 50% | +1.8% (-1.9% to +5.3%) | 3096 (332) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3592 | 3474 (352) | 51% | 50% | +1.6% (-2.1% to +5.3%) | 3087 (331) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3592 | 3474 (352) | 51% | 50% | +1.6% (-2.1% to +5.3%) | 3087 (331) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3410 | 3260 (350) | 65% | 65% | -4.5% (-6.5% to -2.6%) | 565 (241) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3410 | 3260 (350) | 65% | 65% | -4.5% (-6.5% to -2.6%) | 565 (241) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3185 | 3034 (355) | 63% | 62% | -1.7% (-4.1% to +0.6%) | 1446 (326) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3185 | 3034 (355) | 63% | 62% | -1.7% (-4.1% to +0.6%) | 1446 (326) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3808 | 2987 (341) | 53% | 54% | -3.6% (-6.6% to -0.6%) | 3286 (425) | -1.6% (-1.9% to -1.3%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2909 | 2819 (336) | 52% | 51% | +3.8% (-0.1% to +7.7%) | 2481 (315) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2761 | 2642 (328) | 68% | 68% | -6.4% (-8.5% to -4.2%) | 47 (35) | -22.7% (-24.7% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2761 | 2642 (328) | 68% | 68% | -6.4% (-8.5% to -4.2%) | 47 (35) | -22.7% (-24.7% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2645 | 2546 (339) | 53% | 53% | +1.5% (-2.5% to +5.5%) | 2224 (335) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2552 | 2467 (211) | 60% | 62% | -5.8% (-8.6% to -2.9%) | 1202 (217) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2315 | 2234 (339) | 53% | 53% | +1.3% (-2.9% to +5.5%) | 1922 (327) | -2.4% (-2.5% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2267 | 2159 (328) | 70% | 68% | -4.2% (-6.5% to -1.8%) | 21 (19) | -20.4% (-23.4% to -16.8%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2267 | 2159 (328) | 70% | 68% | -4.2% (-6.5% to -1.8%) | 21 (19) | -20.4% (-23.4% to -16.8%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| sport = nba, stat/market = ra | 2052 | 1961 (335) | 68% | 68% | -6.3% (-9.1% to -3.5%) | 131 (95) | -10.3% (-12.2% to -8.5%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2052 | 1961 (335) | 68% | 68% | -6.3% (-9.1% to -3.5%) | 131 (95) | -10.3% (-12.2% to -8.5%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = under | 2092 | 1957 (350) | 65% | 62% | -0.7% (-4.0% to +2.4%) | 1854 (358) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2533 | 1840 (345) | 45% | 46% | -1.4% (-5.8% to +3.0%) | 2249 (429) | +1.7% (+1.4% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1621 | 1555 (200) | 57% | 54% | +4.9% (+1.0% to +9.2%) | 1397 (186) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1638 | 1535 (337) | 45% | 46% | -0.8% (-5.7% to +4.1%) | 1496 (348) | +0.1% (-0.1% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1384 | 721 (270) | 44% | 48% | -4.5% (-11.2% to +2.3%) | 1201 (362) | +3.8% (+3.3% to +4.4%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 743 | 721 (270) | 44% | 48% | -4.5% (-11.2% to +2.3%) | 681 (256) | +1.5% (+1.1% to +1.8%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 683 | 655 (230) | 45% | 49% | -7.8% (-15.9% to -0.5%) | 606 (217) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 869 | 649 (263) | 44% | 48% | -4.7% (-11.6% to +2.0%) | 782 (331) | +1.8% (+1.5% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 485 | 461 (221) | 68% | 63% | +2.8% (-3.7% to +8.9%) | 428 (206) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 485 | 461 (221) | 68% | 63% | +2.8% (-3.7% to +8.9%) | 428 (206) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 409 | 371 (194) | 41% | 46% | -7.4% (-17.6% to +3.5%) | 388 (206) | +2.1% (+1.6% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 393 | 350 (184) | 47% | 50% | -1.4% (-11.0% to +8.6%) | 348 (198) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.5% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 295 | 289 (187) | 64% | 68% | -8.3% (-17.3% to +0.5%) | 271 (176) | -3.4% (-3.9% to -2.9%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 377 | 289 (187) | 64% | 68% | -8.3% (-17.3% to +0.5%) | 345 (240) | -3.3% (-3.7% to -2.9%) | +0.2% (-0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 300 | 289 (180) | 60% | 57% | +6.5% (-2.7% to +15.4%) | 260 (171) | -2.2% (-2.7% to -1.7%) | -0.8% (-1.2% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 204 | 159 (106) | 59% | 68% | -16.1% (-28.1% to -4.6%) | 190 (135) | -3.6% (-4.1% to -3.1%) | -0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 204 | 159 (106) | 59% | 68% | -16.1% (-28.1% to -4.6%) | 190 (135) | -3.6% (-4.1% to -3.1%) | -0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 172 | 130 (81) | 70% | 67% | +1.1% (-12.0% to +13.6%) | 154 (105) | -3.1% (-3.8% to -2.3%) | +0.5% (-0.2% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 174 | 130 (81) | 70% | 67% | +1.1% (-12.0% to +13.6%) | 156 (107) | -3.0% (-3.7% to -2.3%) | +0.5% (-0.2% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 143 | 130 (90) | 68% | 62% | +4.4% (-7.3% to +16.1%) | 122 (83) | -5.1% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 143 | 130 (90) | 68% | 62% | +4.4% (-7.3% to +16.1%) | 122 (83) | -5.1% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 174 | 114 (93) | 36% | 38% | -2.1% (-23.1% to +19.3%) | 154 (125) | +3.5% (+2.8% to +4.4%) | +0.3% (-0.4% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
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
