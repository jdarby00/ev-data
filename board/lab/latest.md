# Research lab report

Built 2027-01-01T11:13:20Z UTC from 30415 logged code candidates (28347 settled, 9238 with a close, 484 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 24040, ROI -5.1%; CLV n 4793 over 444 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 735, ROI -4.6%; CLV n 1218 over 373 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3572, ROI +1.1%; CLV n 3227 over 350 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 28347, ROI -4.3%; CLV n 8600 over 355 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 600 over 101 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 10055, ROI -5.5%; CLV n 4017 over 444 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 298, ROI +5.6%; CLV n 268 over 177 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 13985, ROI -4.9%; CLV n 783 over 291 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 299, ROI -7.2%; CLV n 362 over 251 games, -3.2%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3138, ROI -1.6%; CLV n 1504 over 343 games, -5.5%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4240, ROI -5.7%; CLV n 2783 over 351 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5162, ROI -3.3%; CLV n 1044 over 309 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4489, ROI -5.0%; CLV n 1599 over 342 games, -5.3%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 481, ROI +1.6%; CLV n 454 over 221 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +4.4%; CLV n 129 over 89 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3382, ROI -4.4%; CLV n 593 over 251 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 2040, ROI -6.3%; CLV n 134 over 98 games, -10.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2257, ROI -3.9%; CLV n 22 over 20 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2726, ROI -6.2%; CLV n 50 over 37 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 199 over 141 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5288, ROI +1.5%; CLV n 4895 over 402 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 22760, ROI -5.6%; CLV n 3517 over 384 games, -8.2%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 135, ROI +1.7%; CLV n 164 over 112 games, -2.8%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 25284, ROI -4.4%; CLV n 5836 over 406 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 3063, ROI -3.8%; CLV n 3402 over 444 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 17962, ROI -5.2%; CLV n 1938 over 430 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2299, ROI +1.1%; CLV n 2010 over 344 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1884, ROI -1.9%; CLV n 2313 over 447 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 6202, ROI -4.6%; CLV n 2977 over 359 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 14625, ROI -5.3%; CLV n 4598 over 421 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2619, ROI +1.3%; CLV n 2323 over 353 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 118, ROI -3.3%; CLV n 158 over 129 games, +3.5%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 252 over 93 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 153 over 79 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 9365, ROI -4.9%; CLV n 197 over 140 games, -7.5%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 24030, ROI -5.2%; CLV n 4780 over 443 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 664, ROI -5.0%; CLV n 799 over 342 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3578, ROI +1.3%; CLV n 3237 over 351 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 422 over 154 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2489, ROI -5.8%; CLV n 1202 over 217 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 17557, ROI -4.0%; CLV n 4660 over 412 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 8301, ROI -4.5%; CLV n 3376 over 426 games, -4.3%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8860, ROI -6.2%; CLV n 3548 over 479 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 19487, ROI -3.5%; CLV n 5690 over 355 games, -5.3%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 26741, ROI -4.9%; CLV n 7775 over 484 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1606, ROI +4.9%; CLV n 1463 over 196 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 735, ROI -4.6%; CLV n 698 over 267 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3572, ROI +1.1%; CLV n 3227 over 350 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 24040, ROI -5.1%; CLV n 4675 over 355 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 507 over 100 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 93 over 64 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 164, ROI -14.5%; CLV n 199 over 141 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 358, ROI -1.3%; CLV n 358 over 204 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 377, ROI -7.8%; CLV n 395 over 213 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2901, ROI +3.2%; CLV n 2594 over 333 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 671, ROI -7.9%; CLV n 633 over 227 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2029, ROI -0.5%; CLV n 1943 over 378 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 135, ROI +1.7%; CLV n 162 over 110 games, -2.9%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21712, ROI -5.5%; CLV n 2489 over 356 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3138, ROI -1.6%; CLV n 1504 over 343 games, -5.5%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4240, ROI -5.7%; CLV n 2783 over 351 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5162, ROI -3.3%; CLV n 1044 over 309 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4489, ROI -5.0%; CLV n 1599 over 342 games, -5.3%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 481, ROI +1.6%; CLV n 454 over 221 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 299, ROI -7.2%; CLV n 288 over 187 games, -3.3%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +4.4%; CLV n 129 over 89 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3382, ROI -4.4%; CLV n 593 over 251 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 2040, ROI -6.3%; CLV n 134 over 98 games, -10.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 463 over 100 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2257, ROI -3.9%; CLV n 22 over 20 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2726, ROI -6.2%; CLV n 50 over 37 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 30415 | 28347 (371) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 9238 (484) | -4.7% (-4.9% to -4.5%) | -0.1% (-0.3% to -0.0%) |  |
| sport = nba | 29637 | 28347 (371) | 65% | 65% | -4.3% (-5.2% to -3.4%) | 8600 (355) | -5.4% (-5.6% to -5.3%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 28742 | 26741 (370) | 65% | 65% | -4.9% (-5.8% to -3.9%) | 7775 (484) | -5.1% (-5.4% to -4.9%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 26520 | 25284 (371) | 66% | 66% | -4.4% (-5.4% to -3.4%) | 5836 (406) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 25317 | 24040 (371) | 68% | 67% | -5.1% (-6.2% to -4.1%) | 4793 (444) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 25182 | 24040 (371) | 68% | 67% | -5.1% (-6.2% to -4.1%) | 4675 (355) | -9.0% (-9.2% to -8.8%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 25305 | 24030 (371) | 68% | 67% | -5.2% (-6.2% to -4.1%) | 4780 (443) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 23875 | 22760 (370) | 67% | 67% | -5.6% (-6.9% to -4.5%) | 3517 (384) | -8.2% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 22760 | 21712 (364) | 68% | 68% | -5.5% (-6.8% to -4.3%) | 2489 (356) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 20202 | 19487 (371) | 65% | 64% | -3.5% (-4.6% to -2.4%) | 5690 (355) | -5.3% (-5.4% to -5.1%) | +0.1% (+0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 18974 | 17962 (367) | 70% | 69% | -5.2% (-6.4% to -4.0%) | 1938 (430) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 19041 | 17557 (331) | 66% | 66% | -4.0% (-5.1% to -2.9%) | 4660 (412) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 15419 | 14625 (371) | 64% | 64% | -5.3% (-6.5% to -4.0%) | 4598 (421) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 14648 | 13985 (358) | 71% | 71% | -4.9% (-6.1% to -3.7%) | 783 (291) | -9.4% (-10.1% to -8.8%) | -0.4% (-0.6% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10676 | 10055 (371) | 63% | 62% | -5.5% (-7.0% to -4.0%) | 4017 (444) | -8.7% (-8.9% to -8.5%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9845 | 9365 (344) | 73% | 73% | -4.9% (-6.2% to -3.7%) | 197 (140) | -7.5% (-8.9% to -6.1%) | +0.1% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 10213 | 8860 (365) | 64% | 65% | -6.2% (-7.9% to -4.3%) | 3548 (479) | -3.9% (-4.3% to -3.5%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 8800 | 8301 (352) | 63% | 63% | -4.5% (-6.1% to -2.9%) | 3376 (426) | -4.3% (-4.5% to -4.0%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6474 | 6202 (371) | 62% | 61% | -4.6% (-6.3% to -2.9%) | 2977 (359) | -8.2% (-8.4% to -8.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5570 | 5288 (370) | 57% | 55% | +1.5% (-1.1% to +4.0%) | 4895 (402) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5385 | 5162 (370) | 65% | 64% | -3.3% (-4.9% to -1.8%) | 1044 (309) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5385 | 5162 (370) | 65% | 64% | -3.3% (-4.9% to -1.8%) | 1044 (309) | -3.8% (-4.1% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4663 | 4489 (368) | 62% | 63% | -5.0% (-7.0% to -3.2%) | 1599 (342) | -5.3% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4663 | 4489 (368) | 62% | 63% | -5.0% (-7.0% to -3.2%) | 1599 (342) | -5.3% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4435 | 4240 (371) | 62% | 63% | -5.7% (-7.5% to -3.7%) | 2783 (351) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4435 | 4240 (371) | 62% | 63% | -5.7% (-7.5% to -3.7%) | 2783 (351) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4782 | 4009 (367) | 49% | 49% | -0.3% (-3.5% to +2.8%) | 4170 (455) | -0.2% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3705 | 3578 (366) | 51% | 50% | +1.3% (-2.4% to +4.8%) | 3237 (351) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3697 | 3572 (366) | 50% | 50% | +1.1% (-2.5% to +4.6%) | 3227 (350) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3697 | 3572 (366) | 50% | 50% | +1.1% (-2.5% to +4.6%) | 3227 (350) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3543 | 3382 (365) | 65% | 65% | -4.4% (-6.3% to -2.4%) | 593 (251) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3543 | 3382 (365) | 65% | 65% | -4.4% (-6.3% to -2.4%) | 593 (251) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3296 | 3138 (370) | 63% | 62% | -1.6% (-3.9% to +0.7%) | 1504 (343) | -5.5% (-5.8% to -5.2%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3296 | 3138 (370) | 63% | 62% | -1.6% (-3.9% to +0.7%) | 1504 (343) | -5.5% (-5.8% to -5.2%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3895 | 3063 (354) | 53% | 54% | -3.8% (-6.8% to -0.8%) | 3402 (444) | -1.7% (-2.0% to -1.4%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2998 | 2901 (349) | 52% | 51% | +3.2% (-0.6% to +7.1%) | 2594 (333) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2851 | 2726 (343) | 68% | 68% | -6.2% (-8.2% to -4.0%) | 50 (37) | -22.7% (-24.6% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2851 | 2726 (343) | 68% | 68% | -6.2% (-8.2% to -4.0%) | 50 (37) | -22.7% (-24.6% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2724 | 2619 (353) | 53% | 53% | +1.3% (-2.7% to +5.4%) | 2323 (353) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2574 | 2489 (212) | 60% | 62% | -5.8% (-8.5% to -2.9%) | 1202 (217) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2384 | 2299 (353) | 52% | 53% | +1.1% (-3.3% to +5.2%) | 2010 (344) | -2.4% (-2.6% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2372 | 2257 (343) | 70% | 68% | -3.9% (-6.3% to -1.6%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2372 | 2257 (343) | 70% | 68% | -3.9% (-6.3% to -1.6%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| sport = nba, stat/market = ra | 2135 | 2040 (350) | 68% | 68% | -6.3% (-8.9% to -3.7%) | 134 (98) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2135 | 2040 (350) | 68% | 68% | -6.3% (-8.9% to -3.7%) | 134 (98) | -10.5% (-12.4% to -8.7%) | -2.5% (-3.4% to -1.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = under | 2171 | 2029 (365) | 66% | 62% | -0.5% (-3.7% to +2.5%) | 1943 (378) | -6.5% (-6.7% to -6.3%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2583 | 1884 (358) | 44% | 46% | -1.9% (-6.4% to +2.4%) | 2313 (447) | +1.6% (+1.3% to +2.0%) | +0.1% (-0.1% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1673 | 1606 (207) | 57% | 54% | +4.9% (+0.9% to +9.2%) | 1463 (196) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1675 | 1570 (349) | 45% | 46% | -1.5% (-6.4% to +3.4%) | 1550 (364) | +0.1% (-0.1% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1401 | 735 (280) | 44% | 48% | -4.6% (-11.3% to +2.1%) | 1218 (373) | +3.8% (+3.2% to +4.3%) | -1.6% (-2.2% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 758 | 735 (280) | 44% | 48% | -4.6% (-11.3% to +2.1%) | 698 (267) | +1.4% (+1.1% to +1.8%) | -1.2% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 699 | 671 (238) | 45% | 49% | -7.9% (-16.0% to -0.2%) | 633 (227) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 886 | 664 (273) | 44% | 48% | -5.0% (-11.8% to +1.7%) | 799 (342) | +1.8% (+1.4% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 506 | 481 (232) | 67% | 63% | +1.6% (-4.6% to +7.5%) | 454 (221) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 506 | 481 (232) | 67% | 63% | +1.6% (-4.6% to +7.5%) | 454 (221) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 416 | 377 (200) | 41% | 46% | -7.8% (-18.0% to +3.6%) | 395 (213) | +2.1% (+1.6% to +2.6%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 401 | 358 (190) | 47% | 50% | -1.3% (-11.1% to +8.2%) | 358 (204) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.4% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 305 | 299 (194) | 65% | 68% | -7.2% (-16.0% to +1.5%) | 288 (187) | -3.3% (-3.8% to -2.8%) | +0.1% (-0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 387 | 299 (194) | 65% | 68% | -7.2% (-16.0% to +1.5%) | 362 (251) | -3.2% (-3.6% to -2.8%) | +0.3% (-0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 309 | 298 (187) | 59% | 57% | +5.6% (-3.2% to +14.4%) | 268 (177) | -2.3% (-2.7% to -1.8%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 209 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 199 (141) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 209 | 164 (109) | 60% | 68% | -14.5% (-26.1% to -2.7%) | 199 (141) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 177 | 135 (85) | 70% | 67% | +1.7% (-10.7% to +14.3%) | 162 (110) | -2.9% (-3.6% to -2.1%) | +0.7% (-0.0% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 179 | 135 (85) | 70% | 67% | +1.7% (-10.7% to +14.3%) | 164 (112) | -2.8% (-3.5% to -2.1%) | +0.6% (-0.0% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 146 | 133 (93) | 68% | 62% | +4.4% (-7.5% to +16.2%) | 129 (89) | -5.1% (-5.7% to -4.5%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 146 | 133 (93) | 68% | 62% | +4.4% (-7.5% to +16.2%) | 129 (89) | -5.1% (-5.7% to -4.5%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 178 | 118 (97) | 36% | 38% | -3.3% (-23.8% to +16.9%) | 158 (129) | +3.5% (+2.6% to +4.2%) | +0.3% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 519 | 75 (51) | 44% | 48% | -1.2% (-23.7% to +23.1%) | 422 (154) | +7.5% (+6.3% to +9.0%) | -2.5% (-4.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 328 | 0 (0) | – | – | – (–) | 252 (93) | +7.3% (+6.1% to +8.7%) | -1.2% (-2.3% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 184 | 0 (0) | – | – | – (–) | 153 (79) | +6.2% (+5.4% to +7.1%) | -1.4% (-1.9% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 109 | 0 (0) | – | – | – (–) | 93 (64) | -5.4% (-5.9% to -4.9%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 582 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 630 | 0 (0) | – | – | – (–) | 507 (100) | +6.4% (+5.7% to +7.2%) | -1.4% (-2.0% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 582 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 739 | 0 (0) | – | – | – (–) | 600 (101) | +4.6% (+3.9% to +5.3%) | -1.2% (-1.7% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 582 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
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
| stat/market = anytime_td | 582 | 0 (0) | – | – | – (–) | 463 (100) | +6.9% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = receptions | 44 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
