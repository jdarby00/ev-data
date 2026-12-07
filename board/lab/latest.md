# Research lab report

Built 2026-12-07T19:36:26Z UTC from 17520 logged code candidates (16008 settled, 5856 with a close, 272 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 13181, ROI -4.6%; CLV n 2873 over 249 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 520, ROI -8.8%; CLV n 817 over 228 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2307, ROI -0.2%; CLV n 2166 over 200 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16008, ROI -4.1%; CLV n 5477 over 201 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 360 over 56 games, +4.8%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5550, ROI -4.7%; CLV n 2435 over 249 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 183, ROI +6.1%; CLV n 173 over 113 games, -2.3%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 7631, ROI -4.5%; CLV n 441 over 164 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 165, ROI -11.8%; CLV n 210 over 142 games, -3.9%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1854, ROI -2.3%; CLV n 986 over 197 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2515, ROI -7.2%; CLV n 1759 over 200 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2950, ROI -3.6%; CLV n 705 over 188 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2414, ROI -2.6%; CLV n 995 over 195 games, -4.7%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 262, ROI +9.1%; CLV n 262 over 128 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 75, ROI +9.4%; CLV n 75 over 48 games, -5.4%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1934, ROI -3.1%; CLV n 398 over 161 games, -4.2%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1119, ROI -7.5%; CLV n 89 over 61 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 291 over 56 games, +6.9%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1206, ROI -3.9%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1514, ROI -5.2%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 96, ROI -11.6%; CLV n 117 over 79 games, -4.0%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3304, ROI -0.2%; CLV n 3155 over 221 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 12539, ROI -5.0%; CLV n 2200 over 218 games, -7.5%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 93 over 63 games, -3.7%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 291 over 56 games, +6.9%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 13983, ROI -3.8%; CLV n 3568 over 232 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2025, ROI -5.7%; CLV n 2288 over 258 games, -1.8%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 9762, ROI -4.7%; CLV n 1123 over 241 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1498, ROI -3.3%; CLV n 1351 over 196 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1254, ROI -1.2%; CLV n 1557 over 255 games, +1.6%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3494, ROI -3.7%; CLV n 1825 over 202 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 8060, ROI -4.6%; CLV n 2761 over 234 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1707, ROI -2.6%; CLV n 1561 over 200 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -4.2%; CLV n 99 over 78 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 153 over 52 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 100 over 47 games, +5.7%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 5071, ROI -4.5%; CLV n 113 over 80 games, -7.1%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 13169, ROI -4.6%; CLV n 2861 over 249 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 463, ROI -9.5%; CLV n 545 over 207 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2316, ROI +0.0%; CLV n 2175 over 200 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 60, ROI -1.5%; CLV n 275 over 97 games, +7.8%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1895, ROI -6.2%; CLV n 1008 over 175 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 9209, ROI -3.5%; CLV n 2654 over 224 games, -5.2%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4904, ROI -4.3%; CLV n 2194 over 254 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 5166, ROI -6.7%; CLV n 2238 over 269 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 10842, ROI -2.8%; CLV n 3618 over 201 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 14887, ROI -4.8%; CLV n 4799 over 272 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1121, ROI +5.2%; CLV n 1057 over 118 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 520, ROI -8.8%; CLV n 506 over 170 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2307, ROI -0.2%; CLV n 2166 over 200 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 13181, ROI -4.6%; CLV n 2805 over 201 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 306 over 56 games, +6.6%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 54 over 34 games, -5.6%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 96, ROI -11.6%; CLV n 117 over 79 games, -4.0%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 248, ROI -10.1%; CLV n 240 over 129 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 272, ROI -7.6%; CLV n 286 over 139 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1842, ROI +1.3%; CLV n 1709 over 194 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 465, ROI -6.2%; CLV n 457 over 146 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1214, ROI -0.5%; CLV n 1206 over 213 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 69, ROI -12.0%; CLV n 93 over 63 games, -3.7%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 11802, ROI -4.9%; CLV n 1457 over 201 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 291 over 56 games, +6.9%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1854, ROI -2.3%; CLV n 986 over 197 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2515, ROI -7.2%; CLV n 1759 over 200 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2950, ROI -3.6%; CLV n 705 over 188 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2414, ROI -2.6%; CLV n 995 over 195 games, -4.7%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 262, ROI +9.1%; CLV n 262 over 128 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 165, ROI -11.8%; CLV n 165 over 103 games, -4.0%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 75, ROI +9.4%; CLV n 75 over 48 games, -5.4%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1934, ROI -3.1%; CLV n 398 over 161 games, -4.2%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1119, ROI -7.5%; CLV n 89 over 61 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 291 over 56 games, +6.9%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 25 games, -4.0%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1206, ROI -3.9%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1514, ROI -5.2%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 17520 | 16008 (203) | 64% | 64% | -4.1% (-5.4% to -2.8%) | 5856 (272) | -4.5% (-4.7% to -4.2%) | -0.2% (-0.3% to -0.1%) |  |
| sport = nba | 17019 | 16008 (203) | 64% | 64% | -4.1% (-5.4% to -2.8%) | 5477 (201) | -5.1% (-5.3% to -4.9%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 16342 | 14887 (202) | 65% | 65% | -4.8% (-6.2% to -3.4%) | 4799 (272) | -4.9% (-5.2% to -4.6%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 14925 | 13983 (203) | 66% | 66% | -3.8% (-5.2% to -2.4%) | 3568 (232) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 14146 | 13181 (203) | 68% | 67% | -4.6% (-6.0% to -3.1%) | 2873 (249) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 14063 | 13181 (203) | 68% | 67% | -4.6% (-6.0% to -3.1%) | 2805 (201) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.9% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 14134 | 13169 (203) | 68% | 67% | -4.6% (-6.0% to -3.2%) | 2861 (249) | -8.8% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 13383 | 12539 (202) | 67% | 67% | -5.0% (-6.8% to -3.3%) | 2200 (218) | -7.5% (-7.9% to -7.1%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 12597 | 11802 (196) | 68% | 68% | -4.9% (-6.5% to -3.3%) | 1457 (201) | -11.4% (-11.8% to -11.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 11475 | 10842 (203) | 65% | 64% | -2.8% (-4.4% to -1.3%) | 3618 (201) | -5.0% (-5.2% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 10533 | 9762 (199) | 70% | 69% | -4.7% (-6.3% to -3.2%) | 1123 (241) | -9.4% (-9.7% to -9.0%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 10256 | 9209 (175) | 66% | 65% | -3.5% (-5.1% to -2.1%) | 2654 (224) | -5.2% (-5.7% to -4.8%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 8638 | 8060 (203) | 64% | 64% | -4.6% (-6.3% to -2.9%) | 2761 (234) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 8160 | 7631 (190) | 72% | 71% | -4.5% (-6.1% to -2.9%) | 441 (164) | -9.3% (-9.9% to -8.7%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5989 | 5550 (203) | 63% | 62% | -4.7% (-6.7% to -2.7%) | 2435 (249) | -8.6% (-8.9% to -8.2%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 6045 | 5166 (199) | 63% | 65% | -6.7% (-9.1% to -4.3%) | 2238 (269) | -3.6% (-4.1% to -3.0%) | -0.5% (-0.7% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5454 | 5071 (176) | 74% | 73% | -4.5% (-6.1% to -2.8%) | 113 (80) | -7.1% (-8.5% to -5.9%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5295 | 4904 (202) | 63% | 63% | -4.3% (-6.4% to -2.1%) | 2194 (254) | -4.0% (-4.4% to -3.7%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3691 | 3494 (203) | 62% | 61% | -3.7% (-5.7% to -1.6%) | 1825 (202) | -8.2% (-8.5% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3517 | 3304 (202) | 56% | 55% | -0.2% (-3.5% to +3.1%) | 3155 (221) | -3.4% (-3.7% to -3.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3121 | 2950 (202) | 64% | 64% | -3.6% (-5.9% to -1.4%) | 705 (188) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3121 | 2950 (202) | 64% | 64% | -3.6% (-5.9% to -1.4%) | 705 (188) | -3.5% (-3.9% to -3.2%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3182 | 2644 (202) | 47% | 49% | -2.3% (-6.2% to +1.5%) | 2807 (257) | -0.2% (-0.5% to +0.1%) | +0.1% (-0.0% to +0.4%) | hypothesis (range includes zero) |
| sport = nba, stat/market = tpm | 2669 | 2515 (203) | 61% | 62% | -7.2% (-9.7% to -4.9%) | 1759 (200) | -5.8% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2669 | 2515 (203) | 61% | 62% | -7.2% (-9.7% to -4.9%) | 1759 (200) | -5.8% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2542 | 2414 (200) | 62% | 62% | -2.6% (-5.3% to +0.0%) | 995 (195) | -4.7% (-5.1% to -4.2%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2542 | 2414 (200) | 62% | 62% | -2.6% (-5.3% to +0.0%) | 995 (195) | -4.7% (-5.1% to -4.2%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2421 | 2316 (202) | 50% | 50% | +0.0% (-4.5% to +4.6%) | 2175 (200) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2412 | 2307 (202) | 50% | 50% | -0.2% (-4.8% to +4.2%) | 2166 (200) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2412 | 2307 (202) | 50% | 50% | -0.2% (-4.8% to +4.2%) | 2166 (200) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2595 | 2025 (203) | 51% | 54% | -5.7% (-9.5% to -1.9%) | 2288 (258) | -1.8% (-2.1% to -1.4%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2062 | 1934 (197) | 66% | 65% | -3.1% (-5.7% to -0.5%) | 398 (161) | -4.2% (-4.7% to -3.8%) | +0.4% (+0.2% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2062 | 1934 (197) | 66% | 65% | -3.1% (-5.7% to -0.5%) | 398 (161) | -4.2% (-4.7% to -3.8%) | +0.4% (+0.2% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1969 | 1895 (168) | 59% | 61% | -6.2% (-9.4% to -2.9%) | 1008 (175) | -3.4% (-3.7% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1970 | 1854 (202) | 62% | 61% | -2.3% (-5.4% to +0.9%) | 986 (197) | -5.2% (-5.6% to -4.8%) | -0.2% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1970 | 1854 (202) | 62% | 61% | -2.3% (-5.4% to +0.9%) | 986 (197) | -5.2% (-5.6% to -4.8%) | -0.2% (-0.6% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1927 | 1842 (196) | 51% | 51% | +1.3% (-3.7% to +6.2%) | 1709 (194) | -1.9% (-2.1% to -1.6%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1790 | 1707 (196) | 51% | 53% | -2.6% (-7.5% to +2.3%) | 1561 (200) | -2.1% (-2.4% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1614 | 1514 (175) | 68% | 68% | -5.2% (-8.0% to -2.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1614 | 1514 (175) | 68% | 68% | -5.2% (-8.0% to -2.4%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1570 | 1498 (196) | 50% | 53% | -3.3% (-8.3% to +1.9%) | 1351 (196) | -2.4% (-2.6% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1726 | 1254 (200) | 45% | 46% | -1.2% (-6.7% to +4.2%) | 1557 (255) | +1.6% (+1.1% to +2.0%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1323 | 1214 (202) | 65% | 62% | -0.5% (-4.6% to +3.6%) | 1206 (213) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1294 | 1206 (176) | 70% | 68% | -3.9% (-7.0% to -0.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1294 | 1206 (176) | 70% | 68% | -3.9% (-7.0% to -0.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| status change = yes | 1178 | 1121 (120) | 56% | 53% | +5.2% (+0.1% to +9.9%) | 1057 (118) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1197 | 1119 (183) | 67% | 68% | -7.5% (-11.3% to -3.8%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1197 | 1119 (183) | 67% | 68% | -7.5% (-11.3% to -3.8%) | 89 (61) | -8.5% (-10.8% to -6.2%) | -2.5% (-3.6% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1125 | 1052 (198) | 45% | 46% | -0.3% (-6.0% to +5.5%) | 1066 (209) | -0.0% (-0.3% to +0.3%) | +0.5% (+0.2% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 962 | 520 (174) | 42% | 48% | -8.8% (-16.9% to -0.9%) | 817 (228) | +3.7% (+3.0% to +4.6%) | -1.3% (-1.7% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 544 | 520 (174) | 42% | 48% | -8.8% (-16.9% to -0.9%) | 506 (170) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 485 | 465 (146) | 46% | 49% | -6.2% (-16.4% to +3.6%) | 457 (146) | -1.4% (-1.8% to -0.9%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 610 | 463 (168) | 42% | 48% | -9.5% (-17.5% to -1.1%) | 545 (207) | +1.7% (+1.2% to +2.0%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 301 | 272 (131) | 41% | 46% | -7.6% (-19.2% to +4.9%) | 286 (139) | +2.2% (+1.6% to +2.9%) | -1.8% (-2.4% to -1.2%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 288 | 262 (128) | 72% | 63% | +9.1% (+0.5% to +17.1%) | 262 (128) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 288 | 262 (128) | 72% | 63% | +9.1% (+0.5% to +17.1%) | 262 (128) | -5.6% (-6.0% to -5.3%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 267 | 248 (124) | 43% | 50% | -10.1% (-21.9% to +1.5%) | 240 (129) | +1.7% (+0.3% to +3.6%) | -1.1% (-1.7% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 189 | 183 (116) | 60% | 57% | +6.1% (-4.3% to +16.2%) | 173 (113) | -2.3% (-2.9% to -1.6%) | -0.9% (-1.4% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 173 | 165 (103) | 61% | 68% | -11.8% (-24.1% to -0.0%) | 165 (103) | -4.0% (-4.7% to -3.3%) | -0.6% (-1.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 226 | 165 (103) | 61% | 68% | -11.8% (-24.1% to -0.0%) | 210 (142) | -3.9% (-4.3% to -3.3%) | -0.3% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 123 | 96 (61) | 61% | 68% | -11.6% (-28.1% to +3.5%) | 117 (79) | -4.0% (-4.7% to -3.4%) | -0.5% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 123 | 96 (61) | 61% | 68% | -11.6% (-28.1% to +3.5%) | 117 (79) | -4.0% (-4.7% to -3.4%) | -0.5% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 89 | 75 (48) | 72% | 62% | +9.4% (-7.6% to +24.2%) | 75 (48) | -5.4% (-6.0% to -4.9%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 89 | 75 (48) | 72% | 62% | +9.4% (-7.6% to +24.2%) | 75 (48) | -5.4% (-6.0% to -4.9%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 103 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 93 (63) | -3.7% (-4.5% to -2.8%) | -0.1% (-1.0% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 103 | 69 (42) | 61% | 68% | -12.0% (-31.9% to +6.7%) | 93 (63) | -3.7% (-4.5% to -2.8%) | -0.1% (-1.0% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 111 | 68 (54) | 35% | 38% | -4.2% (-31.1% to +23.4%) | 99 (78) | +4.2% (+3.2% to +5.3%) | +0.9% (-0.0% to +1.9%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 355 | 60 (40) | 43% | 48% | -1.5% (-28.0% to +25.2%) | 275 (97) | +7.8% (+6.0% to +10.0%) | -1.5% (-2.5% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 216 | 0 (0) | – | – | – (–) | 153 (52) | +8.0% (+6.3% to +10.1%) | -0.5% (-2.1% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 128 | 0 (0) | – | – | – (–) | 100 (47) | +5.7% (+4.7% to +6.6%) | -1.6% (-2.3% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 67 | 0 (0) | – | – | – (–) | 54 (34) | -5.6% (-6.2% to -4.9%) | -0.7% (-1.3% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 16 | 0 (0) | – | – | – (–) | 14 (14) | -2.1% (-3.1% to -1.1%) | +3.6% (+2.7% to +4.5%) | hypothesis |
| lane = value, side = yes | 394 | 0 (0) | – | – | – (–) | 291 (56) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 413 | 0 (0) | – | – | – (–) | 306 (56) | +6.6% (+5.5% to +7.8%) | -1.2% (-2.1% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 394 | 0 (0) | – | – | – (–) | 291 (56) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 480 | 0 (0) | – | – | – (–) | 360 (56) | +4.8% (+3.8% to +5.9%) | -1.1% (-1.9% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 394 | 0 (0) | – | – | – (–) | 291 (56) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 37 | 0 (0) | – | – | – (–) | 31 (25) | -4.0% (-4.5% to -3.4%) | -0.5% (-1.0% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| sport = nfl, stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 21 | 0 (0) | – | – | – (–) | 19 (15) | +16.1% (-2.2% to +34.9%) | +3.1% (+2.3% to +3.8%) | hypothesis |
| sport = soccer, stat/market = moneyline | 16 | 0 (0) | – | – | – (–) | 14 (14) | -2.1% (-3.1% to -1.1%) | +3.6% (+2.7% to +4.5%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 394 | 0 (0) | – | – | – (–) | 291 (56) | +6.9% (+5.9% to +8.1%) | -1.0% (-2.0% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 6 | 0 (0) | – | – | – (–) | 5 (5) | -0.2% (5 games) | -1.4% (5 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 19 | 0 (0) | – | – | – (–) | 15 (15) | -5.2% (-6.6% to -3.6%) | -0.9% (-1.9% to -0.1%) | hypothesis |
| stat/market = receptions | 18 | 0 (0) | – | – | – (–) | 13 (11) | -6.3% (-8.3% to -4.2%) | -2.0% (-3.9% to +0.2%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
