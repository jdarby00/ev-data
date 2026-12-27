# Research lab report

Built 2026-12-27T19:37:30Z UTC from 28048 logged code candidates (25467 settled, 8461 with a close, 437 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 21546, ROI -5.3%; CLV n 4392 over 399 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 678, ROI -5.0%; CLV n 1127 over 341 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3243, ROI +2.3%; CLV n 2942 over 315 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 25467, ROI -4.4%; CLV n 7874 over 319 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 550 over 91 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 9035, ROI -5.5%; CLV n 3692 over 399 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 265, ROI +6.7%; CLV n 243 over 162 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 12511, ROI -5.2%; CLV n 707 over 262 games, -9.6%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 267, ROI -10.6%; CLV n 326 over 227 games, -3.4%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2848, ROI -1.8%; CLV n 1394 over 310 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3857, ROI -5.7%; CLV n 2570 over 315 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4632, ROI -3.2%; CLV n 947 over 281 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4001, ROI -4.7%; CLV n 1463 over 310 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 421, ROI +3.8%; CLV n 401 over 194 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 121, ROI +5.9%; CLV n 118 over 80 games, -5.0%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3047, ROI -4.0%; CLV n 536 over 228 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1825, ROI -6.7%; CLV n 123 over 91 games, -10.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 427 over 90 games, +6.9%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 36 over 27 games, -3.6%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1998, ROI -4.2%; CLV n 20 over 18 games, -21.0%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2450, ROI -6.9%; CLV n 45 over 33 games, -22.8%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 143, ROI -19.2%; CLV n 176 over 125 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4792, ROI +2.3%; CLV n 4455 over 360 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 20408, ROI -5.8%; CLV n 3252 over 346 games, -8.1%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 124, ROI -0.7%; CLV n 151 over 104 games, -3.1%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 427 over 90 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 22658, ROI -4.5%; CLV n 5338 over 367 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2809, ROI -3.3%; CLV n 3123 over 399 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 16058, ROI -5.5%; CLV n 1769 over 388 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2077, ROI +2.0%; CLV n 1823 over 310 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1729, ROI -1.2%; CLV n 2133 over 404 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5603, ROI -4.6%; CLV n 2736 over 323 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 13112, ROI -5.4%; CLV n 4218 over 377 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2372, ROI +2.3%; CLV n 2113 over 318 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 105, ROI -4.3%; CLV n 145 over 117 games, +3.8%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 229 over 85 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 142 over 70 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 8384, ROI -5.3%; CLV n 176 over 125 games, -8.1%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 21536, ROI -5.4%; CLV n 4380 over 398 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 609, ROI -5.1%; CLV n 734 over 310 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3250, ROI +2.5%; CLV n 2951 over 316 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 72, ROI -3.2%; CLV n 396 over 142 games, +7.6%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2379, ROI -5.8%; CLV n 1174 over 211 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 15909, ROI -4.0%; CLV n 4287 over 371 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7179, ROI -4.7%; CLV n 3000 over 387 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8016, ROI -6.4%; CLV n 3264 over 432 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 17451, ROI -3.5%; CLV n 5197 over 319 games, -5.3%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 23987, ROI -5.0%; CLV n 7112 over 437 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1480, ROI +5.8%; CLV n 1349 over 178 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 678, ROI -5.0%; CLV n 646 over 245 games, +1.6%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3243, ROI +2.3%; CLV n 2942 over 315 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 21546, ROI -5.3%; CLV n 4286 over 319 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 468 over 90 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 82 over 56 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 143, ROI -19.2%; CLV n 176 over 125 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 326, ROI -1.9%; CLV n 328 over 186 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 352, ROI -8.0%; CLV n 370 over 196 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2619, ROI +4.5%; CLV n 2352 over 299 games, -1.8%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 624, ROI -7.1%; CLV n 590 over 209 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1847, ROI -0.1%; CLV n 1775 over 336 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 124, ROI -0.7%; CLV n 149 over 102 games, -3.2%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 19432, ROI -5.8%; CLV n 2292 over 320 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 427 over 90 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2848, ROI -1.8%; CLV n 1394 over 310 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3857, ROI -5.7%; CLV n 2570 over 315 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4632, ROI -3.2%; CLV n 947 over 281 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4001, ROI -4.7%; CLV n 1463 over 310 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 421, ROI +3.8%; CLV n 401 over 194 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 267, ROI -10.6%; CLV n 257 over 167 games, -3.5%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 121, ROI +5.9%; CLV n 118 over 80 games, -5.0%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3047, ROI -4.0%; CLV n 536 over 228 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1825, ROI -6.7%; CLV n 123 over 91 games, -10.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 427 over 90 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 45 over 36 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 36 over 27 games, -3.6%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1998, ROI -4.2%; CLV n 20 over 18 games, -21.0%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2450, ROI -6.9%; CLV n 45 over 33 games, -22.8%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 28048 | 25467 (331) | 65% | 65% | -4.4% (-5.3% to -3.4%) | 8461 (437) | -4.7% (-5.0% to -4.5%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 27280 | 25467 (331) | 65% | 65% | -4.4% (-5.3% to -3.4%) | 7874 (319) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 26502 | 23987 (330) | 65% | 65% | -5.0% (-6.0% to -3.9%) | 7112 (437) | -5.1% (-5.4% to -4.8%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 24389 | 22658 (331) | 66% | 66% | -4.5% (-5.6% to -3.4%) | 5338 (367) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 23290 | 21546 (331) | 67% | 67% | -5.3% (-6.5% to -4.2%) | 4392 (399) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 23157 | 21546 (331) | 67% | 67% | -5.3% (-6.5% to -4.2%) | 4286 (319) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 23278 | 21536 (331) | 67% | 67% | -5.4% (-6.5% to -4.2%) | 4380 (398) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 21960 | 20408 (330) | 66% | 67% | -5.8% (-7.1% to -4.6%) | 3252 (346) | -8.1% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 20912 | 19432 (324) | 68% | 68% | -5.8% (-7.1% to -4.5%) | 2292 (320) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 18559 | 17451 (331) | 65% | 64% | -3.5% (-4.7% to -2.3%) | 5197 (319) | -5.3% (-5.5% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 17441 | 16058 (327) | 69% | 69% | -5.5% (-6.7% to -4.2%) | 1769 (388) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 17911 | 15909 (297) | 66% | 66% | -4.0% (-5.1% to -2.8%) | 4287 (371) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 14180 | 13112 (331) | 64% | 64% | -5.4% (-6.7% to -4.0%) | 4218 (377) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 13462 | 12511 (318) | 71% | 71% | -5.2% (-6.5% to -3.9%) | 707 (262) | -9.6% (-10.3% to -8.9%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 9835 | 9035 (331) | 62% | 62% | -5.5% (-7.1% to -4.0%) | 3692 (399) | -8.7% (-8.9% to -8.4%) | -0.7% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9057 | 8384 (304) | 73% | 73% | -5.3% (-6.6% to -4.0%) | 176 (125) | -8.1% (-9.6% to -6.7%) | -0.0% (-0.5% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 9489 | 8016 (325) | 64% | 65% | -6.4% (-8.2% to -4.5%) | 3264 (432) | -3.9% (-4.3% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7673 | 7179 (319) | 63% | 63% | -4.7% (-6.4% to -3.1%) | 3000 (387) | -4.2% (-4.5% to -3.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5973 | 5603 (331) | 62% | 61% | -4.6% (-6.5% to -2.7%) | 2736 (323) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5154 | 4792 (330) | 57% | 55% | +2.3% (-0.5% to +4.9%) | 4455 (360) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4942 | 4632 (330) | 65% | 64% | -3.2% (-5.0% to -1.6%) | 947 (281) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4942 | 4632 (330) | 65% | 64% | -3.2% (-5.0% to -1.6%) | 947 (281) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4268 | 4001 (328) | 62% | 63% | -4.7% (-6.9% to -2.8%) | 1463 (310) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4268 | 4001 (328) | 62% | 63% | -4.7% (-6.9% to -2.8%) | 1463 (310) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4119 | 3857 (331) | 62% | 63% | -5.7% (-7.5% to -3.7%) | 2570 (315) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4119 | 3857 (331) | 62% | 63% | -5.7% (-7.5% to -3.7%) | 2570 (315) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4467 | 3656 (327) | 49% | 49% | +0.6% (-2.8% to +3.9%) | 3819 (409) | -0.1% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3423 | 3250 (327) | 51% | 50% | +2.5% (-1.5% to +6.0%) | 2951 (316) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3414 | 3243 (327) | 51% | 50% | +2.3% (-1.6% to +5.9%) | 2942 (315) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3414 | 3243 (327) | 51% | 50% | +2.3% (-1.6% to +5.9%) | 2942 (315) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3267 | 3047 (325) | 65% | 65% | -4.0% (-6.0% to -2.0%) | 536 (228) | -4.5% (-4.9% to -4.0%) | +0.3% (+0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3267 | 3047 (325) | 65% | 65% | -4.0% (-6.0% to -2.0%) | 536 (228) | -4.5% (-4.9% to -4.0%) | +0.3% (+0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3056 | 2848 (330) | 63% | 62% | -1.8% (-4.2% to +0.6%) | 1394 (310) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3056 | 2848 (330) | 63% | 62% | -1.8% (-4.2% to +0.6%) | 1394 (310) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3659 | 2809 (316) | 53% | 54% | -3.3% (-6.3% to -0.2%) | 3123 (399) | -1.7% (-1.9% to -1.4%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2759 | 2619 (311) | 52% | 51% | +4.5% (+0.4% to +8.5%) | 2352 (299) | -1.8% (-2.0% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2635 | 2450 (303) | 67% | 68% | -6.9% (-9.0% to -4.5%) | 45 (33) | -22.8% (-24.8% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2635 | 2450 (303) | 67% | 68% | -6.9% (-9.0% to -4.5%) | 45 (33) | -22.8% (-24.8% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2464 | 2379 (205) | 60% | 62% | -5.8% (-8.7% to -2.9%) | 1174 (211) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2516 | 2372 (315) | 53% | 53% | +2.3% (-2.1% to +6.2%) | 2113 (318) | -2.1% (-2.2% to -1.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2201 | 2077 (315) | 53% | 53% | +2.0% (-2.5% to +6.4%) | 1823 (310) | -2.4% (-2.5% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2156 | 1998 (303) | 70% | 68% | -4.2% (-6.7% to -1.7%) | 20 (18) | -21.0% (-24.0% to -17.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2156 | 1998 (303) | 70% | 68% | -4.2% (-6.7% to -1.7%) | 20 (18) | -21.0% (-24.0% to -17.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 2020 | 1847 (325) | 66% | 62% | -0.1% (-3.5% to +3.1%) | 1775 (336) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1960 | 1825 (311) | 67% | 68% | -6.7% (-9.5% to -3.9%) | 123 (91) | -10.5% (-12.5% to -8.6%) | -2.4% (-3.3% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1960 | 1825 (311) | 67% | 68% | -6.7% (-9.5% to -3.9%) | 123 (91) | -10.5% (-12.5% to -8.6%) | -2.4% (-3.3% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2433 | 1729 (321) | 45% | 46% | -1.2% (-5.5% to +3.4%) | 2133 (404) | +1.7% (+1.4% to +2.1%) | +0.1% (-0.1% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1546 | 1480 (188) | 57% | 54% | +5.8% (+1.6% to +10.1%) | 1349 (178) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1563 | 1444 (314) | 45% | 46% | -0.7% (-5.6% to +4.3%) | 1431 (330) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1344 | 678 (255) | 44% | 48% | -5.0% (-12.3% to +1.8%) | 1127 (341) | +3.8% (+3.2% to +4.5%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 709 | 678 (255) | 44% | 48% | -5.0% (-12.3% to +1.8%) | 646 (245) | +1.6% (+1.2% to +1.9%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 655 | 624 (218) | 45% | 49% | -7.1% (-15.5% to +0.7%) | 590 (209) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 837 | 609 (248) | 44% | 48% | -5.1% (-12.2% to +2.2%) | 734 (310) | +1.8% (+1.5% to +2.1%) | -1.0% (-1.3% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 461 | 421 (202) | 68% | 63% | +3.8% (-2.9% to +10.3%) | 401 (194) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 461 | 421 (202) | 68% | 63% | +3.8% (-2.9% to +10.3%) | 401 (194) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 393 | 352 (183) | 41% | 46% | -8.0% (-18.2% to +3.1%) | 370 (196) | +2.2% (+1.7% to +2.8%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 375 | 326 (171) | 47% | 50% | -1.9% (-11.6% to +8.2%) | 328 (186) | +1.7% (+0.6% to +3.1%) | -1.6% (-3.6% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 278 | 267 (173) | 62% | 68% | -10.6% (-19.9% to -1.2%) | 257 (167) | -3.5% (-4.0% to -2.9%) | -0.0% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 359 | 267 (173) | 62% | 68% | -10.6% (-19.9% to -1.2%) | 326 (227) | -3.4% (-3.8% to -2.9%) | +0.2% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 284 | 265 (169) | 60% | 57% | +6.7% (-2.9% to +15.7%) | 243 (162) | -2.1% (-2.6% to -1.6%) | -0.8% (-1.2% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 190 | 143 (95) | 57% | 68% | -19.2% (-31.7% to -6.5%) | 176 (125) | -3.6% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 190 | 143 (95) | 57% | 68% | -19.2% (-31.7% to -6.5%) | 176 (125) | -3.6% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 168 | 124 (78) | 69% | 67% | -0.7% (-14.3% to +12.3%) | 149 (102) | -3.2% (-3.9% to -2.4%) | +0.4% (-0.3% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 170 | 124 (78) | 69% | 67% | -0.7% (-14.3% to +12.3%) | 151 (104) | -3.1% (-3.8% to -2.3%) | +0.4% (-0.3% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 138 | 121 (83) | 69% | 62% | +5.9% (-7.2% to +17.8%) | 118 (80) | -5.0% (-5.6% to -4.3%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 138 | 121 (83) | 69% | 62% | +5.9% (-7.2% to +17.8%) | 118 (80) | -5.0% (-5.6% to -4.3%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 165 | 105 (85) | 35% | 38% | -4.3% (-25.9% to +17.6%) | 145 (117) | +3.8% (+3.0% to +4.6%) | +0.5% (-0.3% to +1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 510 | 72 (49) | 43% | 48% | -3.2% (-27.4% to +20.9%) | 396 (142) | +7.6% (+6.2% to +9.1%) | -2.6% (-4.5% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 324 | 0 (0) | – | – | – (–) | 229 (85) | +7.3% (+6.0% to +8.8%) | -1.4% (-2.5% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 181 | 0 (0) | – | – | – (–) | 142 (70) | +6.3% (+5.4% to +7.3%) | -1.4% (-2.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 107 | 0 (0) | – | – | – (–) | 82 (56) | -5.5% (-6.0% to -5.0%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 26 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 574 | 0 (0) | – | – | – (–) | 427 (90) | +6.9% (+6.1% to +7.8%) | -1.3% (-2.0% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 622 | 0 (0) | – | – | – (–) | 468 (90) | +6.4% (+5.7% to +7.2%) | -1.5% (-2.1% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 574 | 0 (0) | – | – | – (–) | 427 (90) | +6.9% (+6.1% to +7.8%) | -1.3% (-2.0% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 729 | 0 (0) | – | – | – (–) | 550 (91) | +4.6% (+3.9% to +5.4%) | -1.3% (-1.8% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 574 | 0 (0) | – | – | – (–) | 427 (90) | +6.9% (+6.1% to +7.8%) | -1.3% (-2.0% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 15 | 0 (0) | – | – | – (–) | 13 (13) | +1.3% (-0.3% to +2.6%) | -2.0% (-2.5% to -1.5%) | hypothesis |
| sport = nfl, stat/market = moneyline | 55 | 0 (0) | – | – | – (–) | 45 (36) | -3.7% (-4.2% to -3.1%) | -0.4% (-0.8% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 23 (23) | -4.5% (-5.7% to -3.1%) | -1.1% (-1.8% to -0.5%) | hypothesis |
| sport = nfl, stat/market = receptions | 43 | 0 (0) | – | – | – (–) | 36 (27) | -3.6% (-5.4% to -2.0%) | -2.1% (-3.1% to -0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 39 | 0 (0) | – | – | – (–) | 37 (27) | +7.3% (-2.2% to +20.0%) | -8.2% (-23.4% to +3.2%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 26 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 574 | 0 (0) | – | – | – (–) | 427 (90) | +6.9% (+6.1% to +7.8%) | -1.3% (-2.0% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 15 | 0 (0) | – | – | – (–) | 13 (13) | +1.3% (-0.3% to +2.6%) | -2.0% (-2.5% to -1.5%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 23 (23) | -4.5% (-5.7% to -3.1%) | -1.1% (-1.8% to -0.5%) | hypothesis |
| stat/market = receptions | 43 | 0 (0) | – | – | – (–) | 36 (27) | -3.6% (-5.4% to -2.0%) | -2.1% (-3.1% to -0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
