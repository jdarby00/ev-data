# Research lab report

Built 2026-12-05T19:36:17Z UTC from 16486 logged code candidates (15175 settled, 5499 with a close, 249 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 12486, ROI -4.9%; CLV n 2721 over 229 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 501, ROI -9.2%; CLV n 720 over 208 games, +3.5%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2188, ROI -0.1%; CLV n 2058 over 191 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 15175, ROI -4.3%; CLV n 5214 over 192 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 268 over 44 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 5261, ROI -5.0%; CLV n 2306 over 229 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 174, ROI +6.4%; CLV n 164 over 107 games, -2.1%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2515, ROI -2.4%; CLV n 2611 over 236 games, -0.4%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 7225, ROI -4.8%; CLV n 418 over 156 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 159, ROI -12.0%; CLV n 192 over 129 games, -3.8%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1758, ROI -2.5%; CLV n 940 over 188 games, -5.3%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2379, ROI -7.6%; CLV n 1665 over 191 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2801, ROI -3.6%; CLV n 675 over 180 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2280, ROI -2.8%; CLV n 951 over 186 games, -4.6%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +10.2%; CLV n 250 over 122 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 72, ROI +9.9%; CLV n 72 over 46 games, -5.5%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1827, ROI -3.7%; CLV n 372 over 153 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1063, ROI -8.0%; CLV n 87 over 59 games, -8.5%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1149, ROI -4.3%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1437, ROI -5.4%; CLV n 31 over 23 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 92, ROI -10.7%; CLV n 108 over 73 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3126, ROI -0.1%; CLV n 2983 over 208 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 11890, ROI -5.3%; CLV n 2106 over 204 games, -7.6%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 67, ROI -13.9%; CLV n 84 over 56 games, -3.6%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 13244, ROI -4.2%; CLV n 3387 over 215 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1931, ROI -5.5%; CLV n 2112 over 237 games, -2.0%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 9248, ROI -5.0%; CLV n 1053 over 221 games, -9.5%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1415, ROI -3.3%; CLV n 1279 over 187 games, -2.3%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1202, ROI -1.2%; CLV n 1427 over 234 games, +1.3%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3310, ROI -4.1%; CLV n 1740 over 193 games, -8.1%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 7628, ROI -4.9%; CLV n 2621 over 220 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1618, ROI -2.8%; CLV n 1483 over 191 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 64, ROI -2.6%; CLV n 84 over 67 games, +4.0%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 112 over 41 games, +8.3%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 77 over 36 games, +5.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4808, ROI -4.8%; CLV n 101 over 71 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 12474, ROI -4.9%; CLV n 2709 over 229 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 447, ROI -9.6%; CLV n 512 over 192 games, +1.6%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2197, ROI +0.1%; CLV n 2067 over 191 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 57, ROI -4.0%; CLV n 211 over 82 games, +8.1%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1816, ROI -6.6%; CLV n 972 over 165 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 8613, ROI -3.8%; CLV n 2424 over 203 games, -5.5%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4746, ROI -4.5%; CLV n 2103 over 235 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 4937, ROI -6.7%; CLV n 2071 over 246 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 10238, ROI -3.2%; CLV n 3428 over 192 games, -5.0%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 14081, ROI -5.0%; CLV n 4467 over 249 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1094, ROI +4.2%; CLV n 1032 over 113 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 501, ROI -9.2%; CLV n 487 over 162 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2188, ROI -0.1%; CLV n 2058 over 191 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 12486, ROI -4.9%; CLV n 2669 over 192 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 228 over 44 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 40 over 25 games, -5.9%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 92, ROI -10.7%; CLV n 108 over 73 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 236, ROI -9.8%; CLV n 226 over 120 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 265, ROI -8.7%; CLV n 276 over 131 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1742, ROI +1.8%; CLV n 1619 over 186 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 446, ROI -7.4%; CLV n 439 over 140 games, -1.5%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1148, ROI -1.1%; CLV n 1138 over 202 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 67, ROI -13.9%; CLV n 84 over 56 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 11179, ROI -5.1%; CLV n 1391 over 190 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1758, ROI -2.5%; CLV n 940 over 188 games, -5.3%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2379, ROI -7.6%; CLV n 1665 over 191 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2801, ROI -3.6%; CLV n 675 over 180 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2280, ROI -2.8%; CLV n 951 over 186 games, -4.6%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 250, ROI +10.2%; CLV n 250 over 122 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 159, ROI -12.0%; CLV n 159 over 100 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 72, ROI +9.9%; CLV n 72 over 46 games, -5.5%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1827, ROI -3.7%; CLV n 372 over 153 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1063, ROI -8.0%; CLV n 87 over 59 games, -8.5%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 218 over 44 games, +6.8%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1149, ROI -4.3%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1437, ROI -5.4%; CLV n 31 over 23 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 16486 | 15175 (194) | 64% | 64% | -4.3% (-5.7% to -2.9%) | 5499 (249) | -4.6% (-4.9% to -4.3%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 16080 | 15175 (194) | 64% | 64% | -4.3% (-5.7% to -2.9%) | 5214 (192) | -5.1% (-5.4% to -4.9%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 15338 | 14081 (193) | 65% | 65% | -5.0% (-6.5% to -3.5%) | 4467 (249) | -5.1% (-5.4% to -4.8%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 14083 | 13244 (194) | 66% | 66% | -4.2% (-5.6% to -2.7%) | 3387 (215) | -6.2% (-6.5% to -5.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 13347 | 12486 (194) | 68% | 67% | -4.9% (-6.3% to -3.4%) | 2721 (229) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 13280 | 12486 (194) | 68% | 67% | -4.9% (-6.3% to -3.4%) | 2669 (192) | -8.9% (-9.2% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 13335 | 12474 (194) | 68% | 67% | -4.9% (-6.3% to -3.4%) | 2709 (229) | -8.9% (-9.1% to -8.6%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 12646 | 11890 (193) | 67% | 66% | -5.3% (-7.1% to -3.5%) | 2106 (204) | -7.6% (-8.0% to -7.1%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 11889 | 11179 (187) | 68% | 68% | -5.1% (-7.0% to -3.4%) | 1391 (190) | -11.4% (-11.8% to -11.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 10771 | 10238 (194) | 65% | 64% | -3.2% (-4.8% to -1.6%) | 3428 (192) | -5.0% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 9927 | 9248 (190) | 70% | 69% | -5.0% (-6.6% to -3.4%) | 1053 (221) | -9.5% (-9.8% to -9.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 9553 | 8613 (167) | 66% | 65% | -3.8% (-5.5% to -2.2%) | 2424 (203) | -5.5% (-5.9% to -5.1%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 8158 | 7628 (194) | 64% | 64% | -4.9% (-6.7% to -3.1%) | 2621 (220) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 7691 | 7225 (181) | 71% | 71% | -4.8% (-6.4% to -3.1%) | 418 (156) | -9.3% (-10.0% to -8.7%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5659 | 5261 (194) | 63% | 62% | -5.0% (-7.0% to -2.9%) | 2306 (229) | -8.6% (-9.0% to -8.3%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 5715 | 4937 (190) | 63% | 65% | -6.7% (-9.2% to -4.2%) | 2071 (246) | -3.9% (-4.4% to -3.4%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 5135 | 4808 (167) | 73% | 73% | -4.8% (-6.4% to -3.2%) | 101 (71) | -7.3% (-8.8% to -6.0%) | -0.3% (-0.9% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5047 | 4746 (193) | 63% | 63% | -4.5% (-6.6% to -2.4%) | 2103 (235) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3494 | 3310 (194) | 62% | 61% | -4.1% (-6.3% to -1.8%) | 1740 (193) | -8.1% (-8.4% to -7.8%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3311 | 3126 (193) | 56% | 55% | -0.1% (-3.6% to +3.4%) | 2983 (208) | -3.4% (-3.6% to -3.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2946 | 2801 (193) | 64% | 64% | -3.6% (-6.0% to -1.4%) | 675 (180) | -3.5% (-3.9% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2946 | 2801 (193) | 64% | 64% | -3.6% (-6.0% to -1.4%) | 675 (180) | -3.5% (-3.9% to -3.1%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2956 | 2515 (193) | 47% | 49% | -2.4% (-6.5% to +1.8%) | 2611 (236) | -0.4% (-0.7% to -0.1%) | +0.1% (-0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2523 | 2379 (194) | 61% | 62% | -7.6% (-10.0% to -5.3%) | 1665 (191) | -5.7% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2523 | 2379 (194) | 61% | 62% | -7.6% (-10.0% to -5.3%) | 1665 (191) | -5.7% (-6.0% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2397 | 2280 (191) | 62% | 62% | -2.8% (-5.5% to -0.1%) | 951 (186) | -4.6% (-5.1% to -4.1%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2397 | 2280 (191) | 62% | 62% | -2.8% (-5.5% to -0.1%) | 951 (186) | -4.6% (-5.1% to -4.1%) | +0.2% (-0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2281 | 2197 (193) | 50% | 50% | +0.1% (-4.6% to +4.7%) | 2067 (191) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2272 | 2188 (193) | 50% | 50% | -0.1% (-4.9% to +4.8%) | 2058 (191) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2272 | 2188 (193) | 50% | 50% | -0.1% (-4.9% to +4.8%) | 2058 (191) | -1.8% (-2.0% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2403 | 1931 (194) | 51% | 53% | -5.5% (-9.5% to -1.6%) | 2112 (237) | -2.0% (-2.3% to -1.7%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1941 | 1827 (188) | 65% | 65% | -3.7% (-6.1% to -1.1%) | 372 (153) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1941 | 1827 (188) | 65% | 65% | -3.7% (-6.1% to -1.1%) | 372 (153) | -4.3% (-4.8% to -3.8%) | +0.3% (+0.1% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1886 | 1816 (159) | 59% | 61% | -6.6% (-9.8% to -3.2%) | 972 (165) | -3.4% (-3.8% to -3.0%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1869 | 1758 (193) | 62% | 61% | -2.5% (-5.7% to +0.9%) | 940 (188) | -5.3% (-5.6% to -4.9%) | -0.3% (-0.6% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1869 | 1758 (193) | 62% | 61% | -2.5% (-5.7% to +0.9%) | 940 (188) | -5.3% (-5.6% to -4.9%) | -0.3% (-0.6% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1808 | 1742 (188) | 51% | 51% | +1.8% (-3.5% to +6.9%) | 1619 (186) | -1.9% (-2.1% to -1.6%) | +0.7% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1690 | 1618 (187) | 51% | 53% | -2.8% (-7.8% to +2.4%) | 1483 (191) | -2.1% (-2.3% to -1.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1529 | 1437 (166) | 68% | 68% | -5.4% (-8.2% to -2.5%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1529 | 1437 (166) | 68% | 68% | -5.4% (-8.2% to -2.5%) | 31 (23) | -20.9% (-22.5% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1477 | 1415 (187) | 50% | 53% | -3.3% (-8.7% to +2.0%) | 1279 (187) | -2.3% (-2.6% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 1588 | 1202 (191) | 45% | 46% | -1.2% (-6.5% to +4.5%) | 1427 (234) | +1.3% (+0.9% to +1.7%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = pa | 1224 | 1149 (167) | 70% | 68% | -4.3% (-7.5% to -1.2%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1224 | 1149 (167) | 70% | 68% | -4.3% (-7.5% to -1.2%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1249 | 1148 (193) | 65% | 62% | -1.1% (-5.3% to +3.2%) | 1138 (202) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1148 | 1094 (115) | 56% | 53% | +4.2% (-0.8% to +9.2%) | 1032 (113) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1129 | 1063 (174) | 66% | 68% | -8.0% (-11.9% to -4.1%) | 87 (59) | -8.5% (-10.8% to -6.2%) | -2.4% (-3.5% to -1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1129 | 1063 (174) | 66% | 68% | -8.0% (-11.9% to -4.1%) | 87 (59) | -8.5% (-10.8% to -6.2%) | -2.4% (-3.5% to -1.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1069 | 1007 (189) | 45% | 46% | -0.1% (-5.8% to +5.8%) | 1018 (197) | -0.1% (-0.4% to +0.2%) | +0.4% (+0.2% to +0.7%) | hypothesis (range includes zero) |
| lane = value | 867 | 501 (166) | 42% | 48% | -9.2% (-17.1% to -1.2%) | 720 (208) | +3.5% (+2.7% to +4.4%) | -1.3% (-1.8% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 528 | 501 (166) | 42% | 48% | -9.2% (-17.1% to -1.2%) | 487 (162) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.8% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 3-6% | 580 | 447 (161) | 42% | 48% | -9.6% (-17.7% to -1.5%) | 512 (192) | +1.6% (+1.1% to +2.0%) | -1.3% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 464 | 446 (140) | 45% | 49% | -7.4% (-17.9% to +2.4%) | 439 (140) | -1.5% (-1.9% to -1.1%) | +0.3% (-0.0% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 293 | 265 (126) | 40% | 46% | -8.7% (-20.9% to +4.5%) | 276 (131) | +2.2% (+1.5% to +2.9%) | -1.8% (-2.4% to -1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 270 | 250 (122) | 72% | 63% | +10.2% (+1.8% to +18.4%) | 250 (122) | -5.6% (-6.0% to -5.2%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 270 | 250 (122) | 72% | 63% | +10.2% (+1.8% to +18.4%) | 250 (122) | -5.6% (-6.0% to -5.2%) | -0.4% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 254 | 236 (117) | 43% | 50% | -9.8% (-21.8% to +2.1%) | 226 (120) | +1.8% (+0.4% to +3.8%) | -1.0% (-1.6% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 180 | 174 (110) | 60% | 57% | +6.4% (-4.3% to +17.5%) | 164 (107) | -2.1% (-2.8% to -1.5%) | -0.7% (-1.2% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 168 | 159 (100) | 61% | 68% | -12.0% (-23.9% to +0.6%) | 159 (100) | -3.9% (-4.6% to -3.2%) | -0.5% (-1.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 209 | 159 (100) | 61% | 68% | -12.0% (-23.9% to +0.6%) | 192 (129) | -3.8% (-4.3% to -3.2%) | -0.3% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 114 | 92 (59) | 62% | 68% | -10.7% (-27.4% to +5.0%) | 108 (73) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 114 | 92 (59) | 62% | 68% | -10.7% (-27.4% to +5.0%) | 108 (73) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 84 | 72 (46) | 72% | 62% | +9.9% (-6.2% to +25.3%) | 72 (46) | -5.5% (-6.1% to -4.9%) | -0.7% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 84 | 72 (46) | 72% | 62% | +9.9% (-6.2% to +25.3%) | 72 (46) | -5.5% (-6.1% to -4.9%) | -0.7% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 95 | 67 (41) | 60% | 68% | -13.9% (-33.9% to +5.3%) | 84 (56) | -3.6% (-4.5% to -2.6%) | -0.1% (-1.0% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 95 | 67 (41) | 60% | 68% | -13.9% (-33.9% to +5.3%) | 84 (56) | -3.6% (-4.5% to -2.6%) | -0.1% (-1.0% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 97 | 64 (50) | 36% | 38% | -2.6% (-30.8% to +27.4%) | 84 (67) | +4.0% (+2.9% to +5.2%) | +1.0% (-0.1% to +2.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 290 | 57 (37) | 42% | 48% | -4.0% (-32.6% to +25.0%) | 211 (82) | +8.1% (+5.9% to +10.9%) | -1.4% (-2.8% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 174 | 0 (0) | – | – | – (–) | 112 (41) | +8.3% (+6.2% to +10.8%) | -0.1% (-2.0% to +2.5%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 105 | 0 (0) | – | – | – (–) | 77 (36) | +5.2% (+4.3% to +6.2%) | -1.9% (-2.5% to -1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 53 | 0 (0) | – | – | – (–) | 40 (25) | -5.9% (-6.6% to -5.2%) | -1.0% (-1.6% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 14 | 0 (0) | – | – | – (–) | 12 (12) | -2.2% (-3.4% to -1.1%) | +3.4% (+2.4% to +4.5%) | hypothesis |
| lane = value, side = yes | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 334 | 0 (0) | – | – | – (–) | 228 (44) | +6.5% (+5.3% to +8.0%) | -1.2% (-2.4% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 387 | 0 (0) | – | – | – (–) | 268 (44) | +4.6% (+3.5% to +6.0%) | -1.1% (-2.1% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 27 | 0 (0) | – | – | – (–) | 21 (17) | -3.8% (-4.6% to -3.0%) | -0.5% (-1.3% to +0.2%) | hypothesis |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 19 | 0 (0) | – | – | – (–) | 17 (13) | +18.1% (-2.5% to +38.2%) | +2.9% (+2.0% to +3.6%) | hypothesis |
| sport = soccer, stat/market = moneyline | 14 | 0 (0) | – | – | – (–) | 12 (12) | -2.2% (-3.4% to -1.1%) | +3.4% (+2.4% to +4.5%) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 320 | 0 (0) | – | – | – (–) | 218 (44) | +6.8% (+5.6% to +8.3%) | -1.0% (-2.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
