# Research lab report

Built 2026-12-01T11:11:11Z UTC from 14131 logged code candidates (13063 settled, 4661 with a close, 210 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 10661, ROI -5.0%; CLV n 2253 over 191 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 450, ROI -10.3%; CLV n 646 over 182 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 1952, ROI -1.1%; CLV n 1762 over 160 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 13063, ROI -4.6%; CLV n 4393 over 161 games, -5.0%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 257 over 42 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 4532, ROI -6.0%; CLV n 1928 over 191 games, -8.5%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 155, ROI +3.3%; CLV n 141 over 92 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 6129, ROI -4.3%; CLV n 328 over 129 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI -12.4%; CLV n 153 over 103 games, -3.6%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1521, ROI -2.5%; CLV n 786 over 157 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2075, ROI -8.7%; CLV n 1390 over 160 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2424, ROI -3.4%; CLV n 578 over 153 games, -3.4%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 1945, ROI -3.5%; CLV n 800 over 156 games, -4.4%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 229, ROI +10.0%; CLV n 220 over 105 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 60, ROI +11.7%; CLV n 58 over 37 games, -5.7%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1571, ROI -4.3%; CLV n 331 over 130 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 894, ROI -8.2%; CLV n 69 over 48 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 208 over 42 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 984, ROI -4.6%; CLV n 9 over 9 games, -16.2%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1227, ROI -4.9%; CLV n 26 over 18 games, -20.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 78, ROI -11.7%; CLV n 87 over 58 games, -3.8%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2766, ROI -1.8%; CLV n 2531 over 176 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 10164, ROI -5.3%; CLV n 1769 over 173 games, -7.3%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 55, ROI -13.4%; CLV n 66 over 45 games, -3.4%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 208 over 42 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 11334, ROI -4.3%; CLV n 2818 over 178 games, -6.1%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1729, ROI -6.6%; CLV n 1843 over 204 games, -1.9%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 7856, ROI -4.8%; CLV n 850 over 183 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1270, ROI -3.3%; CLV n 1110 over 158 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1065, ROI -3.2%; CLV n 1236 over 203 games, +1.5%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 2872, ROI -5.1%; CLV n 1465 over 162 games, -8.0%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 6548, ROI -5.4%; CLV n 2174 over 184 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1453, ROI -3.1%; CLV n 1286 over 161 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 59, ROI -3.1%; CLV n 75 over 59 games, +4.3%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 108 over 39 games, +8.5%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 71 over 34 games, +5.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4063, ROI -4.4%; CLV n 80 over 57 games, -6.7%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 10650, ROI -5.1%; CLV n 2242 over 191 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 399, ROI -10.9%; CLV n 450 over 167 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 1960, ROI -0.9%; CLV n 1770 over 160 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 54, ROI -2.7%; CLV n 199 over 75 games, +8.3%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1684, ROI -6.7%; CLV n 892 over 143 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 7278, ROI -3.7%; CLV n 2019 over 172 games, -5.2%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4101, ROI -5.4%; CLV n 1750 over 199 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 4282, ROI -7.0%; CLV n 1804 over 208 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 8781, ROI -3.5%; CLV n 2857 over 161 games, -4.9%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 12085, ROI -5.3%; CLV n 3787 over 210 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 978, ROI +3.8%; CLV n 874 over 92 games, -2.5%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 450, ROI -10.3%; CLV n 423 over 138 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 1952, ROI -1.1%; CLV n 1762 over 160 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 10661, ROI -5.0%; CLV n 2208 over 161 games, -8.8%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 42 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 39 over 24 games, -5.9%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 78, ROI -11.7%; CLV n 87 over 58 games, -3.8%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 210, ROI -14.7%; CLV n 196 over 102 games, +2.0%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 240, ROI -6.4%; CLV n 242 over 114 games, +2.4%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1539, ROI +0.2%; CLV n 1378 over 156 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 413, ROI -6.1%; CLV n 384 over 120 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1017, ROI -2.1%; CLV n 957 over 170 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 55, ROI -13.4%; CLV n 66 over 45 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 9511, ROI -5.2%; CLV n 1143 over 159 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 208 over 42 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1521, ROI -2.5%; CLV n 786 over 157 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2075, ROI -8.7%; CLV n 1390 over 160 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2424, ROI -3.4%; CLV n 578 over 153 games, -3.4%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 1945, ROI -3.5%; CLV n 800 over 156 games, -4.4%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 229, ROI +10.0%; CLV n 220 over 105 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 133, ROI -12.4%; CLV n 126 over 80 games, -3.7%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 60, ROI +11.7%; CLV n 58 over 37 games, -5.7%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1571, ROI -4.3%; CLV n 331 over 130 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 894, ROI -8.2%; CLV n 69 over 48 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 208 over 42 games, +6.9%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 984, ROI -4.6%; CLV n 9 over 9 games, -16.2%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1227, ROI -4.9%; CLV n 26 over 18 games, -20.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 14131 | 13063 (170) | 64% | 64% | -4.6% (-6.1% to -3.1%) | 4661 (210) | -4.4% (-4.7% to -4.1%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 13736 | 13063 (170) | 64% | 64% | -4.6% (-6.1% to -3.1%) | 4393 (161) | -5.0% (-5.2% to -4.8%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 13118 | 12085 (169) | 65% | 65% | -5.3% (-7.0% to -3.6%) | 3787 (210) | -4.9% (-5.2% to -4.5%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 11958 | 11334 (170) | 66% | 66% | -4.3% (-6.0% to -2.7%) | 2818 (178) | -6.1% (-6.4% to -5.7%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 11314 | 10661 (170) | 68% | 67% | -5.0% (-6.7% to -3.3%) | 2253 (191) | -8.8% (-9.0% to -8.5%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 11254 | 10661 (170) | 68% | 67% | -5.0% (-6.7% to -3.3%) | 2208 (161) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 11303 | 10650 (170) | 68% | 67% | -5.1% (-6.8% to -3.4%) | 2242 (191) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 10724 | 10164 (169) | 67% | 66% | -5.3% (-7.3% to -3.3%) | 1769 (173) | -7.3% (-7.8% to -6.8%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 10036 | 9511 (163) | 68% | 68% | -5.2% (-7.2% to -3.4%) | 1143 (159) | -11.3% (-11.7% to -10.8%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 9163 | 8781 (170) | 64% | 64% | -3.5% (-5.3% to -1.8%) | 2857 (161) | -4.9% (-5.1% to -4.6%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 8373 | 7856 (166) | 70% | 69% | -4.8% (-6.7% to -2.9%) | 850 (183) | -9.4% (-9.8% to -9.0%) | -0.7% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 8007 | 7278 (146) | 66% | 65% | -3.7% (-5.6% to -1.9%) | 2019 (172) | -5.2% (-5.7% to -4.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 6948 | 6548 (170) | 64% | 64% | -5.4% (-7.4% to -3.5%) | 2174 (184) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 6478 | 6129 (157) | 72% | 71% | -4.3% (-6.1% to -2.4%) | 328 (129) | -9.3% (-10.0% to -8.6%) | -0.6% (-1.0% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 4839 | 4532 (170) | 62% | 62% | -6.0% (-8.2% to -3.8%) | 1928 (191) | -8.5% (-8.9% to -8.1%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 4968 | 4282 (167) | 63% | 65% | -7.0% (-9.5% to -4.4%) | 1804 (208) | -3.7% (-4.2% to -3.1%) | -0.5% (-0.8% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 4370 | 4101 (169) | 62% | 63% | -5.4% (-7.9% to -3.0%) | 1750 (199) | -4.0% (-4.4% to -3.6%) | -0.1% (-0.4% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 4312 | 4063 (143) | 74% | 73% | -4.4% (-6.2% to -2.6%) | 80 (57) | -6.7% (-7.9% to -5.6%) | -0.1% (-0.7% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3010 | 2872 (170) | 61% | 61% | -5.1% (-7.4% to -2.8%) | 1465 (162) | -8.0% (-8.4% to -7.7%) | -0.7% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 2918 | 2766 (169) | 55% | 55% | -1.8% (-5.3% to +2.0%) | 2531 (176) | -3.4% (-3.6% to -3.1%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2536 | 2424 (169) | 64% | 63% | -3.4% (-5.9% to -0.9%) | 578 (153) | -3.4% (-3.8% to -2.9%) | +0.2% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2536 | 2424 (169) | 64% | 63% | -3.4% (-5.9% to -0.9%) | 578 (153) | -3.4% (-3.8% to -2.9%) | +0.2% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2655 | 2247 (169) | 47% | 49% | -3.2% (-7.6% to +1.1%) | 2264 (203) | -0.3% (-0.6% to -0.0%) | +0.1% (-0.1% to +0.4%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2181 | 2075 (170) | 60% | 62% | -8.7% (-11.3% to -6.2%) | 1390 (160) | -5.7% (-5.9% to -5.4%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2181 | 2075 (170) | 60% | 62% | -8.7% (-11.3% to -6.2%) | 1390 (160) | -5.7% (-5.9% to -5.4%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2022 | 1960 (169) | 49% | 50% | -0.9% (-6.2% to +4.4%) | 1770 (160) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2014 | 1952 (169) | 49% | 50% | -1.1% (-6.4% to +4.2%) | 1762 (160) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2014 | 1952 (169) | 49% | 50% | -1.1% (-6.4% to +4.2%) | 1762 (160) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2019 | 1945 (167) | 62% | 61% | -3.5% (-6.6% to -0.4%) | 800 (156) | -4.4% (-4.9% to -3.9%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2019 | 1945 (167) | 62% | 61% | -3.5% (-6.6% to -0.4%) | 800 (156) | -4.4% (-4.9% to -3.9%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2173 | 1729 (170) | 50% | 53% | -6.6% (-10.8% to -2.6%) | 1843 (204) | -1.9% (-2.2% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1754 | 1684 (143) | 59% | 61% | -6.7% (-10.1% to -3.1%) | 892 (143) | -3.4% (-3.8% to -3.0%) | -0.4% (-0.5% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1655 | 1571 (164) | 65% | 65% | -4.3% (-7.1% to -1.4%) | 331 (130) | -4.3% (-4.9% to -3.9%) | +0.3% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1655 | 1571 (164) | 65% | 65% | -4.3% (-7.1% to -1.4%) | 331 (130) | -4.3% (-4.9% to -3.9%) | +0.3% (+0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1588 | 1539 (164) | 50% | 51% | +0.2% (-5.5% to +6.0%) | 1378 (156) | -1.9% (-2.2% to -1.6%) | +0.6% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1610 | 1521 (169) | 62% | 61% | -2.5% (-6.0% to +1.1%) | 786 (157) | -5.1% (-5.5% to -4.7%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1610 | 1521 (169) | 62% | 61% | -2.5% (-6.0% to +1.1%) | 786 (157) | -5.1% (-5.5% to -4.7%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1509 | 1453 (164) | 50% | 53% | -3.1% (-8.7% to +2.4%) | 1286 (161) | -2.1% (-2.3% to -1.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1318 | 1270 (164) | 50% | 53% | -3.3% (-8.9% to +2.6%) | 1110 (158) | -2.4% (-2.6% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1295 | 1227 (142) | 69% | 68% | -4.9% (-8.1% to -1.7%) | 26 (18) | -20.7% (-22.4% to -18.7%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pr | 1295 | 1227 (142) | 69% | 68% | -4.9% (-8.1% to -1.7%) | 26 (18) | -20.7% (-22.4% to -18.7%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1430 | 1065 (168) | 44% | 46% | -3.2% (-8.9% to +2.6%) | 1236 (203) | +1.5% (+1.0% to +2.0%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1105 | 1017 (169) | 64% | 62% | -2.1% (-6.7% to +2.5%) | 957 (170) | -6.6% (-6.8% to -6.3%) | -0.7% (-1.0% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1040 | 984 (143) | 69% | 69% | -4.6% (-8.2% to -1.2%) | 9 (9) | -16.2% (9 games) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1040 | 984 (143) | 69% | 69% | -4.6% (-8.2% to -1.2%) | 9 (9) | -16.2% (9 games) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| status change = yes | 1013 | 978 (100) | 56% | 53% | +3.8% (-1.6% to +9.2%) | 874 (92) | -2.5% (-2.8% to -2.2%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 942 | 894 (150) | 66% | 68% | -8.2% (-12.5% to -3.7%) | 69 (48) | -8.5% (-11.0% to -6.1%) | -2.5% (-3.7% to -1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 942 | 894 (150) | 66% | 68% | -8.2% (-12.5% to -3.7%) | 69 (48) | -8.5% (-11.0% to -6.1%) | -2.5% (-3.7% to -1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 939 | 890 (167) | 44% | 46% | -2.2% (-8.1% to +3.9%) | 864 (169) | -0.0% (-0.3% to +0.3%) | +0.4% (+0.1% to +0.7%) | hypothesis (range includes zero) |
| lane = value | 803 | 450 (146) | 41% | 48% | -10.3% (-18.9% to -1.8%) | 646 (182) | +3.7% (+2.8% to +4.8%) | -1.2% (-1.7% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 468 | 450 (146) | 41% | 48% | -10.3% (-18.9% to -1.8%) | 423 (138) | +1.5% (+1.0% to +2.0%) | -1.4% (-1.8% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 426 | 413 (125) | 46% | 49% | -6.1% (-17.2% to +5.1%) | 384 (120) | -1.4% (-1.9% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 523 | 399 (141) | 41% | 48% | -10.9% (-19.7% to -2.1%) | 450 (167) | +1.6% (+1.2% to +2.1%) | -1.2% (-1.6% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 262 | 240 (112) | 41% | 46% | -6.4% (-19.6% to +6.9%) | 242 (114) | +2.4% (+1.7% to +3.2%) | -1.7% (-2.4% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 247 | 229 (110) | 72% | 63% | +10.0% (+1.2% to +18.6%) | 220 (105) | -5.6% (-6.0% to -5.2%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 247 | 229 (110) | 72% | 63% | +10.0% (+1.2% to +18.6%) | 220 (105) | -5.6% (-6.0% to -5.2%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 225 | 210 (100) | 41% | 50% | -14.7% (-27.3% to -1.8%) | 196 (102) | +2.0% (+0.3% to +4.4%) | -1.0% (-1.7% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 159 | 155 (98) | 58% | 57% | +3.3% (-8.4% to +15.7%) | 141 (92) | -2.2% (-2.9% to -1.5%) | -0.7% (-1.2% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 139 | 133 (84) | 61% | 68% | -12.4% (-26.1% to +0.9%) | 126 (80) | -3.7% (-4.5% to -2.9%) | -0.3% (-1.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 173 | 133 (84) | 61% | 68% | -12.4% (-26.1% to +0.9%) | 153 (103) | -3.6% (-4.3% to -3.0%) | -0.1% (-0.8% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 93 | 78 (50) | 62% | 68% | -11.7% (-28.6% to +4.8%) | 87 (58) | -3.8% (-4.6% to -3.1%) | -0.4% (-1.2% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 93 | 78 (50) | 62% | 68% | -11.7% (-28.6% to +4.8%) | 87 (58) | -3.8% (-4.6% to -3.1%) | -0.4% (-1.2% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 72 | 60 (39) | 73% | 61% | +11.7% (-4.5% to +27.2%) | 58 (37) | -5.7% (-6.3% to -5.0%) | -1.0% (-1.6% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 72 | 60 (39) | 73% | 61% | +11.7% (-4.5% to +27.2%) | 58 (37) | -5.7% (-6.3% to -5.0%) | -1.0% (-1.6% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 90 | 59 (45) | 36% | 38% | -3.1% (-32.4% to +26.4%) | 75 (59) | +4.3% (+3.1% to +5.7%) | +1.1% (-0.1% to +2.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = away | 80 | 55 (34) | 60% | 67% | -13.4% (-35.4% to +8.2%) | 66 (45) | -3.4% (-4.5% to -2.2%) | +0.2% (-0.9% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 80 | 55 (34) | 60% | 67% | -13.4% (-35.4% to +8.2%) | 66 (45) | -3.4% (-4.5% to -2.2%) | +0.2% (-0.9% to +1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 6%+ | 283 | 54 (34) | 43% | 48% | -2.7% (-32.0% to +27.9%) | 199 (75) | +8.3% (+6.0% to +11.2%) | -1.3% (-2.7% to +0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 172 | 0 (0) | – | – | – (–) | 108 (39) | +8.5% (+6.3% to +11.2%) | +0.1% (-1.9% to +2.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 103 | 0 (0) | – | – | – (–) | 71 (34) | +5.3% (+4.3% to +6.3%) | -1.9% (-2.5% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 53 | 0 (0) | – | – | – (–) | 39 (24) | -5.9% (-6.6% to -5.2%) | -1.0% (-1.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 7 | 0 (0) | – | – | – (–) | 6 (6) | -2.0% (6 games) | +4.1% (6 games) | hypothesis |
| lane = value, side = yes | 316 | 0 (0) | – | – | – (–) | 208 (42) | +6.9% (+5.6% to +8.5%) | -0.9% (-2.2% to +0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 330 | 0 (0) | – | – | – (–) | 218 (42) | +6.6% (+5.3% to +8.1%) | -1.1% (-2.3% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 316 | 0 (0) | – | – | – (–) | 208 (42) | +6.9% (+5.6% to +8.5%) | -0.9% (-2.2% to +0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 383 | 0 (0) | – | – | – (–) | 257 (42) | +4.7% (+3.4% to +6.2%) | -1.1% (-2.1% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 208 (42) | +6.9% (+5.6% to +8.5%) | -0.9% (-2.2% to +0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 27 | 0 (0) | – | – | – (–) | 21 (17) | -3.8% (-4.6% to -3.0%) | -0.5% (-1.3% to +0.2%) | hypothesis |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 11 (9) | -6.9% (9 games) | -3.1% (9 games) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 12 | 0 (0) | – | – | – (–) | 11 (7) | +29.3% (7 games) | +3.0% (7 games) | hypothesis |
| sport = soccer, stat/market = moneyline | 7 | 0 (0) | – | – | – (–) | 6 (6) | -2.0% (6 games) | +4.1% (6 games) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 208 (42) | +6.9% (+5.6% to +8.5%) | -0.9% (-2.2% to +0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 11 (9) | -6.9% (9 games) | -3.1% (9 games) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
