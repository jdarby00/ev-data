# Research lab report

Built 2026-12-15T11:11:51Z UTC from 21007 logged code candidates (19526 settled, 6633 with a close, 328 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 16252, ROI -5.0%; CLV n 3266 over 296 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 583, ROI -6.6%; CLV n 951 over 274 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2691, ROI +0.8%; CLV n 2416 over 233 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 19526, ROI -4.3%; CLV n 6154 over 235 games, -5.2%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 447 over 71 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 6819, ROI -5.0%; CLV n 2771 over 296 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 223, ROI +6.8%; CLV n 203 over 132 games, -2.0%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 9433, ROI -5.0%; CLV n 502 over 192 games, -9.3%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 200, ROI -8.9%; CLV n 245 over 170 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2244, ROI -2.8%; CLV n 1113 over 230 games, -5.1%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3002, ROI -6.9%; CLV n 1979 over 234 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3580, ROI -3.4%; CLV n 769 over 214 games, -3.5%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3011, ROI -3.1%; CLV n 1136 over 228 games, -4.8%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 315, ROI +9.2%; CLV n 296 over 144 games, -5.5%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 87, ROI +8.1%; CLV n 84 over 54 games, -5.2%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2359, ROI -3.4%; CLV n 446 over 182 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1383, ROI -5.9%; CLV n 98 over 69 games, -8.6%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1497, ROI -5.7%; CLV n 12 over 12 games, -17.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1848, ROI -6.2%; CLV n 32 over 24 games, -20.9%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 113, ROI -11.3%; CLV n 136 over 96 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 3860, ROI +1.5%; CLV n 3542 over 267 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 15466, ROI -5.6%; CLV n 2496 over 258 games, -7.6%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 87, ROI -5.8%; CLV n 110 over 76 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 17232, ROI -4.2%; CLV n 4107 over 272 games, -6.2%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2294, ROI -4.4%; CLV n 2526 over 296 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 12069, ROI -5.1%; CLV n 1284 over 286 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1741, ROI -0.2%; CLV n 1513 over 232 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1440, ROI -2.2%; CLV n 1763 over 308 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4276, ROI -4.1%; CLV n 2073 over 239 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 9894, ROI -5.1%; CLV n 3139 over 278 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1986, ROI +0.6%; CLV n 1752 over 240 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 84, ROI -12.9%; CLV n 117 over 93 games, +4.4%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 183 over 66 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 119 over 58 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6308, ROI -4.9%; CLV n 129 over 93 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 16243, ROI -5.1%; CLV n 3254 over 295 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 518, ROI -7.1%; CLV n 615 over 247 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2697, ROI +0.9%; CLV n 2425 over 234 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 339 over 120 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2196, ROI -5.7%; CLV n 1092 over 195 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 11755, ROI -3.9%; CLV n 3208 over 272 games, -5.0%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 5575, ROI -4.5%; CLV n 2333 over 298 games, -4.0%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 6228, ROI -6.8%; CLV n 2544 over 325 games, -3.4%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 13298, ROI -3.1%; CLV n 4089 over 235 games, -5.1%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 18284, ROI -4.9%; CLV n 5516 over 328 games, -4.8%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1242, ROI +5.5%; CLV n 1117 over 133 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 583, ROI -6.6%; CLV n 553 over 197 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2691, ROI +0.8%; CLV n 2416 over 233 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 16252, ROI -5.0%; CLV n 3185 over 235 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 385 over 71 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 113, ROI -11.3%; CLV n 136 over 96 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 281, ROI -5.1%; CLV n 283 over 157 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 302, ROI -8.0%; CLV n 317 over 161 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2154, ROI +2.9%; CLV n 1917 over 226 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 537, ROI -7.6%; CLV n 499 over 165 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1425, ROI +0.7%; CLV n 1342 over 248 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 87, ROI -5.8%; CLV n 108 over 74 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 14627, ROI -5.5%; CLV n 1680 over 235 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2244, ROI -2.8%; CLV n 1113 over 230 games, -5.1%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3002, ROI -6.9%; CLV n 1979 over 234 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3580, ROI -3.4%; CLV n 769 over 214 games, -3.5%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3011, ROI -3.1%; CLV n 1136 over 228 games, -4.8%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 315, ROI +9.2%; CLV n 296 over 144 games, -5.5%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 200, ROI -8.9%; CLV n 189 over 121 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 87, ROI +8.1%; CLV n 84 over 54 games, -5.2%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2359, ROI -3.4%; CLV n 446 over 182 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1383, ROI -5.9%; CLV n 98 over 69 games, -8.6%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 349 over 71 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1497, ROI -5.7%; CLV n 12 over 12 games, -17.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 1848, ROI -6.2%; CLV n 32 over 24 games, -20.9%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 21007 | 19526 (248) | 65% | 64% | -4.3% (-5.4% to -3.1%) | 6633 (328) | -4.4% (-4.7% to -4.2%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 20395 | 19526 (248) | 65% | 64% | -4.3% (-5.4% to -3.1%) | 6154 (235) | -5.2% (-5.4% to -5.0%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 19708 | 18284 (247) | 65% | 65% | -4.9% (-6.2% to -3.7%) | 5516 (328) | -4.8% (-5.1% to -4.5%) | -0.2% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 18064 | 17232 (248) | 66% | 66% | -4.2% (-5.5% to -3.0%) | 4107 (272) | -6.2% (-6.4% to -5.9%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 17114 | 16252 (248) | 68% | 67% | -5.0% (-6.4% to -3.7%) | 3266 (296) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 17017 | 16252 (248) | 68% | 67% | -5.0% (-6.4% to -3.7%) | 3185 (235) | -8.9% (-9.1% to -8.7%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 17104 | 16243 (248) | 68% | 67% | -5.1% (-6.3% to -3.8%) | 3254 (295) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 16209 | 15466 (247) | 67% | 67% | -5.6% (-7.2% to -4.1%) | 2496 (258) | -7.6% (-8.0% to -7.2%) | -0.6% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 15318 | 14627 (241) | 68% | 68% | -5.5% (-7.0% to -4.0%) | 1680 (235) | -11.3% (-11.6% to -10.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 13800 | 13298 (248) | 65% | 64% | -3.1% (-4.4% to -1.8%) | 4089 (235) | -5.1% (-5.3% to -4.8%) | +0.0% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 12754 | 12069 (244) | 70% | 69% | -5.1% (-6.5% to -3.8%) | 1284 (286) | -9.2% (-9.6% to -8.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 12783 | 11755 (219) | 66% | 65% | -3.9% (-5.3% to -2.6%) | 3208 (272) | -5.0% (-5.4% to -4.6%) | -0.3% (-0.6% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 10420 | 9894 (248) | 64% | 64% | -5.1% (-6.7% to -3.6%) | 3139 (278) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 9880 | 9433 (235) | 71% | 71% | -5.0% (-6.4% to -3.6%) | 502 (192) | -9.3% (-9.8% to -8.7%) | -0.7% (-1.0% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 7241 | 6819 (248) | 63% | 62% | -5.0% (-6.8% to -3.3%) | 2771 (296) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.3% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 6641 | 6308 (221) | 73% | 73% | -4.9% (-6.3% to -3.5%) | 129 (93) | -7.3% (-8.7% to -5.9%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7207 | 6228 (244) | 64% | 65% | -6.8% (-8.9% to -4.7%) | 2544 (325) | -3.4% (-3.8% to -2.9%) | -0.7% (-1.1% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 5950 | 5575 (246) | 63% | 63% | -4.5% (-6.4% to -2.5%) | 2333 (298) | -4.0% (-4.3% to -3.6%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4460 | 4276 (248) | 62% | 61% | -4.1% (-6.1% to -2.2%) | 2073 (239) | -8.2% (-8.4% to -7.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4065 | 3860 (247) | 57% | 55% | +1.5% (-1.6% to +4.6%) | 3542 (267) | -3.4% (-3.6% to -3.1%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 3719 | 3580 (247) | 64% | 64% | -3.4% (-5.4% to -1.4%) | 769 (214) | -3.5% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 3719 | 3580 (247) | 64% | 64% | -3.4% (-5.4% to -1.4%) | 769 (214) | -3.5% (-3.9% to -3.2%) | +0.3% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3653 | 3051 (247) | 48% | 49% | -1.0% (-4.7% to +2.6%) | 3157 (309) | -0.1% (-0.4% to +0.2%) | +0.2% (-0.0% to +0.3%) | hypothesis (range includes zero) |
| sport = nba, stat/market = reb | 3119 | 3011 (245) | 63% | 62% | -3.1% (-5.4% to -0.9%) | 1136 (228) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3119 | 3011 (245) | 63% | 62% | -3.1% (-5.4% to -0.9%) | 1136 (228) | -4.8% (-5.2% to -4.4%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3133 | 3002 (248) | 61% | 62% | -6.9% (-9.1% to -4.8%) | 1979 (234) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3133 | 3002 (248) | 61% | 62% | -6.9% (-9.1% to -4.8%) | 1979 (234) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2780 | 2697 (246) | 50% | 50% | +0.9% (-3.3% to +5.1%) | 2425 (234) | -1.8% (-1.9% to -1.6%) | +0.6% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2773 | 2691 (246) | 50% | 50% | +0.8% (-3.5% to +5.0%) | 2416 (233) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2773 | 2691 (246) | 50% | 50% | +0.8% (-3.5% to +5.0%) | 2416 (233) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2469 | 2359 (242) | 65% | 65% | -3.4% (-5.6% to -1.1%) | 446 (182) | -4.3% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2469 | 2359 (242) | 65% | 65% | -3.4% (-5.6% to -1.1%) | 446 (182) | -4.3% (-4.7% to -3.8%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2943 | 2294 (234) | 52% | 54% | -4.4% (-7.9% to -0.9%) | 2526 (296) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2358 | 2244 (247) | 62% | 61% | -2.8% (-5.7% to +0.1%) | 1113 (230) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2358 | 2244 (247) | 62% | 61% | -2.8% (-5.7% to +0.1%) | 1113 (230) | -5.1% (-5.5% to -4.8%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2196 (194) | 60% | 61% | -5.7% (-8.8% to -2.6%) | 1092 (195) | -3.5% (-3.9% to -3.1%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2217 | 2154 (239) | 52% | 51% | +2.9% (-1.6% to +7.5%) | 1917 (226) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2065 | 1986 (239) | 52% | 53% | +0.6% (-4.2% to +5.1%) | 1752 (240) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1934 | 1848 (220) | 68% | 68% | -6.2% (-8.7% to -3.7%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 1934 | 1848 (220) | 68% | 68% | -6.2% (-8.7% to -3.7%) | 32 (24) | -20.9% (-22.4% to -19.2%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1804 | 1741 (239) | 52% | 53% | -0.2% (-5.1% to +4.7%) | 1513 (232) | -2.4% (-2.5% to -2.1%) | -0.0% (-0.3% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1573 | 1497 (221) | 69% | 68% | -5.7% (-8.5% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1573 | 1497 (221) | 69% | 68% | -5.7% (-8.5% to -2.9%) | 12 (12) | -17.6% (-21.0% to -13.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1989 | 1440 (245) | 44% | 46% | -2.2% (-7.4% to +2.7%) | 1763 (308) | +1.8% (+1.4% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1527 | 1425 (245) | 66% | 62% | +0.7% (-3.2% to +4.4%) | 1342 (248) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1450 | 1383 (228) | 68% | 68% | -5.9% (-9.3% to -2.5%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1450 | 1383 (228) | 68% | 68% | -5.9% (-9.3% to -2.5%) | 98 (69) | -8.6% (-10.9% to -6.5%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = yes | 1299 | 1242 (143) | 57% | 53% | +5.5% (+1.0% to +10.2%) | 1117 (133) | -2.6% (-2.9% to -2.3%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1282 | 1204 (243) | 45% | 46% | -1.5% (-6.8% to +3.7%) | 1187 (252) | +0.0% (-0.2% to +0.3%) | +0.5% (+0.3% to +0.8%) | hypothesis (range includes zero) |
| lane = value | 1120 | 583 (207) | 43% | 48% | -6.6% (-14.3% to +1.4%) | 951 (274) | +3.9% (+3.2% to +4.7%) | -1.7% (-2.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 605 | 583 (207) | 43% | 48% | -6.6% (-14.3% to +1.4%) | 553 (197) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 556 | 537 (176) | 45% | 49% | -7.6% (-16.4% to +1.0%) | 499 (165) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 692 | 518 (200) | 43% | 48% | -7.1% (-14.9% to +0.7%) | 615 (247) | +1.7% (+1.3% to +2.0%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 335 | 315 (152) | 72% | 63% | +9.2% (+1.7% to +16.4%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 335 | 315 (152) | 72% | 63% | +9.2% (+1.7% to +16.4%) | 296 (144) | -5.5% (-5.9% to -5.2%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 335 | 302 (151) | 41% | 46% | -8.0% (-19.2% to +4.0%) | 317 (161) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.8% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 321 | 281 (144) | 46% | 50% | -5.1% (-16.1% to +5.8%) | 283 (157) | +1.7% (+0.5% to +3.3%) | -2.2% (-4.4% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 233 | 223 (138) | 60% | 57% | +6.8% (-3.7% to +15.9%) | 203 (132) | -2.0% (-2.6% to -1.4%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 206 | 200 (128) | 64% | 68% | -8.9% (-19.5% to +1.8%) | 189 (121) | -3.9% (-4.5% to -3.3%) | -0.5% (-1.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 270 | 200 (128) | 64% | 68% | -8.9% (-19.5% to +1.8%) | 245 (170) | -3.7% (-4.2% to -3.2%) | -0.2% (-0.6% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 147 | 113 (74) | 62% | 68% | -11.3% (-25.7% to +2.4%) | 136 (96) | -3.9% (-4.5% to -3.3%) | -0.3% (-0.9% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 147 | 113 (74) | 62% | 68% | -11.3% (-25.7% to +2.4%) | 136 (96) | -3.9% (-4.5% to -3.3%) | -0.3% (-0.9% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 122 | 87 (54) | 66% | 68% | -5.8% (-23.8% to +10.9%) | 108 (74) | -3.6% (-4.3% to -2.9%) | -0.0% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 124 | 87 (54) | 66% | 68% | -5.8% (-23.8% to +10.9%) | 110 (76) | -3.5% (-4.2% to -2.7%) | -0.0% (-0.8% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 99 | 87 (57) | 71% | 62% | +8.1% (-6.4% to +21.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 99 | 87 (57) | 71% | 62% | +8.1% (-6.4% to +21.7%) | 84 (54) | -5.2% (-5.8% to -4.6%) | -0.5% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 134 | 84 (68) | 32% | 38% | -12.9% (-36.0% to +11.4%) | 117 (93) | +4.4% (+3.5% to +5.3%) | +0.9% (+0.1% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 431 | 68 (45) | 44% | 48% | -0.4% (-25.3% to +24.7%) | 339 (120) | +7.9% (+6.4% to +9.7%) | -2.6% (-5.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 255 | 0 (0) | – | – | – (–) | 183 (66) | +8.0% (+6.5% to +9.7%) | -0.9% (-2.3% to +0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 148 | 0 (0) | – | – | – (–) | 119 (58) | +6.3% (+5.3% to +7.4%) | -1.4% (-2.1% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 77 | 0 (0) | – | – | – (–) | 62 (42) | -5.4% (-6.0% to -4.8%) | -0.6% (-1.1% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 502 | 0 (0) | – | – | – (–) | 385 (71) | +6.8% (+5.9% to +7.8%) | -1.2% (-2.0% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 579 | 0 (0) | – | – | – (–) | 447 (71) | +5.1% (+4.3% to +6.0%) | -1.1% (-1.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| sport = nfl, stat/market = moneyline | 44 | 0 (0) | – | – | – (–) | 37 (30) | -3.5% (-4.1% to -2.9%) | -0.4% (-0.8% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| sport = nfl, stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 33 | 0 (0) | – | – | – (–) | 32 (22) | +8.8% (-2.2% to +23.1%) | -10.1% (-26.3% to +3.0%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 20 | 0 (0) | – | – | – (–) | 19 (19) | -2.3% (-3.3% to -1.4%) | +3.3% (+2.4% to +4.2%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 462 | 0 (0) | – | – | – (–) | 349 (71) | +7.3% (+6.4% to +8.4%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
