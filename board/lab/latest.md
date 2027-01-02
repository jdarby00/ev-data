# Research lab report

Built 2027-01-02T11:13:33Z UTC from 30892 logged code candidates (28787 settled, 9442 with a close, 495 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 24401, ROI -5.1%; CLV n 4897 over 455 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 746, ROI -5.1%; CLV n 1236 over 383 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3640, ROI +0.9%; CLV n 3309 over 360 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 28787, ROI -4.4%; CLV n 8801 over 365 games, -5.5%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 603 over 102 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 10211, ROI -5.5%; CLV n 4101 over 455 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 303, ROI +6.2%; CLV n 276 over 182 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 14190, ROI -4.9%; CLV n 803 over 299 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 303, ROI -6.7%; CLV n 367 over 255 games, -3.2%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3187, ROI -1.6%; CLV n 1537 over 351 games, -5.5%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4308, ROI -5.8%; CLV n 2852 over 361 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5244, ROI -3.5%; CLV n 1073 over 318 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4555, ROI -5.0%; CLV n 1632 over 351 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 482, ROI +1.3%; CLV n 459 over 225 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +4.4%; CLV n 130 over 90 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3450, ROI -4.6%; CLV n 614 over 258 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 2071, ROI -6.1%; CLV n 136 over 100 games, -10.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 38 over 29 games, -3.6%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2285, ROI -3.8%; CLV n 22 over 20 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2769, ROI -6.1%; CLV n 53 over 40 games, -22.8%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 167, ROI -13.7%; CLV n 202 over 143 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 5376, ROI +1.1%; CLV n 5012 over 413 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 23108, ROI -5.6%; CLV n 3597 over 394 games, -8.2%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 136, ROI +1.9%; CLV n 166 over 114 games, -2.8%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 25671, ROI -4.5%; CLV n 5970 over 416 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 3116, ROI -3.8%; CLV n 3472 over 454 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 18239, ROI -5.2%; CLV n 1987 over 440 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2348, ROI +0.4%; CLV n 2068 over 353 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1912, ROI -1.8%; CLV n 2354 over 458 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 6288, ROI -4.5%; CLV n 3033 over 369 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 14843, ROI -5.3%; CLV n 4698 over 432 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2671, ROI +0.7%; CLV n 2386 over 362 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 121, ROI -3.4%; CLV n 162 over 132 games, +3.4%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 253 over 94 games, +7.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 154 over 80 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 9508, ROI -4.8%; CLV n 201 over 143 games, -7.5%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 24391, ROI -5.2%; CLV n 4885 over 454 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 674, ROI -5.3%; CLV n 816 over 351 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3646, ROI +1.1%; CLV n 3317 over 361 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 76, ROI -2.5%; CLV n 424 over 156 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2506, ROI -5.7%; CLV n 1215 over 221 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 17834, ROI -4.1%; CLV n 4756 over 423 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 8447, ROI -4.7%; CLV n 3471 over 435 games, -4.3%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8966, ROI -6.2%; CLV n 3602 over 490 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 19821, ROI -3.6%; CLV n 5840 over 365 games, -5.3%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 27156, ROI -4.9%; CLV n 7947 over 495 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1631, ROI +4.8%; CLV n 1495 over 201 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 746, ROI -5.1%; CLV n 714 over 276 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3640, ROI +0.9%; CLV n 3309 over 360 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 24401, ROI -5.1%; CLV n 4778 over 365 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 509 over 101 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 94 over 65 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 167, ROI -13.7%; CLV n 202 over 143 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 366, ROI -2.9%; CLV n 368 over 210 games, +1.5%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 380, ROI -7.2%; CLV n 401 over 217 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2956, ROI +2.8%; CLV n 2660 over 342 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 684, ROI -7.2%; CLV n 649 over 234 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2054, ROI -0.5%; CLV n 1984 over 388 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 136, ROI +1.9%; CLV n 164 over 112 games, -2.9%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 22044, ROI -5.6%; CLV n 2547 over 366 games, -11.6%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 3187, ROI -1.6%; CLV n 1537 over 351 games, -5.5%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 4308, ROI -5.8%; CLV n 2852 over 361 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 5244, ROI -3.5%; CLV n 1073 over 318 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4555, ROI -5.0%; CLV n 1632 over 351 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 482, ROI +1.3%; CLV n 459 over 225 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 303, ROI -6.7%; CLV n 293 over 191 games, -3.3%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI +4.4%; CLV n 130 over 90 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3450, ROI -4.6%; CLV n 614 over 258 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 2071, ROI -6.1%; CLV n 136 over 100 games, -10.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 465 over 101 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 49 over 39 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 38 over 29 games, -3.6%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2285, ROI -3.8%; CLV n 22 over 20 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2769, ROI -6.1%; CLV n 53 over 40 games, -22.8%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 30892 | 28787 (377) | 65% | 65% | -4.4% (-5.3% to -3.5%) | 9442 (495) | -4.8% (-5.0% to -4.5%) | -0.1% (-0.3% to -0.0%) |  |
| sport = nba | 30114 | 28787 (377) | 65% | 65% | -4.4% (-5.3% to -3.5%) | 8801 (365) | -5.5% (-5.6% to -5.3%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 29193 | 27156 (376) | 65% | 65% | -4.9% (-5.9% to -4.0%) | 7947 (495) | -5.1% (-5.4% to -4.9%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 26943 | 25671 (377) | 66% | 66% | -4.5% (-5.5% to -3.4%) | 5970 (416) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 25715 | 24401 (377) | 68% | 67% | -5.1% (-6.2% to -4.1%) | 4897 (455) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 25580 | 24401 (377) | 68% | 67% | -5.1% (-6.2% to -4.1%) | 4778 (365) | -9.0% (-9.2% to -8.8%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 25703 | 24391 (377) | 68% | 67% | -5.2% (-6.2% to -4.1%) | 4885 (454) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 24256 | 23108 (376) | 67% | 67% | -5.6% (-6.9% to -4.5%) | 3597 (394) | -8.2% (-8.6% to -7.9%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 23125 | 22044 (370) | 68% | 68% | -5.6% (-6.7% to -4.3%) | 2547 (366) | -11.6% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 20551 | 19821 (377) | 65% | 64% | -3.6% (-4.7% to -2.5%) | 5840 (365) | -5.3% (-5.5% to -5.1%) | +0.1% (+0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 19280 | 18239 (373) | 70% | 69% | -5.2% (-6.4% to -4.1%) | 1987 (440) | -9.4% (-9.8% to -9.1%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 19350 | 17834 (337) | 66% | 66% | -4.1% (-5.1% to -3.0%) | 4756 (423) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 15658 | 14843 (377) | 64% | 64% | -5.3% (-6.6% to -4.1%) | 4698 (432) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 14874 | 14190 (364) | 71% | 71% | -4.9% (-6.1% to -3.7%) | 803 (299) | -9.4% (-10.1% to -8.8%) | -0.4% (-0.6% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10848 | 10211 (377) | 62% | 62% | -5.5% (-7.0% to -4.1%) | 4101 (455) | -8.7% (-8.9% to -8.5%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 10004 | 9508 (350) | 73% | 73% | -4.8% (-6.1% to -3.6%) | 201 (143) | -7.5% (-8.9% to -6.2%) | +0.1% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 10341 | 8966 (371) | 64% | 65% | -6.2% (-8.0% to -4.3%) | 3602 (490) | -3.9% (-4.3% to -3.5%) | -0.5% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 8950 | 8447 (357) | 63% | 63% | -4.7% (-6.2% to -3.1%) | 3471 (435) | -4.3% (-4.6% to -4.0%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6568 | 6288 (377) | 62% | 61% | -4.5% (-6.3% to -2.8%) | 3033 (369) | -8.2% (-8.4% to -8.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5662 | 5376 (376) | 57% | 55% | +1.1% (-1.4% to +3.7%) | 5012 (413) | -3.5% (-3.6% to -3.3%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5472 | 5244 (376) | 65% | 64% | -3.5% (-5.1% to -2.0%) | 1073 (318) | -3.8% (-4.2% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5472 | 5244 (376) | 65% | 64% | -3.5% (-5.1% to -2.0%) | 1073 (318) | -3.8% (-4.2% to -3.5%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4734 | 4555 (374) | 62% | 63% | -5.0% (-6.9% to -3.3%) | 1632 (351) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4734 | 4555 (374) | 62% | 63% | -5.0% (-6.9% to -3.3%) | 1632 (351) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4510 | 4308 (377) | 62% | 63% | -5.8% (-7.5% to -3.8%) | 2852 (361) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4510 | 4308 (377) | 62% | 63% | -5.8% (-7.5% to -3.8%) | 2852 (361) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4856 | 4083 (373) | 48% | 49% | -0.6% (-3.9% to +2.5%) | 4262 (466) | -0.2% (-0.4% to +0.0%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3773 | 3646 (372) | 51% | 50% | +1.1% (-2.6% to +4.5%) | 3317 (361) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3765 | 3640 (372) | 50% | 50% | +0.9% (-2.7% to +4.2%) | 3309 (360) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3765 | 3640 (372) | 50% | 50% | +0.9% (-2.7% to +4.2%) | 3309 (360) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3614 | 3450 (371) | 65% | 65% | -4.6% (-6.5% to -2.8%) | 614 (258) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3614 | 3450 (371) | 65% | 65% | -4.6% (-6.5% to -2.8%) | 614 (258) | -4.5% (-4.9% to -4.1%) | +0.3% (+0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3349 | 3187 (376) | 63% | 62% | -1.6% (-3.9% to +0.7%) | 1537 (351) | -5.5% (-5.8% to -5.2%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3349 | 3187 (376) | 63% | 62% | -1.6% (-3.9% to +0.7%) | 1537 (351) | -5.5% (-5.8% to -5.2%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3949 | 3116 (360) | 53% | 54% | -3.8% (-6.7% to -0.8%) | 3472 (454) | -1.7% (-2.0% to -1.4%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 3053 | 2956 (354) | 52% | 51% | +2.8% (-1.2% to +6.7%) | 2660 (342) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2898 | 2769 (349) | 68% | 68% | -6.1% (-8.1% to -4.0%) | 53 (40) | -22.8% (-24.5% to -21.1%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2898 | 2769 (349) | 68% | 68% | -6.1% (-8.1% to -4.0%) | 53 (40) | -22.8% (-24.5% to -21.1%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2776 | 2671 (358) | 52% | 53% | +0.7% (-3.3% to +4.7%) | 2386 (362) | -2.1% (-2.3% to -2.0%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2592 | 2506 (215) | 60% | 62% | -5.7% (-8.3% to -2.8%) | 1215 (221) | -3.6% (-3.9% to -3.2%) | -0.4% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2433 | 2348 (358) | 52% | 53% | +0.4% (-3.8% to +4.7%) | 2068 (353) | -2.4% (-2.6% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2404 | 2285 (348) | 70% | 68% | -3.8% (-6.2% to -1.5%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2404 | 2285 (348) | 70% | 68% | -3.8% (-6.2% to -1.5%) | 22 (20) | -20.5% (-23.4% to -17.3%) | -6.8% (3 games) | IN-SAMPLE SIGNAL: negative ROI |
| sport = nba, stat/market = ra | 2171 | 2071 (356) | 68% | 68% | -6.1% (-8.7% to -3.5%) | 136 (100) | -10.5% (-12.5% to -8.7%) | -2.5% (-3.4% to -1.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2171 | 2071 (356) | 68% | 68% | -6.1% (-8.7% to -3.5%) | 136 (100) | -10.5% (-12.5% to -8.7%) | -2.5% (-3.4% to -1.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = under | 2200 | 2054 (370) | 66% | 62% | -0.5% (-3.5% to +2.4%) | 1984 (388) | -6.5% (-6.7% to -6.3%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2611 | 1912 (364) | 44% | 46% | -1.8% (-6.1% to +2.4%) | 2354 (458) | +1.6% (+1.3% to +2.0%) | +0.2% (-0.1% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1699 | 1631 (211) | 57% | 54% | +4.8% (+0.8% to +9.0%) | 1495 (201) | -2.7% (-2.9% to -2.5%) | -0.1% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1699 | 1594 (354) | 45% | 46% | -1.3% (-6.0% to +3.5%) | 1581 (373) | +0.1% (-0.1% to +0.3%) | +0.7% (+0.5% to +1.0%) | hypothesis (range includes zero) |
| lane = value | 1412 | 746 (286) | 44% | 48% | -5.1% (-11.7% to +1.6%) | 1236 (383) | +3.7% (+3.2% to +4.3%) | -1.6% (-2.2% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 769 | 746 (286) | 44% | 48% | -5.1% (-11.7% to +1.6%) | 714 (276) | +1.4% (+1.1% to +1.8%) | -1.1% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 712 | 684 (243) | 45% | 49% | -7.2% (-15.5% to +0.3%) | 649 (234) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 896 | 674 (278) | 44% | 48% | -5.3% (-11.9% to +1.4%) | 816 (351) | +1.7% (+1.4% to +2.0%) | -1.1% (-1.3% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 507 | 482 (233) | 67% | 63% | +1.3% (-5.0% to +7.7%) | 459 (225) | -5.7% (-6.0% to -5.5%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 507 | 482 (233) | 67% | 63% | +1.3% (-5.0% to +7.7%) | 459 (225) | -5.7% (-6.0% to -5.5%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 419 | 380 (202) | 41% | 46% | -7.2% (-17.6% to +3.5%) | 401 (217) | +2.1% (+1.6% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 409 | 366 (194) | 46% | 50% | -2.9% (-11.8% to +6.3%) | 368 (210) | +1.5% (+0.6% to +2.7%) | -1.6% (-3.2% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = moneyline | 309 | 303 (197) | 65% | 68% | -6.7% (-15.4% to +1.9%) | 293 (191) | -3.3% (-3.8% to -2.8%) | +0.1% (-0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 391 | 303 (197) | 65% | 68% | -6.7% (-15.4% to +1.9%) | 367 (255) | -3.2% (-3.6% to -2.8%) | +0.3% (-0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Lean | 314 | 303 (189) | 60% | 57% | +6.2% (-2.4% to +15.0%) | 276 (182) | -2.3% (-2.8% to -1.8%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 212 | 167 (111) | 61% | 68% | -13.7% (-24.9% to -2.7%) | 202 (143) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 212 | 167 (111) | 61% | 68% | -13.7% (-24.9% to -2.7%) | 202 (143) | -3.6% (-4.0% to -3.1%) | +0.0% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 178 | 136 (86) | 71% | 68% | +1.9% (-10.6% to +14.4%) | 164 (112) | -2.9% (-3.6% to -2.2%) | +0.7% (-0.0% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 180 | 136 (86) | 71% | 68% | +1.9% (-10.6% to +14.4%) | 166 (114) | -2.8% (-3.5% to -2.1%) | +0.6% (-0.0% to +1.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 146 | 133 (93) | 68% | 62% | +4.4% (-7.5% to +16.2%) | 130 (90) | -5.1% (-5.6% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 146 | 133 (93) | 68% | 62% | +4.4% (-7.5% to +16.2%) | 130 (90) | -5.1% (-5.6% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 181 | 121 (99) | 36% | 38% | -3.4% (-22.5% to +17.2%) | 162 (132) | +3.4% (+2.6% to +4.2%) | +0.3% (-0.4% to +1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 520 | 76 (52) | 43% | 48% | -2.5% (-25.8% to +20.9%) | 424 (156) | +7.5% (+6.3% to +9.0%) | -2.5% (-4.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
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
