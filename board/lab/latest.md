# Research lab report

Built 2026-12-31T11:13:03Z UTC from 29804 logged code candidates (27782 settled, 9039 with a close, 473 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 23516, ROI -5.2%; CLV n 4675 over 433 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 729, ROI -4.7%; CLV n 1208 over 366 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3537, ROI +1.5%; CLV n 3156 over 340 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 27782, ROI -4.3%; CLV n 8401 over 344 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 600 over 101 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 9851, ROI -5.5%; CLV n 3921 over 433 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 292, ROI +6.6%; CLV n 264 over 173 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 13665, ROI -4.9%; CLV n 761 over 283 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 297, ROI -7.5%; CLV n 353 over 245 games, -3.2%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3083, ROI -1.6%; CLV n 1472 over 334 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4155, ROI -5.6%; CLV n 2723 over 340 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5064, ROI -3.3%; CLV n 1022 over 302 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4398, ROI -4.9%; CLV n 1561 over 332 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 469, ROI +2.6%; CLV n 438 over 213 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 131, ROI +4.9%; CLV n 127 over 87 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3316, ROI -4.5%; CLV n 576 over 244 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1995, ROI -6.3%; CLV n 133 over 97 games, -10.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2193, ROI -4.0%; CLV n 21 over 19 games, -20.4%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2681, ROI -6.4%; CLV n 49 over 36 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 194 over 138 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5218, ROI +1.8%; CLV n 4775 over 391 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 22267, ROI -5.7%; CLV n 3447 over 373 games, -8.2%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +1.1%; CLV n 160 over 109 games, -2.8%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 24749, ROI -4.4%; CLV n 5696 over 395 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 3033, ROI -3.5%; CLV n 3343 over 434 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 17554, ROI -5.2%; CLV n 1886 over 421 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2275, ROI +1.4%; CLV n 1964 over 334 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1868, ROI -1.7%; CLV n 2281 over 438 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 6085, ROI -4.6%; CLV n 2908 over 348 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 14304, ROI -5.4%; CLV n 4486 over 410 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2592, ROI +1.6%; CLV n 2271 over 343 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 116, ROI -1.6%; CLV n 155 over 126 games, +3.6%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 252 over 93 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 153 over 79 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 9162, ROI -4.9%; CLV n 191 over 136 games, -7.5%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 23505, ROI -5.2%; CLV n 4662 over 432 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 657, ROI -4.9%; CLV n 789 over 335 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3545, ROI +1.7%; CLV n 3166 over 341 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 422 over 154 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2467, ROI -5.8%; CLV n 1202 over 217 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 17429, ROI -4.0%; CLV n 4602 over 406 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7886, ROI -4.4%; CLV n 3235 over 415 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8704, ROI -6.2%; CLV n 3491 over 468 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 19078, ROI -3.5%; CLV n 5548 over 344 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 26181, ROI -4.9%; CLV n 7618 over 473 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1601, ROI +4.9%; CLV n 1421 over 190 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 729, ROI -4.7%; CLV n 688 over 260 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3537, ROI +1.5%; CLV n 3156 over 340 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 23516, ROI -5.2%; CLV n 4557 over 344 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 507 over 100 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 93 over 64 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 194 over 138 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 356, ROI -1.9%; CLV n 352 over 200 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 373, ROI -7.3%; CLV n 391 over 209 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2871, ROI +3.7%; CLV n 2536 over 324 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 666, ROI -8.1%; CLV n 620 over 221 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1991, ROI -0.4%; CLV n 1887 over 367 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +1.1%; CLV n 158 over 107 games, -2.9%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21228, ROI -5.6%; CLV n 2436 over 345 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3083, ROI -1.6%; CLV n 1472 over 334 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4155, ROI -5.6%; CLV n 2723 over 340 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5064, ROI -3.3%; CLV n 1022 over 302 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4398, ROI -4.9%; CLV n 1561 over 332 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 469, ROI +2.6%; CLV n 438 over 213 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 297, ROI -7.5%; CLV n 279 over 181 games, -3.2%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 131, ROI +4.9%; CLV n 127 over 87 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3316, ROI -4.5%; CLV n 576 over 244 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1995, ROI -6.3%; CLV n 133 over 97 games, -10.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2193, ROI -4.0%; CLV n 21 over 19 games, -20.4%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2681, ROI -6.4%; CLV n 49 over 36 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 29804 | 27782 (362) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 9039 (473) | -4.7% (-4.9% to -4.5%) | -0.1% (-0.3% to -0.0%) |  |
| sport = nba | 29029 | 27782 (362) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8401 (344) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 28137 | 26181 (361) | 65% | 65% | -4.9% (-5.9% to -3.9%) | 7618 (473) | -5.1% (-5.3% to -4.8%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 25945 | 24749 (362) | 66% | 66% | -4.4% (-5.5% to -3.4%) | 5696 (395) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 24753 | 23516 (362) | 68% | 67% | -5.2% (-6.3% to -4.1%) | 4675 (433) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 24619 | 23516 (362) | 68% | 67% | -5.2% (-6.3% to -4.1%) | 4557 (344) | -9.0% (-9.2% to -8.8%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 24740 | 23505 (362) | 68% | 67% | -5.2% (-6.3% to -4.1%) | 4662 (432) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 23346 | 22267 (361) | 67% | 67% | -5.7% (-7.0% to -4.5%) | 3447 (373) | -8.2% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 22241 | 21228 (355) | 68% | 68% | -5.6% (-6.9% to -4.3%) | 2436 (345) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 19764 | 19078 (362) | 65% | 64% | -3.5% (-4.6% to -2.3%) | 5548 (344) | -5.2% (-5.4% to -5.1%) | +0.1% (+0.0% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 18533 | 17554 (358) | 69% | 69% | -5.2% (-6.5% to -4.1%) | 1886 (421) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 18886 | 17429 (327) | 66% | 66% | -4.0% (-5.1% to -2.9%) | 4602 (406) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 15073 | 14304 (362) | 64% | 64% | -5.4% (-6.6% to -4.1%) | 4486 (410) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 14300 | 13665 (349) | 71% | 71% | -4.9% (-6.1% to -3.6%) | 761 (283) | -9.4% (-10.1% to -8.8%) | -0.3% (-0.6% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10460 | 9851 (362) | 62% | 62% | -5.5% (-7.1% to -4.1%) | 3921 (433) | -8.7% (-8.9% to -8.5%) | -0.7% (-1.0% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9627 | 9162 (335) | 73% | 73% | -4.9% (-6.2% to -3.6%) | 191 (136) | -7.5% (-9.0% to -6.2%) | +0.2% (-0.2% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 10040 | 8704 (356) | 64% | 65% | -6.2% (-7.9% to -4.3%) | 3491 (468) | -3.9% (-4.3% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 8366 | 7886 (344) | 63% | 63% | -4.4% (-6.0% to -2.9%) | 3235 (415) | -4.2% (-4.5% to -3.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6350 | 6085 (362) | 62% | 61% | -4.6% (-6.2% to -2.8%) | 2908 (348) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5492 | 5218 (361) | 57% | 55% | +1.8% (-0.9% to +4.4%) | 4775 (391) | -3.5% (-3.6% to -3.3%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5278 | 5064 (361) | 65% | 64% | -3.3% (-4.9% to -1.7%) | 1022 (302) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5278 | 5064 (361) | 65% | 64% | -3.3% (-4.9% to -1.7%) | 1022 (302) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4566 | 4398 (359) | 62% | 63% | -4.9% (-6.8% to -3.1%) | 1561 (332) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4566 | 4398 (359) | 62% | 63% | -4.9% (-6.8% to -3.1%) | 1561 (332) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4343 | 4155 (362) | 62% | 63% | -5.6% (-7.4% to -3.7%) | 2723 (340) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4343 | 4155 (362) | 62% | 63% | -5.6% (-7.4% to -3.7%) | 2723 (340) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4741 | 3974 (358) | 49% | 49% | -0.0% (-3.4% to +3.1%) | 4093 (444) | -0.2% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3669 | 3545 (358) | 51% | 50% | +1.7% (-2.1% to +5.2%) | 3166 (341) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3659 | 3537 (358) | 51% | 50% | +1.5% (-2.2% to +5.1%) | 3156 (340) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3659 | 3537 (358) | 51% | 50% | +1.5% (-2.2% to +5.1%) | 3156 (340) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3470 | 3316 (356) | 65% | 65% | -4.5% (-6.4% to -2.6%) | 576 (244) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3470 | 3316 (356) | 65% | 65% | -4.5% (-6.4% to -2.6%) | 576 (244) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3238 | 3083 (361) | 63% | 62% | -1.6% (-3.9% to +0.8%) | 1472 (334) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3238 | 3083 (361) | 63% | 62% | -1.6% (-3.9% to +0.8%) | 1472 (334) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3859 | 3033 (347) | 53% | 54% | -3.5% (-6.5% to -0.5%) | 3343 (434) | -1.6% (-1.9% to -1.3%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2965 | 2871 (342) | 52% | 51% | +3.7% (-0.2% to +7.6%) | 2536 (324) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2802 | 2681 (334) | 68% | 68% | -6.4% (-8.4% to -4.2%) | 49 (36) | -22.7% (-24.5% to -20.8%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2802 | 2681 (334) | 68% | 68% | -6.4% (-8.4% to -4.2%) | 49 (36) | -22.7% (-24.5% to -20.8%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2693 | 2592 (345) | 53% | 53% | +1.6% (-2.5% to +5.6%) | 2271 (343) | -2.1% (-2.3% to -1.9%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2552 | 2467 (211) | 60% | 62% | -5.8% (-8.6% to -2.9%) | 1202 (217) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2358 | 2275 (345) | 53% | 53% | +1.4% (-3.1% to +5.5%) | 1964 (334) | -2.4% (-2.5% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2303 | 2193 (334) | 70% | 68% | -4.0% (-6.4% to -1.6%) | 21 (19) | -20.4% (-23.4% to -16.8%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2303 | 2193 (334) | 70% | 68% | -4.0% (-6.4% to -1.6%) | 21 (19) | -20.4% (-23.4% to -16.8%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| sport = nba, stat/market = ra | 2088 | 1995 (341) | 68% | 68% | -6.3% (-8.9% to -3.6%) | 133 (97) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2088 | 1995 (341) | 68% | 68% | -6.3% (-8.9% to -3.6%) | 133 (97) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = under | 2128 | 1991 (356) | 66% | 62% | -0.4% (-3.5% to +2.6%) | 1887 (367) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2563 | 1868 (351) | 44% | 46% | -1.7% (-6.1% to +2.6%) | 2281 (438) | +1.7% (+1.3% to +2.0%) | +0.1% (-0.1% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1667 | 1601 (206) | 57% | 54% | +4.9% (+0.6% to +9.2%) | 1421 (190) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1663 | 1558 (343) | 45% | 46% | -1.3% (-6.2% to +3.6%) | 1524 (356) | +0.1% (-0.2% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1392 | 729 (275) | 44% | 48% | -4.7% (-11.3% to +2.2%) | 1208 (366) | +3.8% (+3.2% to +4.4%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 751 | 729 (275) | 44% | 48% | -4.7% (-11.3% to +2.2%) | 688 (260) | +1.5% (+1.1% to +1.8%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 694 | 666 (234) | 45% | 49% | -8.1% (-16.1% to -0.6%) | 620 (221) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 877 | 657 (268) | 44% | 48% | -4.9% (-11.6% to +1.9%) | 789 (335) | +1.8% (+1.5% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 494 | 469 (225) | 68% | 62% | +2.6% (-3.8% to +8.6%) | 438 (213) | -5.7% (-6.0% to -5.5%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 494 | 469 (225) | 68% | 62% | +2.6% (-3.8% to +8.6%) | 438 (213) | -5.7% (-6.0% to -5.5%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 411 | 373 (196) | 41% | 46% | -7.3% (-17.6% to +3.5%) | 391 (209) | +2.1% (+1.6% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 399 | 356 (188) | 47% | 50% | -1.9% (-11.2% to +7.9%) | 352 (200) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.5% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 303 | 297 (192) | 65% | 68% | -7.5% (-16.2% to +1.3%) | 279 (181) | -3.2% (-3.8% to -2.7%) | +0.2% (-0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 385 | 297 (192) | 65% | 68% | -7.5% (-16.2% to +1.3%) | 353 (245) | -3.2% (-3.6% to -2.8%) | +0.3% (-0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 303 | 292 (183) | 60% | 57% | +6.6% (-2.6% to +15.2%) | 264 (173) | -2.2% (-2.7% to -1.8%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 209 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 194 (138) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 209 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 194 (138) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 175 | 133 (83) | 70% | 67% | +1.1% (-11.8% to +13.8%) | 158 (107) | -2.9% (-3.6% to -2.1%) | +0.7% (-0.0% to +1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 177 | 133 (83) | 70% | 67% | +1.1% (-11.8% to +13.8%) | 160 (109) | -2.8% (-3.5% to -2.0%) | +0.7% (-0.0% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 144 | 131 (91) | 69% | 62% | +4.9% (-6.9% to +16.6%) | 127 (87) | -5.2% (-5.8% to -4.5%) | -0.4% (-0.8% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 144 | 131 (91) | 69% | 62% | +4.9% (-6.9% to +16.6%) | 127 (87) | -5.2% (-5.8% to -4.5%) | -0.4% (-0.8% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 176 | 116 (95) | 36% | 38% | -1.6% (-21.9% to +19.7%) | 155 (126) | +3.6% (+2.8% to +4.4%) | +0.3% (-0.4% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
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
