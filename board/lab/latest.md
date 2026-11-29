# Research lab report

Built 2026-11-29T11:11:13Z UTC from 12624 logged code candidates (11731 settled, 4357 with a close, 189 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 9514, ROI -5.2%; CLV n 2102 over 172 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 421, ROI -8.2%; CLV n 572 over 163 games, +3.4%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 1796, ROI -1.0%; CLV n 1683 over 150 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 11731, ROI -4.7%; CLV n 4157 over 151 games, -5.0%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 190 over 32 games, +4.4%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 4059, ROI -5.7%; CLV n 1796 over 172 games, -8.5%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 141, ROI +2.3%; CLV n 133 over 86 games, -2.2%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2076, ROI -2.7%; CLV n 2119 over 183 games, -0.5%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 5455, ROI -4.8%; CLV n 309 over 121 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 114, ROI -10.4%; CLV n 134 over 89 games, -3.6%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1356, ROI -1.5%; CLV n 732 over 147 games, -5.0%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 1882, ROI -9.4%; CLV n 1313 over 150 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2169, ROI -3.9%; CLV n 556 over 143 games, -3.3%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 1763, ROI -3.0%; CLV n 756 over 146 games, -4.3%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 210, ROI +9.3%; CLV n 210 over 98 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 57, ROI +9.5%; CLV n 57 over 36 games, -5.6%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1419, ROI -3.9%; CLV n 319 over 124 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 798, ROI -8.2%; CLV n 66 over 46 games, -7.9%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 155 over 32 games, +6.4%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 875, ROI -5.0%; CLV n 8 over 8 games, -15.4%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1088, ROI -5.6%; CLV n 26 over 18 games, -20.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -11.1%; CLV n 78 over 52 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2544, ROI -2.1%; CLV n 2411 over 164 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 9073, ROI -5.3%; CLV n 1657 over 159 games, -7.2%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 45, ROI -9.2%; CLV n 56 over 37 games, -3.4%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 155 over 32 games, +6.4%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 10138, ROI -4.3%; CLV n 2653 over 164 games, -6.0%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1593, ROI -6.9%; CLV n 1704 over 184 games, -2.1%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 6991, ROI -5.1%; CLV n 781 over 164 games, -9.5%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1182, ROI -3.2%; CLV n 1068 over 148 games, -2.3%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 977, ROI -2.1%; CLV n 1129 over 183 games, +1.3%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 2581, ROI -5.2%; CLV n 1379 over 152 games, -8.0%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 5858, ROI -5.3%; CLV n 2030 over 167 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1348, ROI -3.0%; CLV n 1234 over 150 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 51, ROI -3.7%; CLV n 65 over 53 games, +4.7%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 80 over 29 games, +7.2%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 53 over 26 games, +5.8%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 3606, ROI -4.9%; CLV n 73 over 51 games, -7.1%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 9504, ROI -5.2%; CLV n 2092 over 172 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 376, ROI -8.9%; CLV n 415 over 151 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 1803, ROI -0.8%; CLV n 1690 over 150 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 48, ROI +0.1%; CLV n 160 over 62 games, +8.0%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1556, ROI -7.7%; CLV n 847 over 132 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 6575, ROI -3.4%; CLV n 1878 over 156 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 3600, ROI -5.6%; CLV n 1632 over 179 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 3934, ROI -7.0%; CLV n 1667 over 187 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 7797, ROI -3.5%; CLV n 2690 over 151 games, -4.9%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 10817, ROI -5.4%; CLV n 3500 over 189 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 914, ROI +3.6%; CLV n 857 over 90 games, -2.5%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 421, ROI -8.2%; CLV n 405 over 129 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 1796, ROI -1.0%; CLV n 1683 over 150 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 9514, ROI -5.2%; CLV n 2069 over 151 games, -8.8%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 162 over 32 games, +6.1%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -11.1%; CLV n 78 over 52 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 193, ROI -12.5%; CLV n 186 over 96 games, +2.1%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 228, ROI -4.6%; CLV n 231 over 106 games, +2.4%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1416, ROI +0.0%; CLV n 1309 over 147 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 380, ROI -4.8%; CLV n 374 over 114 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 935, ROI -3.2%; CLV n 916 over 158 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 45, ROI -9.2%; CLV n 56 over 37 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 8465, ROI -5.3%; CLV n 1052 over 147 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 155 over 32 games, +6.4%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1356, ROI -1.5%; CLV n 732 over 147 games, -5.0%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 1882, ROI -9.4%; CLV n 1313 over 150 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2169, ROI -3.9%; CLV n 556 over 143 games, -3.3%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 1763, ROI -3.0%; CLV n 756 over 146 games, -4.3%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 210, ROI +9.3%; CLV n 210 over 98 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 114, ROI -10.4%; CLV n 114 over 73 games, -3.6%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 57, ROI +9.5%; CLV n 57 over 36 games, -5.6%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1419, ROI -3.9%; CLV n 319 over 124 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 798, ROI -8.2%; CLV n 66 over 46 games, -7.9%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 155 over 32 games, +6.4%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 875, ROI -5.0%; CLV n 8 over 8 games, -15.4%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1088, ROI -5.6%; CLV n 26 over 18 games, -20.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 12624 | 11731 (153) | 64% | 64% | -4.7% (-6.2% to -3.0%) | 4357 (189) | -4.5% (-4.8% to -4.2%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 12306 | 11731 (153) | 64% | 64% | -4.7% (-6.2% to -3.0%) | 4157 (151) | -5.0% (-5.2% to -4.7%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 11680 | 10817 (152) | 64% | 65% | -5.4% (-7.1% to -3.6%) | 3500 (189) | -5.0% (-5.3% to -4.6%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 10670 | 10138 (153) | 66% | 66% | -4.3% (-6.1% to -2.6%) | 2653 (164) | -6.0% (-6.4% to -5.6%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 10065 | 9514 (153) | 67% | 67% | -5.2% (-7.0% to -3.5%) | 2102 (172) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 10018 | 9514 (153) | 67% | 67% | -5.2% (-7.0% to -3.5%) | 2069 (151) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 10055 | 9504 (153) | 67% | 67% | -5.2% (-7.1% to -3.5%) | 2092 (172) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 9543 | 9073 (152) | 66% | 66% | -5.3% (-7.5% to -3.2%) | 1657 (159) | -7.2% (-7.7% to -6.6%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 8910 | 8465 (146) | 68% | 68% | -5.3% (-7.6% to -3.3%) | 1052 (147) | -11.3% (-11.8% to -10.8%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 8123 | 7797 (153) | 64% | 64% | -3.5% (-5.4% to -1.6%) | 2690 (151) | -4.9% (-5.1% to -4.6%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 7431 | 6991 (149) | 70% | 69% | -5.1% (-7.1% to -3.1%) | 781 (164) | -9.5% (-9.9% to -9.0%) | -0.7% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 7193 | 6575 (132) | 66% | 65% | -3.4% (-5.4% to -1.5%) | 1878 (156) | -5.3% (-5.8% to -4.8%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 6192 | 5858 (153) | 64% | 64% | -5.3% (-7.4% to -3.2%) | 2030 (167) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 5761 | 5455 (140) | 71% | 71% | -4.8% (-6.8% to -2.9%) | 309 (121) | -9.3% (-9.9% to -8.6%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 4307 | 4059 (153) | 62% | 62% | -5.7% (-8.1% to -3.4%) | 1796 (172) | -8.5% (-8.9% to -8.1%) | -0.7% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 4501 | 3934 (150) | 63% | 64% | -7.0% (-9.7% to -4.4%) | 1667 (187) | -3.9% (-4.4% to -3.3%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 3819 | 3606 (126) | 73% | 73% | -4.9% (-6.9% to -3.0%) | 73 (51) | -7.1% (-8.4% to -5.9%) | -0.3% (-0.9% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 3811 | 3600 (152) | 62% | 63% | -5.6% (-8.3% to -3.1%) | 1632 (179) | -4.1% (-4.5% to -3.8%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 2694 | 2581 (153) | 61% | 61% | -5.2% (-7.6% to -2.6%) | 1379 (152) | -8.0% (-8.4% to -7.6%) | -0.6% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 2679 | 2544 (153) | 54% | 55% | -2.1% (-5.9% to +1.8%) | 2411 (164) | -3.4% (-3.7% to -3.1%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2263 | 2169 (152) | 64% | 63% | -3.9% (-6.6% to -1.1%) | 556 (143) | -3.3% (-3.7% to -2.9%) | +0.2% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2263 | 2169 (152) | 64% | 63% | -3.9% (-6.6% to -1.1%) | 556 (143) | -3.3% (-3.7% to -2.9%) | +0.2% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2411 | 2076 (152) | 47% | 49% | -2.7% (-7.2% to +2.0%) | 2119 (183) | -0.5% (-0.8% to -0.2%) | +0.1% (-0.1% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 1966 | 1882 (153) | 59% | 62% | -9.4% (-12.0% to -6.8%) | 1313 (150) | -5.7% (-5.9% to -5.4%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 1966 | 1882 (153) | 59% | 62% | -9.4% (-12.0% to -6.8%) | 1313 (150) | -5.7% (-5.9% to -5.4%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 1862 | 1803 (152) | 50% | 50% | -0.8% (-6.2% to +4.7%) | 1690 (150) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 1855 | 1796 (152) | 49% | 50% | -1.0% (-6.4% to +4.5%) | 1683 (150) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 1855 | 1796 (152) | 49% | 50% | -1.0% (-6.4% to +4.5%) | 1683 (150) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 1828 | 1763 (150) | 62% | 61% | -3.0% (-6.3% to +0.1%) | 756 (146) | -4.3% (-4.8% to -3.8%) | +0.2% (-0.2% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 1828 | 1763 (150) | 62% | 61% | -3.0% (-6.3% to +0.1%) | 756 (146) | -4.3% (-4.8% to -3.8%) | +0.2% (-0.2% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 1954 | 1593 (153) | 50% | 53% | -6.9% (-11.3% to -2.5%) | 1704 (184) | -2.1% (-2.4% to -1.8%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1620 | 1556 (128) | 58% | 61% | -7.7% (-11.3% to -4.0%) | 847 (132) | -3.4% (-3.8% to -3.0%) | -0.4% (-0.6% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1492 | 1419 (147) | 65% | 65% | -3.9% (-6.8% to -0.9%) | 319 (124) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1492 | 1419 (147) | 65% | 65% | -3.9% (-6.8% to -0.9%) | 319 (124) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1463 | 1416 (149) | 50% | 51% | +0.0% (-6.1% to +6.3%) | 1309 (147) | -1.9% (-2.2% to -1.6%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1435 | 1356 (152) | 62% | 61% | -1.5% (-5.2% to +2.2%) | 732 (147) | -5.0% (-5.4% to -4.5%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1435 | 1356 (152) | 62% | 61% | -1.5% (-5.2% to +2.2%) | 732 (147) | -5.0% (-5.4% to -4.5%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1400 | 1348 (147) | 50% | 53% | -3.0% (-8.3% to +2.6%) | 1234 (150) | -2.1% (-2.3% to -1.8%) | -0.1% (-0.3% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1227 | 1182 (147) | 50% | 53% | -3.2% (-8.8% to +2.8%) | 1068 (148) | -2.3% (-2.6% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1145 | 1088 (125) | 68% | 68% | -5.6% (-8.9% to -2.1%) | 26 (18) | -20.7% (-22.4% to -18.7%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pr | 1145 | 1088 (125) | 68% | 68% | -5.6% (-8.9% to -2.1%) | 26 (18) | -20.7% (-22.4% to -18.7%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1272 | 977 (152) | 44% | 46% | -2.1% (-7.9% to +4.0%) | 1129 (183) | +1.3% (+0.8% to +1.7%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1008 | 935 (153) | 64% | 62% | -3.2% (-8.0% to +1.7%) | 916 (158) | -6.6% (-6.9% to -6.3%) | -0.7% (-1.0% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 944 | 914 (92) | 55% | 53% | +3.6% (-2.0% to +9.2%) | 857 (90) | -2.5% (-2.8% to -2.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 921 | 875 (126) | 69% | 69% | -5.0% (-8.5% to -1.5%) | 8 (8) | -15.4% (8 games) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 921 | 875 (126) | 69% | 69% | -5.0% (-8.5% to -1.5%) | 8 (8) | -15.4% (8 games) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| chance = 40-50% | 858 | 818 (151) | 45% | 46% | -1.3% (-7.7% to +5.0%) | 819 (155) | -0.0% (-0.4% to +0.3%) | +0.4% (+0.1% to +0.8%) | hypothesis (range includes zero) |
| sport = nba, stat/market = ra | 842 | 798 (133) | 66% | 68% | -8.2% (-13.0% to -3.2%) | 66 (46) | -7.9% (-10.3% to -5.6%) | -2.5% (-3.7% to -1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 842 | 798 (133) | 66% | 68% | -8.2% (-13.0% to -3.2%) | 66 (46) | -7.9% (-10.3% to -5.6%) | -2.5% (-3.7% to -1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value | 704 | 421 (132) | 42% | 48% | -8.2% (-17.3% to +0.3%) | 572 (163) | +3.4% (+2.5% to +4.5%) | -1.5% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 433 | 421 (132) | 42% | 48% | -8.2% (-17.3% to +0.3%) | 405 (129) | +1.5% (+1.0% to +2.0%) | -1.4% (-1.8% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 392 | 380 (114) | 46% | 49% | -4.8% (-16.3% to +7.1%) | 374 (114) | -1.4% (-1.8% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 470 | 376 (129) | 42% | 48% | -8.9% (-18.1% to +0.6%) | 415 (151) | +1.6% (+1.1% to +2.0%) | -1.2% (-1.6% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 241 | 228 (102) | 42% | 46% | -4.6% (-18.2% to +9.3%) | 231 (106) | +2.4% (+1.7% to +3.3%) | -1.7% (-2.3% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 227 | 210 (98) | 71% | 63% | +9.3% (-0.6% to +18.4%) | 210 (98) | -5.7% (-6.1% to -5.3%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 227 | 210 (98) | 71% | 63% | +9.3% (-0.6% to +18.4%) | 210 (98) | -5.7% (-6.1% to -5.3%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 208 | 193 (91) | 42% | 50% | -12.5% (-26.2% to +1.6%) | 186 (96) | +2.1% (+0.4% to +4.6%) | -1.0% (-1.7% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 145 | 141 (87) | 57% | 57% | +2.3% (-9.9% to +14.8%) | 133 (86) | -2.2% (-2.9% to -1.4%) | -0.6% (-1.2% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 120 | 114 (73) | 62% | 68% | -10.4% (-24.6% to +3.8%) | 114 (73) | -3.6% (-4.5% to -2.8%) | -0.2% (-1.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 147 | 114 (73) | 62% | 68% | -10.4% (-24.6% to +3.8%) | 134 (89) | -3.6% (-4.3% to -2.8%) | -0.1% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 81 | 69 (45) | 62% | 68% | -11.1% (-30.2% to +6.4%) | 78 (52) | -3.7% (-4.6% to -2.9%) | -0.3% (-1.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 81 | 69 (45) | 62% | 68% | -11.1% (-30.2% to +6.4%) | 78 (52) | -3.7% (-4.6% to -2.9%) | -0.3% (-1.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 67 | 57 (36) | 72% | 61% | +9.5% (-8.1% to +25.6%) | 57 (36) | -5.6% (-6.3% to -4.9%) | -1.0% (-1.6% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 67 | 57 (36) | 72% | 61% | +9.5% (-8.1% to +25.6%) | 57 (36) | -5.6% (-6.3% to -4.9%) | -1.0% (-1.6% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 75 | 51 (41) | 35% | 38% | -3.7% (-35.3% to +30.0%) | 65 (53) | +4.7% (+3.4% to +6.1%) | +1.5% (+0.1% to +2.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| edge = 6%+ | 237 | 48 (29) | 44% | 48% | +0.1% (-30.5% to +33.1%) | 160 (62) | +8.0% (+5.5% to +11.4%) | -2.1% (-3.2% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = away | 66 | 45 (28) | 62% | 67% | -9.2% (-33.6% to +13.7%) | 56 (37) | -3.4% (-4.7% to -2.1%) | +0.1% (-1.1% to +1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 66 | 45 (28) | 62% | 67% | -9.2% (-33.6% to +13.7%) | 56 (37) | -3.4% (-4.7% to -2.1%) | +0.1% (-1.1% to +1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 10-20% | 141 | 0 (0) | – | – | – (–) | 80 (29) | +7.2% (+5.6% to +8.9%) | -1.3% (-2.6% to +0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 81 | 0 (0) | – | – | – (–) | 53 (26) | +5.8% (+4.7% to +6.9%) | -1.7% (-2.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 41 | 0 (0) | – | – | – (–) | 28 (16) | -5.4% (-6.1% to -4.7%) | -0.7% (-1.2% to -0.1%) | hypothesis |
| lane = likely, sport = soccer | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.4% (5 games) | +4.1% (5 games) | hypothesis |
| lane = value, side = yes | 255 | 0 (0) | – | – | – (–) | 155 (32) | +6.4% (+5.4% to +7.4%) | -1.7% (-2.6% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 266 | 0 (0) | – | – | – (–) | 162 (32) | +6.1% (+5.1% to +7.1%) | -1.8% (-2.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 255 | 0 (0) | – | – | – (–) | 155 (32) | +6.4% (+5.4% to +7.4%) | -1.7% (-2.6% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 307 | 0 (0) | – | – | – (–) | 190 (32) | +4.4% (+3.4% to +5.5%) | -1.6% (-2.3% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 255 | 0 (0) | – | – | – (–) | 155 (32) | +6.4% (+5.4% to +7.4%) | -1.7% (-2.6% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 21 | 0 (0) | – | – | – (–) | 15 (11) | -3.8% (-4.6% to -3.0%) | -0.6% (-1.5% to +0.3%) | hypothesis |
| sport = nfl, stat/market = pass_tds | 11 | 0 (0) | – | – | – (–) | 7 (7) | -6.4% (7 games) | -0.0% (7 games) | hypothesis |
| sport = nfl, stat/market = receptions | 13 | 0 (0) | – | – | – (–) | 8 (7) | -6.2% (7 games) | -2.0% (7 games) | hypothesis |
| sport = nfl, stat/market = rush_att | 4 | 0 (0) | – | – | – (–) | 3 (3) | -1.9% (3 games) | -6.4% (3 games) | hypothesis |
| sport = soccer | 11 | 0 (0) | – | – | – (–) | 10 (6) | +32.3% (6 games) | +2.9% (6 games) | hypothesis |
| sport = soccer, stat/market = moneyline | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.4% (5 games) | +4.1% (5 games) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 255 | 0 (0) | – | – | – (–) | 155 (32) | +6.4% (+5.4% to +7.4%) | -1.7% (-2.6% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_tds | 11 | 0 (0) | – | – | – (–) | 7 (7) | -6.4% (7 games) | -0.0% (7 games) | hypothesis |
| stat/market = receptions | 13 | 0 (0) | – | – | – (–) | 8 (7) | -6.2% (7 games) | -2.0% (7 games) | hypothesis |
| stat/market = rush_att | 4 | 0 (0) | – | – | – (–) | 3 (3) | -1.9% (3 games) | -6.4% (3 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
