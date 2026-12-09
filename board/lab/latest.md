# Research lab report

Built 2026-12-09T11:11:38Z UTC from 17837 logged code candidates (16559 settled, 6016 with a close, 280 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 13660, ROI -4.7%; CLV n 2970 over 257 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 531, ROI -8.3%; CLV n 828 over 234 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2368, ROI +0.2%; CLV n 2218 over 206 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16559, ROI -4.1%; CLV n 5633 over 207 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 363 over 57 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5763, ROI -4.6%; CLV n 2517 over 257 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 187, ROI +7.6%; CLV n 177 over 115 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 7897, ROI -4.8%; CLV n 456 over 170 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 172, ROI -9.6%; CLV n 219 over 148 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1910, ROI -2.5%; CLV n 1010 over 203 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2589, ROI -7.2%; CLV n 1809 over 206 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3045, ROI -3.4%; CLV n 723 over 193 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2499, ROI -2.7%; CLV n 1018 over 201 games, -4.7%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 279, ROI +9.3%; CLV n 279 over 134 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 81, ROI +10.7%; CLV n 81 over 51 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2007, ROI -3.1%; CLV n 409 over 165 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1159, ROI -7.3%; CLV n 89 over 61 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1255, ROI -4.7%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1563, ROI -5.6%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI -9.8%; CLV n 122 over 83 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3391, ROI +0.7%; CLV n 3232 over 227 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12996, ROI -5.3%; CLV n 2272 over 224 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 73, ROI -9.2%; CLV n 97 over 65 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 14472, ROI -4.0%; CLV n 3671 over 239 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2087, ROI -4.7%; CLV n 2345 over 265 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 10118, ROI -4.9%; CLV n 1166 over 249 games, -9.3%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1536, ROI -2.2%; CLV n 1381 over 201 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1286, ROI -1.6%; CLV n 1588 over 262 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3619, ROI -3.6%; CLV n 1881 over 208 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 8363, ROI -4.6%; CLV n 2855 over 241 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1749, ROI -1.5%; CLV n 1594 over 205 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 71, ROI -8.2%; CLV n 102 over 81 games, +4.3%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 154 over 53 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 101 over 48 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5247, ROI -4.9%; CLV n 116 over 82 games, -6.9%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 13648, ROI -4.7%; CLV n 2958 over 257 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 471, ROI -8.8%; CLV n 554 over 213 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2377, ROI +0.4%; CLV n 2227 over 206 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 63, ROI -2.7%; CLV n 277 over 99 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1946, ROI -6.3%; CLV n 1027 over 180 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 9604, ROI -3.5%; CLV n 2760 over 230 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5009, ROI -4.4%; CLV n 2229 over 262 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5380, ROI -6.7%; CLV n 2310 over 277 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 11179, ROI -2.9%; CLV n 3706 over 207 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 15418, ROI -4.8%; CLV n 4940 over 280 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1141, ROI +5.2%; CLV n 1076 over 121 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 531, ROI -8.3%; CLV n 515 over 175 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2368, ROI +0.2%; CLV n 2218 over 206 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 13660, ROI -4.7%; CLV n 2900 over 207 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 308 over 57 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 55 over 35 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI -9.8%; CLV n 122 over 83 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 255, ROI -9.2%; CLV n 245 over 132 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 276, ROI -7.5%; CLV n 290 over 143 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1887, ROI +2.0%; CLV n 1746 over 199 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 481, ROI -6.9%; CLV n 472 over 151 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1249, ROI +0.7%; CLV n 1241 over 219 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 73, ROI -9.2%; CLV n 97 over 65 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12239, ROI -5.2%; CLV n 1510 over 207 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1910, ROI -2.5%; CLV n 1010 over 203 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2589, ROI -7.2%; CLV n 1809 over 206 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3045, ROI -3.4%; CLV n 723 over 193 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2499, ROI -2.7%; CLV n 1018 over 201 games, -4.7%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 279, ROI +9.3%; CLV n 279 over 134 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 172, ROI -9.6%; CLV n 172 over 107 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 81, ROI +10.7%; CLV n 81 over 51 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2007, ROI -3.1%; CLV n 409 over 165 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1159, ROI -7.3%; CLV n 89 over 61 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 293 over 57 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 32 over 26 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1255, ROI -4.7%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1563, ROI -5.6%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 17837 | 16559 (209) | 64% | 64% | -4.1% (-5.3% to -2.9%) | 6016 (280) | -4.5% (-4.8% to -4.2%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 17333 | 16559 (209) | 64% | 64% | -4.1% (-5.3% to -2.9%) | 5633 (207) | -5.1% (-5.3% to -5.0%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 16643 | 15418 (208) | 65% | 65% | -4.8% (-6.2% to -3.5%) | 4940 (280) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 15200 | 14472 (209) | 66% | 66% | -4.0% (-5.4% to -2.6%) | 3671 (239) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 14421 | 13660 (209) | 68% | 67% | -4.7% (-6.2% to -3.2%) | 2970 (257) | -8.8% (-9.0% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 14337 | 13660 (209) | 68% | 67% | -4.7% (-6.2% to -3.2%) | 2900 (207) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 14409 | 13648 (209) | 68% | 67% | -4.7% (-6.2% to -3.3%) | 2958 (257) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 13645 | 12996 (208) | 67% | 67% | -5.3% (-7.0% to -3.6%) | 2272 (224) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 12844 | 12239 (202) | 68% | 68% | -5.2% (-6.9% to -3.6%) | 1510 (207) | -11.3% (-11.7% to -10.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 11644 | 11179 (209) | 65% | 64% | -2.9% (-4.4% to -1.3%) | 3706 (207) | -5.0% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 10724 | 10118 (205) | 70% | 69% | -4.9% (-6.4% to -3.4%) | 1166 (249) | -9.3% (-9.7% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 10474 | 9604 (181) | 66% | 65% | -3.5% (-5.0% to -2.0%) | 2760 (230) | -5.3% (-5.7% to -4.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 8825 | 8363 (209) | 64% | 64% | -4.6% (-6.4% to -2.9%) | 2855 (241) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 8294 | 7897 (196) | 71% | 71% | -4.8% (-6.3% to -3.2%) | 456 (170) | -9.2% (-9.8% to -8.6%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 6130 | 5763 (209) | 63% | 62% | -4.6% (-6.5% to -2.6%) | 2517 (257) | -8.6% (-8.9% to -8.2%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6193 | 5380 (205) | 63% | 65% | -6.7% (-9.0% to -4.5%) | 2310 (277) | -3.6% (-4.1% to -3.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5542 | 5247 (182) | 73% | 73% | -4.9% (-6.6% to -3.2%) | 116 (82) | -6.9% (-8.2% to -5.8%) | -0.3% (-0.8% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5343 | 5009 (208) | 63% | 63% | -4.4% (-6.5% to -2.3%) | 2229 (262) | -4.0% (-4.4% to -3.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3776 | 3619 (209) | 62% | 61% | -3.6% (-5.7% to -1.5%) | 1881 (208) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3564 | 3391 (208) | 56% | 55% | +0.7% (-2.7% to +4.0%) | 3232 (227) | -3.4% (-3.7% to -3.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3167 | 3045 (208) | 64% | 64% | -3.4% (-5.6% to -1.2%) | 723 (193) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3167 | 3045 (208) | 64% | 64% | -3.4% (-5.6% to -1.2%) | 723 (193) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3222 | 2712 (208) | 48% | 49% | -2.0% (-5.9% to +1.9%) | 2866 (264) | -0.3% (-0.6% to +0.0%) | +0.2% (-0.0% to +0.4%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2712 | 2589 (209) | 61% | 62% | -7.2% (-9.5% to -4.9%) | 1809 (206) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2712 | 2589 (209) | 61% | 62% | -7.2% (-9.5% to -4.9%) | 1809 (206) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2592 | 2499 (206) | 63% | 62% | -2.7% (-5.5% to -0.2%) | 1018 (201) | -4.7% (-5.2% to -4.3%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2592 | 2499 (206) | 63% | 62% | -2.7% (-5.5% to -0.2%) | 1018 (201) | -4.7% (-5.2% to -4.3%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2453 | 2377 (208) | 50% | 50% | +0.4% (-4.1% to +4.9%) | 2227 (206) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2444 | 2368 (208) | 50% | 50% | +0.2% (-4.5% to +4.7%) | 2218 (206) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2444 | 2368 (208) | 50% | 50% | +0.2% (-4.5% to +4.7%) | 2218 (206) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2637 | 2087 (209) | 52% | 54% | -4.7% (-8.5% to -0.9%) | 2345 (265) | -1.8% (-2.1% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2105 | 2007 (203) | 66% | 65% | -3.1% (-5.5% to -0.5%) | 409 (165) | -4.2% (-4.7% to -3.7%) | +0.4% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2105 | 2007 (203) | 66% | 65% | -3.1% (-5.5% to -0.5%) | 409 (165) | -4.2% (-4.7% to -3.7%) | +0.4% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2020 | 1946 (173) | 59% | 61% | -6.3% (-9.5% to -3.2%) | 1027 (180) | -3.4% (-3.7% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2012 | 1910 (208) | 62% | 61% | -2.5% (-5.5% to +0.7%) | 1010 (203) | -5.2% (-5.5% to -4.8%) | -0.3% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2012 | 1910 (208) | 62% | 61% | -2.5% (-5.5% to +0.7%) | 1010 (203) | -5.2% (-5.5% to -4.8%) | -0.3% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1946 | 1887 (201) | 51% | 51% | +2.0% (-2.9% to +7.2%) | 1746 (199) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1812 | 1749 (202) | 51% | 53% | -1.5% (-6.6% to +3.6%) | 1594 (205) | -2.1% (-2.4% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1640 | 1563 (181) | 68% | 68% | -5.6% (-8.3% to -2.6%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1640 | 1563 (181) | 68% | 68% | -5.6% (-8.3% to -2.6%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1590 | 1536 (202) | 51% | 53% | -2.2% (-7.5% to +3.1%) | 1381 (201) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1747 | 1286 (206) | 44% | 46% | -1.6% (-7.0% to +3.8%) | 1588 (262) | +1.6% (+1.1% to +2.0%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1320 | 1255 (182) | 69% | 68% | -4.7% (-7.8% to -1.8%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1320 | 1255 (182) | 69% | 68% | -4.7% (-7.8% to -1.8%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1345 | 1249 (208) | 66% | 62% | +0.7% (-3.4% to +4.8%) | 1241 (219) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1215 | 1159 (189) | 67% | 68% | -7.3% (-11.2% to -3.7%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1215 | 1159 (189) | 67% | 68% | -7.3% (-11.2% to -3.7%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1194 | 1141 (123) | 56% | 53% | +5.2% (+0.1% to +9.9%) | 1076 (121) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1141 | 1079 (204) | 45% | 46% | -0.6% (-6.0% to +4.9%) | 1091 (215) | +0.0% (-0.3% to +0.3%) | +0.5% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 972 | 531 (179) | 42% | 48% | -8.3% (-16.1% to -0.5%) | 828 (234) | +3.7% (+3.0% to +4.6%) | -1.3% (-1.7% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 552 | 531 (179) | 42% | 48% | -8.3% (-16.1% to -0.5%) | 515 (175) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 498 | 481 (152) | 45% | 49% | -6.9% (-16.7% to +2.7%) | 472 (151) | -1.4% (-1.8% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 616 | 471 (173) | 42% | 48% | -8.8% (-17.1% to -0.6%) | 554 (213) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 299 | 279 (134) | 72% | 63% | +9.3% (+1.7% to +16.8%) | 279 (134) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 299 | 279 (134) | 72% | 63% | +9.3% (+1.7% to +16.8%) | 279 (134) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 303 | 276 (135) | 41% | 46% | -7.5% (-19.2% to +5.2%) | 290 (143) | +2.2% (+1.6% to +2.9%) | -1.8% (-2.3% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 273 | 255 (127) | 44% | 50% | -9.2% (-20.8% to +2.4%) | 245 (132) | +1.7% (+0.4% to +3.6%) | -1.1% (-1.7% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 191 | 187 (118) | 60% | 57% | +7.6% (-2.9% to +18.0%) | 177 (115) | -2.3% (-3.0% to -1.6%) | -0.9% (-1.5% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 178 | 172 (107) | 63% | 68% | -9.6% (-21.5% to +1.4%) | 172 (107) | -4.0% (-4.6% to -3.3%) | -0.6% (-1.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 232 | 172 (107) | 63% | 68% | -9.6% (-21.5% to +1.4%) | 219 (148) | -3.8% (-4.3% to -3.3%) | -0.3% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 125 | 99 (63) | 63% | 68% | -9.8% (-25.2% to +4.7%) | 122 (83) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 125 | 99 (63) | 63% | 68% | -9.8% (-25.2% to +4.7%) | 122 (83) | -4.0% (-4.6% to -3.4%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 93 | 81 (51) | 73% | 62% | +10.7% (-4.9% to +24.6%) | 81 (51) | -5.2% (-5.8% to -4.7%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 93 | 81 (51) | 73% | 62% | +10.7% (-4.9% to +24.6%) | 81 (51) | -5.2% (-5.8% to -4.7%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 107 | 73 (44) | 63% | 68% | -9.2% (-27.9% to +8.5%) | 97 (65) | -3.6% (-4.4% to -2.8%) | -0.1% (-0.9% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 107 | 73 (44) | 63% | 68% | -9.2% (-27.9% to +8.5%) | 97 (65) | -3.6% (-4.4% to -2.8%) | -0.1% (-0.9% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 113 | 71 (57) | 34% | 38% | -8.2% (-33.9% to +18.6%) | 102 (81) | +4.3% (+3.3% to +5.3%) | +1.1% (+0.1% to +2.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 359 | 63 (41) | 43% | 48% | -2.7% (-28.5% to +23.4%) | 277 (99) | +7.8% (+6.0% to +10.0%) | -1.5% (-2.6% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 217 | 0 (0) | – | – | – (–) | 154 (53) | +8.0% (+6.3% to +10.0%) | -0.5% (-2.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 129 | 0 (0) | – | – | – (–) | 101 (48) | +5.7% (+4.7% to +6.7%) | -1.6% (-2.4% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 68 | 0 (0) | – | – | – (–) | 55 (35) | -5.5% (-6.2% to -4.9%) | -0.7% (-1.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| lane = value, side = yes | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 415 | 0 (0) | – | – | – (–) | 308 (57) | +6.6% (+5.6% to +7.8%) | -1.2% (-2.1% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 483 | 0 (0) | – | – | – (–) | 363 (57) | +4.7% (+3.7% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 38 | 0 (0) | – | – | – (–) | 32 (26) | -4.0% (-4.4% to -3.5%) | -0.5% (-1.0% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 21 | 0 (0) | – | – | – (–) | 20 (16) | +15.3% (-2.3% to +33.4%) | +3.1% (+2.4% to +3.8%) | hypothesis |
| sport = soccer, stat/market = moneyline | 16 | 0 (0) | – | – | – (–) | 15 (15) | -2.0% (-2.9% to -1.1%) | +3.6% (+2.7% to +4.4%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 396 | 0 (0) | – | – | – (–) | 293 (57) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
