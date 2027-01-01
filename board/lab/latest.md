# Research lab report

Built 2027-01-01T19:38:06Z UTC from 30724 logged code candidates (28347 settled, 9303 with a close, 489 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 24040, ROI -5.1%; CLV n 4828 over 449 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 735, ROI -4.6%; CLV n 1225 over 377 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3572, ROI +1.1%; CLV n 3250 over 354 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 28347, ROI -4.3%; CLV n 8662 over 359 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 603 over 102 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 10055, ROI -5.5%; CLV n 4046 over 449 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 298, ROI +5.6%; CLV n 273 over 180 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 13985, ROI -4.9%; CLV n 789 over 294 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 299, ROI -7.2%; CLV n 363 over 252 games, -3.2%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3138, ROI -1.6%; CLV n 1509 over 345 games, -5.5%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4240, ROI -5.7%; CLV n 2804 over 355 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5162, ROI -3.3%; CLV n 1054 over 313 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4489, ROI -5.0%; CLV n 1614 over 346 games, -5.3%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 481, ROI +1.6%; CLV n 458 over 224 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +4.4%; CLV n 130 over 90 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3382, ROI -4.4%; CLV n 597 over 253 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 2040, ROI -6.3%; CLV n 134 over 98 games, -10.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 38 over 29 games, -3.6%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2257, ROI -3.9%; CLV n 22 over 20 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2726, ROI -6.2%; CLV n 51 over 38 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 199 over 141 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5288, ROI +1.5%; CLV n 4933 over 407 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 22760, ROI -5.6%; CLV n 3541 over 388 games, -8.2%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 135, ROI +1.7%; CLV n 165 over 113 games, -2.8%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 25284, ROI -4.4%; CLV n 5880 over 410 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 3063, ROI -3.8%; CLV n 3423 over 448 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 17962, ROI -5.2%; CLV n 1956 over 435 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2299, ROI +1.1%; CLV n 2026 over 348 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1884, ROI -1.9%; CLV n 2327 over 452 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 6202, ROI -4.6%; CLV n 2994 over 363 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 14625, ROI -5.3%; CLV n 4632 over 426 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2619, ROI +1.3%; CLV n 2342 over 357 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 118, ROI -3.3%; CLV n 159 over 130 games, +3.5%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 253 over 94 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 154 over 80 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 9365, ROI -4.9%; CLV n 198 over 141 games, -7.5%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 24030, ROI -5.2%; CLV n 4816 over 448 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 664, ROI -5.0%; CLV n 806 over 346 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3578, ROI +1.3%; CLV n 3258 over 355 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 423 over 155 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2489, ROI -5.8%; CLV n 1207 over 218 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 17557, ROI -4.0%; CLV n 4688 over 417 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 8301, ROI -4.5%; CLV n 3408 over 430 games, -4.3%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8860, ROI -6.2%; CLV n 3566 over 484 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 19487, ROI -3.5%; CLV n 5737 over 359 games, -5.3%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 26741, ROI -4.9%; CLV n 7834 over 489 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1606, ROI +4.9%; CLV n 1469 over 197 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 735, ROI -4.6%; CLV n 703 over 270 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3572, ROI +1.1%; CLV n 3250 over 354 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 24040, ROI -5.1%; CLV n 4709 over 359 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 509 over 101 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 94 over 65 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 199 over 141 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 358, ROI -1.3%; CLV n 360 over 206 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 377, ROI -7.8%; CLV n 398 over 215 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2901, ROI +3.2%; CLV n 2614 over 337 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 671, ROI -7.9%; CLV n 636 over 229 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2029, ROI -0.5%; CLV n 1959 over 383 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 135, ROI +1.7%; CLV n 163 over 111 games, -2.9%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21712, ROI -5.5%; CLV n 2507 over 360 games, -11.6%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3138, ROI -1.6%; CLV n 1509 over 345 games, -5.5%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4240, ROI -5.7%; CLV n 2804 over 355 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5162, ROI -3.3%; CLV n 1054 over 313 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4489, ROI -5.0%; CLV n 1614 over 346 games, -5.3%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 481, ROI +1.6%; CLV n 458 over 224 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 299, ROI -7.2%; CLV n 289 over 188 games, -3.3%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +4.4%; CLV n 130 over 90 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3382, ROI -4.4%; CLV n 597 over 253 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 2040, ROI -6.3%; CLV n 134 over 98 games, -10.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 38 over 29 games, -3.6%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2257, ROI -3.9%; CLV n 22 over 20 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2726, ROI -6.2%; CLV n 51 over 38 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 30724 | 28347 (371) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 9303 (489) | -4.7% (-5.0% to -4.5%) | -0.1% (-0.3% to -0.0%) |  |
| sport = nba | 29946 | 28347 (371) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8662 (359) | -5.4% (-5.6% to -5.3%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 29051 | 26741 (370) | 65% | 65% | -4.9% (-5.8% to -3.9%) | 7834 (489) | -5.1% (-5.4% to -4.9%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 26810 | 25284 (371) | 66% | 66% | -4.4% (-5.4% to -3.4%) | 5880 (410) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 25593 | 24040 (371) | 68% | 67% | -5.1% (-6.2% to -4.1%) | 4828 (449) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 25458 | 24040 (371) | 68% | 67% | -5.1% (-6.2% to -4.1%) | 4709 (359) | -9.0% (-9.2% to -8.8%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 25581 | 24030 (371) | 68% | 67% | -5.2% (-6.2% to -4.1%) | 4816 (448) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 24140 | 22760 (370) | 67% | 67% | -5.6% (-6.9% to -4.5%) | 3541 (388) | -8.2% (-8.6% to -7.8%) | -0.5% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 23015 | 21712 (364) | 68% | 68% | -5.5% (-6.8% to -4.3%) | 2507 (360) | -11.6% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 20429 | 19487 (371) | 65% | 64% | -3.5% (-4.6% to -2.4%) | 5737 (359) | -5.3% (-5.4% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 19191 | 17962 (367) | 70% | 69% | -5.2% (-6.4% to -4.0%) | 1956 (435) | -9.4% (-9.8% to -9.1%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 19350 | 17557 (331) | 66% | 66% | -4.0% (-5.1% to -2.9%) | 4688 (417) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 15576 | 14625 (371) | 64% | 64% | -5.3% (-6.5% to -4.0%) | 4632 (426) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 14804 | 13985 (358) | 71% | 71% | -4.9% (-6.1% to -3.7%) | 789 (294) | -9.4% (-10.1% to -8.8%) | -0.4% (-0.6% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10796 | 10055 (371) | 63% | 62% | -5.5% (-7.0% to -4.0%) | 4046 (449) | -8.7% (-8.9% to -8.5%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9964 | 9365 (344) | 73% | 73% | -4.9% (-6.2% to -3.7%) | 198 (141) | -7.5% (-8.9% to -6.2%) | +0.1% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 10295 | 8860 (365) | 64% | 65% | -6.2% (-7.9% to -4.3%) | 3566 (484) | -3.9% (-4.3% to -3.5%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 8800 | 8301 (352) | 63% | 63% | -4.5% (-6.1% to -2.9%) | 3408 (430) | -4.3% (-4.5% to -4.0%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6534 | 6202 (371) | 62% | 61% | -4.6% (-6.3% to -2.9%) | 2994 (363) | -8.2% (-8.4% to -8.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5612 | 5288 (370) | 57% | 55% | +1.5% (-1.1% to +4.0%) | 4933 (407) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5437 | 5162 (370) | 65% | 64% | -3.3% (-4.9% to -1.8%) | 1054 (313) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5437 | 5162 (370) | 65% | 64% | -3.3% (-4.9% to -1.8%) | 1054 (313) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4710 | 4489 (368) | 62% | 63% | -5.0% (-7.0% to -3.2%) | 1614 (346) | -5.3% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4710 | 4489 (368) | 62% | 63% | -5.0% (-7.0% to -3.2%) | 1614 (346) | -5.3% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4482 | 4240 (371) | 62% | 63% | -5.7% (-7.5% to -3.7%) | 2804 (355) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4482 | 4240 (371) | 62% | 63% | -5.7% (-7.5% to -3.7%) | 2804 (355) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4813 | 4009 (367) | 49% | 49% | -0.3% (-3.5% to +2.8%) | 4195 (460) | -0.2% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3732 | 3578 (366) | 51% | 50% | +1.3% (-2.4% to +4.8%) | 3258 (355) | -1.8% (-1.9% to -1.7%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3724 | 3572 (366) | 50% | 50% | +1.1% (-2.5% to +4.6%) | 3250 (354) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3724 | 3572 (366) | 50% | 50% | +1.1% (-2.5% to +4.6%) | 3250 (354) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3585 | 3382 (365) | 65% | 65% | -4.4% (-6.3% to -2.4%) | 597 (253) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3585 | 3382 (365) | 65% | 65% | -4.4% (-6.3% to -2.4%) | 597 (253) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3331 | 3138 (370) | 63% | 62% | -1.6% (-3.9% to +0.7%) | 1509 (345) | -5.5% (-5.8% to -5.2%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3331 | 3138 (370) | 63% | 62% | -1.6% (-3.9% to +0.7%) | 1509 (345) | -5.5% (-5.8% to -5.2%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3914 | 3063 (354) | 53% | 54% | -3.8% (-6.8% to -0.8%) | 3423 (448) | -1.7% (-2.0% to -1.4%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 3018 | 2901 (349) | 52% | 51% | +3.2% (-0.6% to +7.1%) | 2614 (337) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2884 | 2726 (343) | 68% | 68% | -6.2% (-8.2% to -4.0%) | 51 (38) | -22.7% (-24.5% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2884 | 2726 (343) | 68% | 68% | -6.2% (-8.2% to -4.0%) | 51 (38) | -22.7% (-24.5% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2743 | 2619 (353) | 53% | 53% | +1.3% (-2.7% to +5.4%) | 2342 (357) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2574 | 2489 (212) | 60% | 62% | -5.8% (-8.5% to -2.9%) | 1207 (218) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2401 | 2299 (353) | 52% | 53% | +1.1% (-3.3% to +5.2%) | 2026 (348) | -2.4% (-2.6% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2393 | 2257 (343) | 70% | 68% | -3.9% (-6.3% to -1.6%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2393 | 2257 (343) | 70% | 68% | -3.9% (-6.3% to -1.6%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| sport = nba, stat/market = ra | 2164 | 2040 (350) | 68% | 68% | -6.3% (-8.9% to -3.7%) | 134 (98) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2164 | 2040 (350) | 68% | 68% | -6.3% (-8.9% to -3.7%) | 134 (98) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = under | 2190 | 2029 (365) | 66% | 62% | -0.5% (-3.7% to +2.5%) | 1959 (383) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2598 | 1884 (358) | 44% | 46% | -1.9% (-6.4% to +2.4%) | 2327 (452) | +1.6% (+1.3% to +2.0%) | +0.1% (-0.1% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1673 | 1606 (207) | 57% | 54% | +4.9% (+0.9% to +9.2%) | 1469 (197) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1687 | 1570 (349) | 45% | 46% | -1.5% (-6.4% to +3.4%) | 1558 (368) | +0.1% (-0.2% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1407 | 735 (280) | 44% | 48% | -4.6% (-11.3% to +2.1%) | 1225 (377) | +3.8% (+3.2% to +4.4%) | -1.6% (-2.2% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 764 | 735 (280) | 44% | 48% | -4.6% (-11.3% to +2.1%) | 703 (270) | +1.5% (+1.1% to +1.8%) | -1.1% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 706 | 671 (238) | 45% | 49% | -7.9% (-16.0% to -0.2%) | 636 (229) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 891 | 664 (273) | 44% | 48% | -5.0% (-11.8% to +1.7%) | 806 (346) | +1.8% (+1.5% to +2.1%) | -1.1% (-1.3% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 507 | 481 (232) | 67% | 63% | +1.6% (-4.6% to +7.5%) | 458 (224) | -5.7% (-6.0% to -5.5%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 507 | 481 (232) | 67% | 63% | +1.6% (-4.6% to +7.5%) | 458 (224) | -5.7% (-6.0% to -5.5%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 419 | 377 (200) | 41% | 46% | -7.8% (-18.0% to +3.6%) | 398 (215) | +2.1% (+1.6% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 404 | 358 (190) | 47% | 50% | -1.3% (-11.1% to +8.2%) | 360 (206) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.3% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 307 | 299 (194) | 65% | 68% | -7.2% (-16.0% to +1.5%) | 289 (188) | -3.3% (-3.8% to -2.8%) | +0.2% (-0.3% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 389 | 299 (194) | 65% | 68% | -7.2% (-16.0% to +1.5%) | 363 (252) | -3.2% (-3.6% to -2.8%) | +0.3% (-0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 311 | 298 (187) | 59% | 57% | +5.6% (-3.2% to +14.4%) | 273 (180) | -2.3% (-2.8% to -1.8%) | -0.8% (-1.2% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 210 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 199 (141) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 210 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 199 (141) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 178 | 135 (85) | 70% | 67% | +1.7% (-10.7% to +14.3%) | 163 (111) | -2.9% (-3.6% to -2.1%) | +0.7% (-0.0% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 180 | 135 (85) | 70% | 67% | +1.7% (-10.7% to +14.3%) | 165 (113) | -2.8% (-3.5% to -2.1%) | +0.6% (-0.0% to +1.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 146 | 133 (93) | 68% | 62% | +4.4% (-7.5% to +16.2%) | 130 (90) | -5.1% (-5.6% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 146 | 133 (93) | 68% | 62% | +4.4% (-7.5% to +16.2%) | 130 (90) | -5.1% (-5.6% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 180 | 118 (97) | 36% | 38% | -3.3% (-23.8% to +16.9%) | 159 (130) | +3.5% (+2.7% to +4.3%) | +0.3% (-0.4% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 520 | 75 (51) | 44% | 48% | -1.2% (-23.7% to +23.1%) | 423 (155) | +7.5% (+6.3% to +9.0%) | -2.5% (-4.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 328 | 0 (0) | – | – | – (–) | 253 (94) | +7.3% (+6.2% to +8.8%) | -1.2% (-2.2% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 184 | 0 (0) | – | – | – (–) | 154 (80) | +6.2% (+5.4% to +7.1%) | -1.3% (-1.9% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 109 | 0 (0) | – | – | – (–) | 94 (65) | -5.4% (-5.9% to -4.9%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 582 | 0 (0) | – | – | – (–) | 465 (101) | +6.9% (+6.2% to +7.7%) | -1.2% (-1.8% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 630 | 0 (0) | – | – | – (–) | 509 (101) | +6.4% (+5.7% to +7.2%) | -1.4% (-2.0% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 582 | 0 (0) | – | – | – (–) | 465 (101) | +6.9% (+6.2% to +7.7%) | -1.2% (-1.8% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 739 | 0 (0) | – | – | – (–) | 603 (102) | +4.6% (+3.9% to +5.3%) | -1.2% (-1.7% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 582 | 0 (0) | – | – | – (–) | 465 (101) | +6.9% (+6.2% to +7.7%) | -1.2% (-1.8% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| sport = nfl, stat/market = moneyline | 56 | 0 (0) | – | – | – (–) | 49 (39) | -3.6% (-4.1% to -3.1%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = receptions | 44 | 0 (0) | – | – | – (–) | 38 (29) | -3.6% (-5.3% to -2.1%) | -1.8% (-2.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| sport = soccer | 39 | 0 (0) | – | – | – (–) | 38 (28) | +7.1% (-2.2% to +19.9%) | -8.0% (-23.1% to +3.1%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 582 | 0 (0) | – | – | – (–) | 465 (101) | +6.9% (+6.2% to +7.7%) | -1.2% (-1.8% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = receptions | 44 | 0 (0) | – | – | – (–) | 38 (29) | -3.6% (-5.3% to -2.1%) | -1.8% (-2.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
