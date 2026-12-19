# Research lab report

Built 2026-12-19T11:12:03Z UTC from 22996 logged code candidates (21409 settled, 7174 with a close, 359 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 17974, ROI -5.1%; CLV n 3648 over 326 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 598, ROI -6.7%; CLV n 970 over 288 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2837, ROI +1.2%; CLV n 2556 over 261 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 21409, ROI -4.3%; CLV n 6691 over 264 games, -5.3%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 450 over 72 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 7561, ROI -5.0%; CLV n 3086 over 326 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 233, ROI +6.8%; CLV n 213 over 139 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 10413, ROI -5.1%; CLV n 569 over 217 games, -9.2%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 221, ROI -10.2%; CLV n 268 over 186 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2429, ROI -2.3%; CLV n 1199 over 257 games, -5.3%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3285, ROI -6.3%; CLV n 2185 over 262 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3904, ROI -3.2%; CLV n 817 over 233 games, -3.6%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3312, ROI -3.9%; CLV n 1221 over 255 games, -5.1%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 357, ROI +6.3%; CLV n 338 over 164 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 98, ROI +9.6%; CLV n 95 over 63 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2571, ROI -3.5%; CLV n 469 over 197 games, -4.3%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1531, ROI -6.8%; CLV n 107 over 76 games, -9.4%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 352 over 72 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1655, ROI -4.9%; CLV n 15 over 14 games, -19.0%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2046, ROI -6.2%; CLV n 34 over 26 games, -21.0%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 122, ROI -15.5%; CLV n 146 over 103 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4122, ROI +1.8%; CLV n 3803 over 296 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 17066, ROI -5.7%; CLV n 2750 over 287 games, -7.8%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI -3.6%; CLV n 123 over 85 games, -3.4%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 352 over 72 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 18975, ROI -4.3%; CLV n 4505 over 302 games, -6.3%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2434, ROI -3.9%; CLV n 2669 over 325 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 13374, ROI -5.2%; CLV n 1454 over 316 games, -9.2%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1827, ROI +0.8%; CLV n 1593 over 257 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1511, ROI -2.5%; CLV n 1838 over 335 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4697, ROI -4.1%; CLV n 2289 over 268 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 10964, ROI -4.9%; CLV n 3515 over 307 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2083, ROI +1.4%; CLV n 1843 over 265 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 92, ROI -8.7%; CLV n 125 over 99 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 184 over 67 games, +8.0%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 121 over 59 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 6960, ROI -5.2%; CLV n 135 over 98 games, -7.3%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 17962, ROI -5.1%; CLV n 3634 over 325 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 533, ROI -7.2%; CLV n 632 over 261 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2846, ROI +1.4%; CLV n 2567 over 262 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 341 over 121 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2196, ROI -5.7%; CLV n 1094 over 196 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 13172, ROI -3.9%; CLV n 3557 over 301 games, -5.2%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 6041, ROI -4.6%; CLV n 2523 over 328 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 6911, ROI -7.0%; CLV n 2762 over 356 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 14498, ROI -3.0%; CLV n 4412 over 264 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 20088, ROI -4.9%; CLV n 5980 over 359 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1321, ROI +4.9%; CLV n 1194 over 150 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 598, ROI -6.7%; CLV n 569 over 210 games, +1.4%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2837, ROI +1.2%; CLV n 2556 over 261 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 17974, ROI -5.1%; CLV n 3566 over 264 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 388 over 72 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 62 over 42 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 122, ROI -15.5%; CLV n 146 over 103 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 287, ROI -4.1%; CLV n 290 over 162 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 311, ROI -9.0%; CLV n 326 over 169 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2265, ROI +3.5%; CLV n 2023 over 248 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 572, ROI -7.7%; CLV n 533 over 181 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1570, ROI +0.4%; CLV n 1490 over 276 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI -3.6%; CLV n 121 over 83 games, -3.5%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 16183, ROI -5.5%; CLV n 1891 over 264 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 352 over 72 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2429, ROI -2.3%; CLV n 1199 over 257 games, -5.3%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3285, ROI -6.3%; CLV n 2185 over 262 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3904, ROI -3.2%; CLV n 817 over 233 games, -3.6%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3312, ROI -3.9%; CLV n 1221 over 255 games, -5.1%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 357, ROI +6.3%; CLV n 338 over 164 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 221, ROI -10.2%; CLV n 211 over 136 games, -3.9%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 98, ROI +9.6%; CLV n 95 over 63 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2571, ROI -3.5%; CLV n 469 over 197 games, -4.3%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1531, ROI -6.8%; CLV n 107 over 76 games, -9.4%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 352 over 72 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1655, ROI -4.9%; CLV n 15 over 14 games, -19.0%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2046, ROI -6.2%; CLV n 34 over 26 games, -21.0%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 22996 | 21409 (276) | 65% | 64% | -4.3% (-5.3% to -3.2%) | 7174 (359) | -4.6% (-4.8% to -4.3%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 22378 | 21409 (276) | 65% | 64% | -4.3% (-5.3% to -3.2%) | 6691 (264) | -5.3% (-5.5% to -5.1%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 21615 | 20088 (275) | 65% | 65% | -4.9% (-6.0% to -3.7%) | 5980 (359) | -5.0% (-5.2% to -4.7%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 19907 | 18975 (276) | 66% | 66% | -4.3% (-5.5% to -3.1%) | 4505 (302) | -6.3% (-6.6% to -6.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 18930 | 17974 (276) | 68% | 67% | -5.1% (-6.3% to -3.8%) | 3648 (326) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 18830 | 17974 (276) | 68% | 67% | -5.1% (-6.3% to -3.8%) | 3566 (264) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 18917 | 17962 (276) | 68% | 67% | -5.1% (-6.3% to -3.9%) | 3634 (325) | -8.8% (-9.0% to -8.6%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 17897 | 17066 (275) | 67% | 67% | -5.7% (-7.1% to -4.2%) | 2750 (287) | -7.8% (-8.1% to -7.4%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 16961 | 16183 (269) | 68% | 68% | -5.5% (-7.0% to -4.1%) | 1891 (264) | -11.3% (-11.6% to -11.0%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 15045 | 14498 (276) | 65% | 64% | -3.0% (-4.3% to -1.7%) | 4412 (264) | -5.2% (-5.4% to -5.0%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 14136 | 13374 (272) | 70% | 69% | -5.2% (-6.6% to -3.8%) | 1454 (316) | -9.2% (-9.5% to -8.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 14279 | 13172 (247) | 66% | 66% | -3.9% (-5.2% to -2.6%) | 3557 (301) | -5.2% (-5.6% to -4.9%) | -0.2% (-0.5% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 11549 | 10964 (276) | 64% | 64% | -4.9% (-6.4% to -3.5%) | 3515 (307) | -8.8% (-9.1% to -8.6%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 10911 | 10413 (263) | 71% | 71% | -5.1% (-6.4% to -3.7%) | 569 (217) | -9.2% (-9.7% to -8.6%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 8026 | 7561 (276) | 63% | 62% | -5.0% (-6.8% to -3.4%) | 3086 (326) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.2% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 7328 | 6960 (249) | 73% | 73% | -5.2% (-6.7% to -3.8%) | 135 (98) | -7.3% (-8.7% to -6.0%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 7951 | 6911 (272) | 63% | 65% | -7.0% (-8.9% to -5.0%) | 2762 (356) | -3.6% (-4.0% to -3.1%) | -0.6% (-1.0% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 6443 | 6041 (273) | 63% | 63% | -4.6% (-6.5% to -2.8%) | 2523 (328) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4898 | 4697 (276) | 62% | 61% | -4.1% (-6.0% to -2.2%) | 2289 (268) | -8.2% (-8.5% to -8.0%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4339 | 4122 (275) | 57% | 55% | +1.8% (-1.2% to +4.7%) | 3803 (296) | -3.4% (-3.6% to -3.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4067 | 3904 (275) | 65% | 64% | -3.2% (-5.2% to -1.4%) | 817 (233) | -3.6% (-4.0% to -3.3%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4067 | 3904 (275) | 65% | 64% | -3.2% (-5.2% to -1.4%) | 817 (233) | -3.6% (-4.0% to -3.3%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3433 | 3312 (273) | 62% | 62% | -3.9% (-6.2% to -1.9%) | 1221 (255) | -5.1% (-5.4% to -4.7%) | +0.3% (-0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3433 | 3312 (273) | 62% | 62% | -3.9% (-6.2% to -1.9%) | 1221 (255) | -5.1% (-5.4% to -4.7%) | +0.3% (-0.0% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3428 | 3285 (276) | 62% | 63% | -6.3% (-8.3% to -4.3%) | 2185 (262) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3428 | 3285 (276) | 62% | 63% | -6.3% (-8.3% to -4.3%) | 2185 (262) | -5.8% (-6.0% to -5.6%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3815 | 3202 (273) | 48% | 49% | -0.7% (-4.5% to +2.9%) | 3306 (337) | -0.2% (-0.4% to +0.1%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 2938 | 2846 (273) | 51% | 50% | +1.4% (-2.9% to +5.3%) | 2567 (262) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2928 | 2837 (273) | 50% | 50% | +1.2% (-2.8% to +5.2%) | 2556 (261) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2928 | 2837 (273) | 50% | 50% | +1.2% (-2.8% to +5.2%) | 2556 (261) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2692 | 2571 (270) | 66% | 65% | -3.5% (-5.7% to -1.4%) | 469 (197) | -4.3% (-4.8% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2692 | 2571 (270) | 66% | 65% | -3.5% (-5.7% to -1.4%) | 469 (197) | -4.3% (-4.8% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3089 | 2434 (261) | 52% | 54% | -3.9% (-7.2% to -0.5%) | 2669 (325) | -1.7% (-2.0% to -1.3%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2554 | 2429 (275) | 63% | 62% | -2.3% (-4.9% to +0.4%) | 1199 (257) | -5.3% (-5.7% to -5.0%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2554 | 2429 (275) | 63% | 62% | -2.3% (-4.9% to +0.4%) | 1199 (257) | -5.3% (-5.7% to -5.0%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2336 | 2265 (260) | 52% | 51% | +3.5% (-0.8% to +7.9%) | 2023 (248) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2274 | 2196 (194) | 60% | 61% | -5.7% (-8.8% to -2.6%) | 1094 (196) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2169 | 2083 (263) | 53% | 53% | +1.4% (-3.1% to +5.8%) | 1843 (265) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2140 | 2046 (248) | 68% | 68% | -6.2% (-8.6% to -3.7%) | 34 (26) | -21.0% (-22.3% to -19.3%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2140 | 2046 (248) | 68% | 68% | -6.2% (-8.6% to -3.7%) | 34 (26) | -21.0% (-22.3% to -19.3%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1896 | 1827 (263) | 52% | 53% | +0.8% (-4.1% to +5.3%) | 1593 (257) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1741 | 1655 (249) | 69% | 68% | -4.9% (-7.6% to -2.3%) | 15 (14) | -19.0% (-22.0% to -15.3%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1741 | 1655 (249) | 69% | 68% | -4.9% (-7.6% to -2.3%) | 15 (14) | -19.0% (-22.0% to -15.3%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1676 | 1570 (272) | 66% | 62% | +0.4% (-3.2% to +3.6%) | 1490 (276) | -6.6% (-6.8% to -6.4%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1608 | 1531 (256) | 67% | 68% | -6.8% (-10.0% to -3.6%) | 107 (76) | -9.4% (-11.5% to -7.4%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1608 | 1531 (256) | 67% | 68% | -6.8% (-10.0% to -3.6%) | 107 (76) | -9.4% (-11.5% to -7.4%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2066 | 1511 (270) | 44% | 46% | -2.5% (-7.5% to +2.3%) | 1838 (335) | +1.7% (+1.3% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1381 | 1321 (161) | 57% | 53% | +4.9% (+0.5% to +9.6%) | 1194 (150) | -2.6% (-2.9% to -2.4%) | -0.2% (-0.5% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1340 | 1260 (265) | 44% | 46% | -2.0% (-7.3% to +3.5%) | 1244 (275) | +0.1% (-0.2% to +0.3%) | +0.6% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1138 | 598 (219) | 43% | 48% | -6.7% (-14.3% to +0.9%) | 970 (288) | +3.9% (+3.2% to +4.6%) | -1.7% (-2.5% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 620 | 598 (219) | 43% | 48% | -6.7% (-14.3% to +0.9%) | 569 (210) | +1.4% (+1.0% to +1.8%) | -1.4% (-1.7% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 592 | 572 (191) | 45% | 49% | -7.7% (-16.4% to +0.9%) | 533 (181) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.2% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 708 | 533 (212) | 43% | 48% | -7.2% (-15.1% to +0.7%) | 632 (261) | +1.7% (+1.4% to +2.1%) | -1.2% (-1.5% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 377 | 357 (172) | 70% | 63% | +6.3% (-0.9% to +13.3%) | 338 (164) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 377 | 357 (172) | 70% | 63% | +6.3% (-0.9% to +13.3%) | 338 (164) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 344 | 311 (159) | 40% | 46% | -9.0% (-20.1% to +3.2%) | 326 (169) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.7% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 327 | 287 (148) | 46% | 50% | -4.1% (-14.9% to +7.2%) | 290 (162) | +1.7% (+0.5% to +3.3%) | -2.1% (-4.3% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 244 | 233 (145) | 60% | 57% | +6.8% (-3.1% to +16.2%) | 213 (139) | -2.1% (-2.6% to -1.5%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 227 | 221 (142) | 62% | 68% | -10.2% (-20.5% to -0.4%) | 211 (136) | -3.9% (-4.4% to -3.3%) | -0.5% (-1.0% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 294 | 221 (142) | 62% | 68% | -10.2% (-20.5% to -0.4%) | 268 (186) | -3.7% (-4.1% to -3.2%) | -0.2% (-0.6% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 158 | 122 (80) | 59% | 68% | -15.5% (-29.0% to -1.7%) | 146 (103) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 158 | 122 (80) | 59% | 68% | -15.5% (-29.0% to -1.7%) | 146 (103) | -3.9% (-4.5% to -3.3%) | -0.4% (-1.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 135 | 99 (62) | 67% | 67% | -3.6% (-20.4% to +11.3%) | 121 (83) | -3.5% (-4.2% to -2.9%) | +0.0% (-0.7% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 137 | 99 (62) | 67% | 67% | -3.6% (-20.4% to +11.3%) | 123 (85) | -3.4% (-4.1% to -2.8%) | +0.0% (-0.7% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 111 | 98 (66) | 72% | 62% | +9.6% (-4.4% to +22.1%) | 95 (63) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 111 | 98 (66) | 72% | 62% | +9.6% (-4.4% to +22.1%) | 95 (63) | -5.3% (-5.9% to -4.8%) | -0.6% (-1.0% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 142 | 92 (74) | 34% | 38% | -8.7% (-31.4% to +15.4%) | 125 (99) | +4.2% (+3.3% to +5.1%) | +0.9% (+0.1% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 433 | 68 (45) | 44% | 48% | -0.4% (-25.3% to +24.7%) | 341 (121) | +7.9% (+6.4% to +9.8%) | -2.6% (-4.9% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 256 | 0 (0) | – | – | – (–) | 184 (67) | +8.0% (+6.4% to +9.7%) | -0.9% (-2.3% to +0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 150 | 0 (0) | – | – | – (–) | 121 (59) | +6.3% (+5.4% to +7.4%) | -1.4% (-2.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 77 | 0 (0) | – | – | – (–) | 62 (42) | -5.4% (-6.0% to -4.8%) | -0.6% (-1.1% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 23 | 0 (0) | – | – | – (–) | 20 (20) | -2.2% (-3.2% to -1.3%) | +3.4% (+2.5% to +4.2%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 465 | 0 (0) | – | – | – (–) | 352 (72) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 505 | 0 (0) | – | – | – (–) | 388 (72) | +6.8% (+5.9% to +7.8%) | -1.2% (-1.9% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 465 | 0 (0) | – | – | – (–) | 352 (72) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 582 | 0 (0) | – | – | – (–) | 450 (72) | +5.1% (+4.2% to +6.0%) | -1.1% (-1.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 465 | 0 (0) | – | – | – (–) | 352 (72) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| sport = nfl, stat/market = moneyline | 44 | 0 (0) | – | – | – (–) | 37 (30) | -3.5% (-4.1% to -2.9%) | -0.4% (-0.8% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| sport = nfl, stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 36 | 0 (0) | – | – | – (–) | 33 (23) | +8.5% (-2.2% to +22.2%) | -9.6% (-25.9% to +3.1%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 23 | 0 (0) | – | – | – (–) | 20 (20) | -2.2% (-3.2% to -1.3%) | +3.4% (+2.5% to +4.2%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 465 | 0 (0) | – | – | – (–) | 352 (72) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.0%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| stat/market = receptions | 33 | 0 (0) | – | – | – (–) | 27 (19) | -2.6% (-4.8% to -0.9%) | -2.8% (-4.0% to -1.4%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
