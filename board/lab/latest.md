# Research lab report

Built 2026-12-31T19:38:31Z UTC from 30295 logged code candidates (27782 settled, 9176 with a close, 479 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 23516, ROI -5.2%; CLV n 4745 over 439 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 729, ROI -4.7%; CLV n 1216 over 371 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3537, ROI +1.5%; CLV n 3215 over 346 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 27782, ROI -4.3%; CLV n 8538 over 350 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 600 over 101 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 9851, ROI -5.5%; CLV n 3977 over 439 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 292, ROI +6.6%; CLV n 267 over 176 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 13665, ROI -4.9%; CLV n 775 over 288 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 297, ROI -7.5%; CLV n 361 over 250 games, -3.2%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3083, ROI -1.6%; CLV n 1495 over 340 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4155, ROI -5.6%; CLV n 2754 over 346 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5064, ROI -3.3%; CLV n 1040 over 308 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4398, ROI -4.9%; CLV n 1592 over 338 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 469, ROI +2.6%; CLV n 446 over 217 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 131, ROI +4.9%; CLV n 128 over 88 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3316, ROI -4.5%; CLV n 590 over 249 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1995, ROI -6.3%; CLV n 134 over 98 games, -10.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2193, ROI -4.0%; CLV n 22 over 20 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2681, ROI -6.4%; CLV n 50 over 37 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 199 over 141 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5218, ROI +1.8%; CLV n 4862 over 397 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 22267, ROI -5.7%; CLV n 3489 over 379 games, -8.2%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +1.1%; CLV n 163 over 111 games, -2.8%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 24749, ROI -4.4%; CLV n 5786 over 401 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 3033, ROI -3.5%; CLV n 3390 over 440 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 17554, ROI -5.2%; CLV n 1918 over 426 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2275, ROI +1.4%; CLV n 2001 over 340 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1868, ROI -1.7%; CLV n 2309 over 444 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 6085, ROI -4.6%; CLV n 2948 over 354 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 14304, ROI -5.4%; CLV n 4551 over 416 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2592, ROI +1.6%; CLV n 2313 over 349 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 116, ROI -1.6%; CLV n 157 over 128 games, +3.5%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 252 over 93 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 153 over 79 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 9162, ROI -4.9%; CLV n 196 over 139 games, -7.5%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 23505, ROI -5.2%; CLV n 4732 over 438 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 657, ROI -4.9%; CLV n 797 over 340 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3545, ROI +1.7%; CLV n 3225 over 347 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 422 over 154 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2467, ROI -5.8%; CLV n 1202 over 217 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 17429, ROI -4.0%; CLV n 4660 over 412 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7886, ROI -4.4%; CLV n 3314 over 421 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8704, ROI -6.2%; CLV n 3528 over 474 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 19078, ROI -3.5%; CLV n 5648 over 350 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 26181, ROI -4.9%; CLV n 7713 over 479 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1601, ROI +4.9%; CLV n 1463 over 196 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 729, ROI -4.7%; CLV n 696 over 265 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3537, ROI +1.5%; CLV n 3215 over 346 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 23516, ROI -5.2%; CLV n 4627 over 350 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 507 over 100 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 93 over 64 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 199 over 141 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 356, ROI -1.9%; CLV n 358 over 204 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 373, ROI -7.3%; CLV n 393 over 211 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2871, ROI +3.7%; CLV n 2584 over 330 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 666, ROI -8.1%; CLV n 631 over 225 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1991, ROI -0.4%; CLV n 1920 over 373 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +1.1%; CLV n 161 over 109 games, -2.9%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21228, ROI -5.6%; CLV n 2465 over 351 games, -11.6%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3083, ROI -1.6%; CLV n 1495 over 340 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4155, ROI -5.6%; CLV n 2754 over 346 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5064, ROI -3.3%; CLV n 1040 over 308 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4398, ROI -4.9%; CLV n 1592 over 338 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 469, ROI +2.6%; CLV n 446 over 217 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 297, ROI -7.5%; CLV n 287 over 186 games, -3.3%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 131, ROI +4.9%; CLV n 128 over 88 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3316, ROI -4.5%; CLV n 590 over 249 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1995, ROI -6.3%; CLV n 134 over 98 games, -10.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2193, ROI -4.0%; CLV n 22 over 20 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2681, ROI -6.4%; CLV n 50 over 37 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 30295 | 27782 (362) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 9176 (479) | -4.7% (-4.9% to -4.5%) | -0.1% (-0.3% to -0.0%) |  |
| sport = nba | 29518 | 27782 (362) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8538 (350) | -5.4% (-5.6% to -5.3%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 28628 | 26181 (361) | 65% | 65% | -4.9% (-5.9% to -3.9%) | 7713 (479) | -5.1% (-5.3% to -4.9%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 26412 | 24749 (362) | 66% | 66% | -4.4% (-5.5% to -3.4%) | 5786 (401) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 25220 | 23516 (362) | 68% | 67% | -5.2% (-6.3% to -4.1%) | 4745 (439) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 25085 | 23516 (362) | 68% | 67% | -5.2% (-6.3% to -4.1%) | 4627 (350) | -9.0% (-9.2% to -8.8%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 25208 | 23505 (362) | 68% | 67% | -5.2% (-6.3% to -4.1%) | 4732 (438) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 23781 | 22267 (361) | 67% | 67% | -5.7% (-7.0% to -4.5%) | 3489 (379) | -8.2% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 22671 | 21228 (355) | 68% | 68% | -5.6% (-6.9% to -4.3%) | 2465 (351) | -11.6% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 20122 | 19078 (362) | 65% | 64% | -3.5% (-4.6% to -2.3%) | 5648 (350) | -5.2% (-5.4% to -5.1%) | +0.1% (+0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 18895 | 17554 (358) | 69% | 69% | -5.2% (-6.5% to -4.1%) | 1918 (426) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 19041 | 17429 (327) | 66% | 66% | -4.0% (-5.1% to -2.9%) | 4660 (412) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 15361 | 14304 (362) | 64% | 64% | -5.4% (-6.6% to -4.1%) | 4551 (416) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 14584 | 13665 (349) | 71% | 71% | -4.9% (-6.1% to -3.6%) | 775 (288) | -9.4% (-10.1% to -8.8%) | -0.4% (-0.6% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10643 | 9851 (362) | 62% | 62% | -5.5% (-7.1% to -4.1%) | 3977 (439) | -8.7% (-8.9% to -8.5%) | -0.7% (-1.0% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9806 | 9162 (335) | 73% | 73% | -4.9% (-6.2% to -3.6%) | 196 (139) | -7.5% (-8.9% to -6.1%) | +0.1% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 10173 | 8704 (356) | 64% | 65% | -6.2% (-7.9% to -4.3%) | 3528 (474) | -3.9% (-4.3% to -3.5%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 8702 | 7886 (344) | 63% | 63% | -4.4% (-6.0% to -2.9%) | 3314 (421) | -4.2% (-4.5% to -3.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6456 | 6085 (362) | 62% | 61% | -4.6% (-6.2% to -2.8%) | 2948 (354) | -8.2% (-8.4% to -8.0%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5545 | 5218 (361) | 57% | 55% | +1.8% (-0.9% to +4.4%) | 4862 (397) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5361 | 5064 (361) | 65% | 64% | -3.3% (-4.9% to -1.7%) | 1040 (308) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5361 | 5064 (361) | 65% | 64% | -3.3% (-4.9% to -1.7%) | 1040 (308) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4642 | 4398 (359) | 62% | 63% | -4.9% (-6.8% to -3.1%) | 1592 (338) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4642 | 4398 (359) | 62% | 63% | -4.9% (-6.8% to -3.1%) | 1592 (338) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4417 | 4155 (362) | 62% | 63% | -5.6% (-7.4% to -3.7%) | 2754 (346) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4417 | 4155 (362) | 62% | 63% | -5.6% (-7.4% to -3.7%) | 2754 (346) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4764 | 3974 (358) | 49% | 49% | -0.0% (-3.4% to +3.1%) | 4157 (450) | -0.2% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3689 | 3545 (358) | 51% | 50% | +1.7% (-2.1% to +5.2%) | 3225 (347) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3680 | 3537 (358) | 51% | 50% | +1.5% (-2.2% to +5.1%) | 3215 (346) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3680 | 3537 (358) | 51% | 50% | +1.5% (-2.2% to +5.1%) | 3215 (346) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3528 | 3316 (356) | 65% | 65% | -4.5% (-6.4% to -2.6%) | 590 (249) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3528 | 3316 (356) | 65% | 65% | -4.5% (-6.4% to -2.6%) | 590 (249) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3286 | 3083 (361) | 63% | 62% | -1.6% (-3.9% to +0.8%) | 1495 (340) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3286 | 3083 (361) | 63% | 62% | -1.6% (-3.9% to +0.8%) | 1495 (340) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3883 | 3033 (347) | 53% | 54% | -3.5% (-6.5% to -0.5%) | 3390 (440) | -1.7% (-1.9% to -1.4%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2983 | 2871 (342) | 52% | 51% | +3.7% (-0.2% to +7.6%) | 2584 (330) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2840 | 2681 (334) | 68% | 68% | -6.4% (-8.4% to -4.2%) | 50 (37) | -22.7% (-24.6% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2840 | 2681 (334) | 68% | 68% | -6.4% (-8.4% to -4.2%) | 50 (37) | -22.7% (-24.6% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2709 | 2592 (345) | 53% | 53% | +1.6% (-2.5% to +5.6%) | 2313 (349) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2552 | 2467 (211) | 60% | 62% | -5.8% (-8.6% to -2.9%) | 1202 (217) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2373 | 2275 (345) | 53% | 53% | +1.4% (-3.1% to +5.5%) | 2001 (340) | -2.4% (-2.6% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2360 | 2193 (334) | 70% | 68% | -4.0% (-6.4% to -1.6%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2360 | 2193 (334) | 70% | 68% | -4.0% (-6.4% to -1.6%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| sport = nba, stat/market = ra | 2129 | 1995 (341) | 68% | 68% | -6.3% (-8.9% to -3.6%) | 134 (98) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2129 | 1995 (341) | 68% | 68% | -6.3% (-8.9% to -3.6%) | 134 (98) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = under | 2163 | 1991 (356) | 66% | 62% | -0.4% (-3.5% to +2.6%) | 1920 (373) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2571 | 1868 (351) | 44% | 46% | -1.7% (-6.1% to +2.6%) | 2309 (444) | +1.6% (+1.3% to +2.0%) | +0.2% (-0.1% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1667 | 1601 (206) | 57% | 54% | +4.9% (+0.6% to +9.2%) | 1463 (196) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1669 | 1558 (343) | 45% | 46% | -1.3% (-6.2% to +3.6%) | 1547 (362) | +0.1% (-0.1% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1395 | 729 (275) | 44% | 48% | -4.7% (-11.3% to +2.2%) | 1216 (371) | +3.8% (+3.2% to +4.4%) | -1.6% (-2.2% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 753 | 729 (275) | 44% | 48% | -4.7% (-11.3% to +2.2%) | 696 (265) | +1.5% (+1.1% to +1.8%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 697 | 666 (234) | 45% | 49% | -8.1% (-16.1% to -0.6%) | 631 (225) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 879 | 657 (268) | 44% | 48% | -4.9% (-11.6% to +1.9%) | 797 (340) | +1.8% (+1.5% to +2.1%) | -1.1% (-1.3% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 504 | 469 (225) | 68% | 62% | +2.6% (-3.8% to +8.6%) | 446 (217) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 504 | 469 (225) | 68% | 62% | +2.6% (-3.8% to +8.6%) | 446 (217) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 413 | 373 (196) | 41% | 46% | -7.3% (-17.6% to +3.5%) | 393 (211) | +2.1% (+1.6% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 399 | 356 (188) | 47% | 50% | -1.9% (-11.2% to +7.9%) | 358 (204) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.4% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 305 | 297 (192) | 65% | 68% | -7.5% (-16.2% to +1.3%) | 287 (186) | -3.3% (-3.8% to -2.8%) | +0.1% (-0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 387 | 297 (192) | 65% | 68% | -7.5% (-16.2% to +1.3%) | 361 (250) | -3.2% (-3.6% to -2.8%) | +0.3% (-0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 304 | 292 (183) | 60% | 57% | +6.6% (-2.6% to +15.2%) | 267 (176) | -2.2% (-2.7% to -1.8%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 209 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 199 (141) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 209 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 199 (141) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 177 | 133 (83) | 70% | 67% | +1.1% (-11.8% to +13.8%) | 161 (109) | -2.9% (-3.7% to -2.1%) | +0.7% (-0.1% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 179 | 133 (83) | 70% | 67% | +1.1% (-11.8% to +13.8%) | 163 (111) | -2.8% (-3.5% to -2.1%) | +0.6% (-0.1% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 146 | 131 (91) | 69% | 62% | +4.9% (-6.9% to +16.6%) | 128 (88) | -5.1% (-5.7% to -4.5%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 146 | 131 (91) | 69% | 62% | +4.9% (-6.9% to +16.6%) | 128 (88) | -5.1% (-5.7% to -4.5%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 177 | 116 (95) | 36% | 38% | -1.6% (-21.9% to +19.7%) | 157 (128) | +3.5% (+2.7% to +4.3%) | +0.3% (-0.5% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 519 | 75 (51) | 44% | 48% | -1.2% (-23.7% to +23.1%) | 422 (154) | +7.5% (+6.3% to +9.0%) | -2.5% (-4.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 328 | 0 (0) | – | – | – (–) | 252 (93) | +7.3% (+6.1% to +8.7%) | -1.2% (-2.3% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 183 | 0 (0) | – | – | – (–) | 153 (79) | +6.2% (+5.4% to +7.1%) | -1.4% (-1.9% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 109 | 0 (0) | – | – | – (–) | 93 (64) | -5.4% (-5.9% to -4.9%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 581 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 629 | 0 (0) | – | – | – (–) | 507 (100) | +6.4% (+5.7% to +7.2%) | -1.4% (-2.0% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 581 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 738 | 0 (0) | – | – | – (–) | 600 (101) | +4.6% (+3.9% to +5.3%) | -1.2% (-1.7% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 581 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| sport = nfl, stat/market = moneyline | 56 | 0 (0) | – | – | – (–) | 49 (39) | -3.6% (-4.1% to -3.1%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = receptions | 44 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| sport = soccer | 39 | 0 (0) | – | – | – (–) | 38 (28) | +7.1% (-2.2% to +19.9%) | -8.0% (-23.1% to +3.1%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 581 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = receptions | 44 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
