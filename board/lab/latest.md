# Research lab report

Built 2026-12-26T11:12:28Z UTC from 26725 logged code candidates (24901 settled, 8278 with a close, 424 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 21036, ROI -5.4%; CLV n 4283 over 387 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 671, ROI -5.4%; CLV n 1110 over 332 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3194, ROI +2.0%; CLV n 2885 over 305 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 24901, ROI -4.4%; CLV n 7706 over 309 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 535 over 88 games, +4.7%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 8823, ROI -5.5%; CLV n 3600 over 387 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 263, ROI +6.8%; CLV n 241 over 160 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 12213, ROI -5.2%; CLV n 690 over 254 games, -9.6%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 259, ROI -10.1%; CLV n 314 over 221 games, -3.4%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2793, ROI -1.8%; CLV n 1365 over 300 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3786, ROI -5.6%; CLV n 2514 over 306 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4533, ROI -3.3%; CLV n 929 over 272 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3905, ROI -4.8%; CLV n 1427 over 300 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 418, ROI +3.8%; CLV n 397 over 191 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI +6.2%; CLV n 115 over 79 games, -5.0%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2973, ROI -4.0%; CLV n 527 over 222 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1780, ROI -7.0%; CLV n 121 over 89 games, -10.4%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 34 over 25 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1951, ROI -4.5%; CLV n 20 over 18 games, -21.0%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2385, ROI -7.0%; CLV n 44 over 32 games, -22.6%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 141, ROI -18.1%; CLV n 172 over 123 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4714, ROI +2.0%; CLV n 4366 over 349 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 19928, ROI -5.9%; CLV n 3179 over 334 games, -8.1%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI -0.5%; CLV n 143 over 100 games, -3.1%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 22142, ROI -4.5%; CLV n 5222 over 356 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2759, ROI -3.6%; CLV n 3056 over 386 games, -1.7%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 15669, ROI -5.5%; CLV n 1723 over 377 games, -9.5%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2047, ROI +1.7%; CLV n 1791 over 301 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1703, ROI -1.5%; CLV n 2091 over 391 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5482, ROI -4.6%; CLV n 2673 over 313 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 12811, ROI -5.4%; CLV n 4114 over 365 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2339, ROI +2.0%; CLV n 2077 over 309 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 103, ROI -5.3%; CLV n 143 over 115 games, +3.8%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 222 over 82 games, +7.4%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 141 over 69 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 8175, ROI -5.3%; CLV n 171 over 122 games, -8.1%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 21026, ROI -5.4%; CLV n 4271 over 386 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 602, ROI -5.5%; CLV n 721 over 301 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3201, ROI +2.2%; CLV n 2894 over 306 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 72, ROI -3.2%; CLV n 392 over 140 games, +7.6%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2366, ROI -5.7%; CLV n 1169 over 209 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 15432, ROI -4.1%; CLV n 4140 over 358 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7103, ROI -4.7%; CLV n 2969 over 380 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7903, ROI -6.5%; CLV n 3206 over 421 games, -3.9%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 16998, ROI -3.5%; CLV n 5072 over 309 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 23425, ROI -5.1%; CLV n 6934 over 424 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1476, ROI +5.9%; CLV n 1344 over 175 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 671, ROI -5.4%; CLV n 639 over 239 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3194, ROI +2.0%; CLV n 2885 over 305 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 21036, ROI -5.4%; CLV n 4182 over 309 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 458 over 87 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 77 over 54 games, -5.6%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 141, ROI -18.1%; CLV n 172 over 123 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 323, ROI -3.0%; CLV n 324 over 182 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 348, ROI -7.7%; CLV n 366 over 193 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2575, ROI +4.2%; CLV n 2301 over 290 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 619, ROI -7.0%; CLV n 584 over 205 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1816, ROI -0.2%; CLV n 1741 over 327 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI -0.5%; CLV n 141 over 98 games, -3.2%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 18961, ROI -5.8%; CLV n 2229 over 308 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2793, ROI -1.8%; CLV n 1365 over 300 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3786, ROI -5.6%; CLV n 2514 over 306 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4533, ROI -3.3%; CLV n 929 over 272 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3905, ROI -4.8%; CLV n 1427 over 300 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 418, ROI +3.8%; CLV n 397 over 191 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 259, ROI -10.1%; CLV n 247 over 162 games, -3.5%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI +6.2%; CLV n 115 over 79 games, -5.0%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2973, ROI -4.0%; CLV n 527 over 222 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1780, ROI -7.0%; CLV n 121 over 89 games, -10.4%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 43 over 35 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 34 over 25 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1951, ROI -4.5%; CLV n 20 over 18 games, -21.0%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2385, ROI -7.0%; CLV n 44 over 32 games, -22.6%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 26725 | 24901 (323) | 65% | 65% | -4.4% (-5.4% to -3.4%) | 8278 (424) | -4.7% (-4.9% to -4.5%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 26015 | 24901 (323) | 65% | 65% | -4.4% (-5.4% to -3.4%) | 7706 (309) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 25183 | 23425 (322) | 65% | 65% | -5.1% (-6.2% to -4.0%) | 6934 (424) | -5.1% (-5.4% to -4.8%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 23214 | 22142 (323) | 66% | 66% | -4.5% (-5.7% to -3.4%) | 5222 (356) | -6.5% (-6.8% to -6.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 22138 | 21036 (323) | 67% | 67% | -5.4% (-6.5% to -4.2%) | 4283 (387) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 22021 | 21036 (323) | 67% | 67% | -5.4% (-6.5% to -4.2%) | 4182 (309) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 22127 | 21026 (323) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 4271 (386) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 20891 | 19928 (322) | 66% | 67% | -5.9% (-7.2% to -4.6%) | 3179 (334) | -8.1% (-8.5% to -7.7%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 19860 | 18961 (316) | 68% | 68% | -5.8% (-7.0% to -4.5%) | 2229 (308) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 17591 | 16998 (323) | 65% | 64% | -3.5% (-4.7% to -2.3%) | 5072 (309) | -5.2% (-5.5% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 16546 | 15669 (319) | 69% | 69% | -5.5% (-6.7% to -4.2%) | 1723 (377) | -9.5% (-9.9% to -9.1%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 16725 | 15432 (289) | 66% | 66% | -4.1% (-5.4% to -2.9%) | 4140 (358) | -5.4% (-5.7% to -5.0%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 13489 | 12811 (323) | 64% | 64% | -5.4% (-6.7% to -4.0%) | 4114 (365) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 12785 | 12213 (310) | 71% | 71% | -5.2% (-6.5% to -3.9%) | 690 (254) | -9.6% (-10.3% to -8.9%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 9360 | 8823 (323) | 62% | 62% | -5.5% (-7.1% to -4.1%) | 3600 (387) | -8.7% (-8.9% to -8.4%) | -0.7% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 8596 | 8175 (296) | 73% | 73% | -5.3% (-6.6% to -4.0%) | 171 (122) | -8.1% (-9.6% to -6.7%) | -0.1% (-0.5% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 9134 | 7903 (318) | 64% | 65% | -6.5% (-8.4% to -4.6%) | 3206 (421) | -3.9% (-4.3% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7551 | 7103 (314) | 63% | 63% | -4.7% (-6.3% to -3.0%) | 2969 (380) | -4.2% (-4.5% to -3.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5714 | 5482 (323) | 62% | 61% | -4.6% (-6.5% to -2.7%) | 2673 (313) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4957 | 4714 (322) | 57% | 55% | +2.0% (-0.8% to +4.7%) | 4366 (349) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4722 | 4533 (322) | 65% | 64% | -3.3% (-5.1% to -1.6%) | 929 (272) | -3.8% (-4.1% to -3.4%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4722 | 4533 (322) | 65% | 64% | -3.3% (-5.1% to -1.6%) | 929 (272) | -3.8% (-4.1% to -3.4%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4049 | 3905 (320) | 62% | 63% | -4.8% (-6.9% to -2.7%) | 1427 (300) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4049 | 3905 (320) | 62% | 63% | -4.8% (-6.9% to -2.7%) | 1427 (300) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3956 | 3786 (323) | 62% | 63% | -5.6% (-7.6% to -3.6%) | 2514 (306) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3956 | 3786 (323) | 62% | 63% | -5.6% (-7.6% to -3.6%) | 2514 (306) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4306 | 3602 (319) | 49% | 49% | +0.2% (-3.2% to +3.5%) | 3747 (396) | -0.1% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3309 | 3201 (319) | 51% | 50% | +2.2% (-1.8% to +5.7%) | 2894 (306) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3301 | 3194 (319) | 51% | 50% | +2.0% (-1.9% to +5.6%) | 2885 (305) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3301 | 3194 (319) | 51% | 50% | +2.0% (-1.9% to +5.6%) | 2885 (305) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3110 | 2973 (317) | 65% | 65% | -4.0% (-6.0% to -2.0%) | 527 (222) | -4.5% (-5.0% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3110 | 2973 (317) | 65% | 65% | -4.0% (-6.0% to -2.0%) | 527 (222) | -4.5% (-5.0% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2933 | 2793 (322) | 63% | 62% | -1.8% (-4.2% to +0.6%) | 1365 (300) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2933 | 2793 (322) | 63% | 62% | -1.8% (-4.2% to +0.6%) | 1365 (300) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3511 | 2759 (308) | 53% | 54% | -3.6% (-6.7% to -0.4%) | 3056 (386) | -1.7% (-2.0% to -1.4%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2654 | 2575 (304) | 52% | 51% | +4.2% (+0.1% to +8.1%) | 2301 (290) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2493 | 2385 (295) | 67% | 68% | -7.0% (-9.2% to -4.6%) | 44 (32) | -22.6% (-24.8% to -20.6%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2493 | 2385 (295) | 67% | 68% | -7.0% (-9.2% to -4.6%) | 44 (32) | -22.6% (-24.8% to -20.6%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2449 | 2366 (204) | 60% | 62% | -5.7% (-8.5% to -2.9%) | 1169 (209) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2429 | 2339 (308) | 53% | 53% | +2.0% (-2.2% to +6.0%) | 2077 (309) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2119 | 2047 (308) | 53% | 53% | +1.7% (-2.8% to +6.1%) | 1791 (301) | -2.4% (-2.5% to -2.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2051 | 1951 (295) | 69% | 68% | -4.5% (-7.0% to -2.0%) | 20 (18) | -21.0% (-24.0% to -17.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2051 | 1951 (295) | 69% | 68% | -4.5% (-7.0% to -2.0%) | 20 (18) | -21.0% (-24.0% to -17.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1939 | 1816 (317) | 66% | 62% | -0.2% (-3.5% to +2.9%) | 1741 (327) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1864 | 1780 (303) | 67% | 68% | -7.0% (-9.8% to -4.2%) | 121 (89) | -10.4% (-12.4% to -8.4%) | -2.4% (-3.3% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1864 | 1780 (303) | 67% | 68% | -7.0% (-9.8% to -4.2%) | 121 (89) | -10.4% (-12.4% to -8.4%) | -2.4% (-3.3% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2346 | 1703 (313) | 45% | 46% | -1.5% (-6.0% to +3.1%) | 2091 (391) | +1.7% (+1.4% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1542 | 1476 (186) | 57% | 54% | +5.9% (+1.8% to +10.4%) | 1344 (175) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1519 | 1423 (307) | 45% | 46% | -1.0% (-5.9% to +4.1%) | 1403 (319) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1286 | 671 (249) | 44% | 48% | -5.4% (-12.4% to +1.3%) | 1110 (332) | +3.9% (+3.3% to +4.5%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 693 | 671 (249) | 44% | 48% | -5.4% (-12.4% to +1.3%) | 639 (239) | +1.5% (+1.2% to +1.9%) | -1.1% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 647 | 619 (215) | 45% | 49% | -7.0% (-15.2% to +0.8%) | 584 (205) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 801 | 602 (242) | 44% | 48% | -5.5% (-12.5% to +2.0%) | 721 (301) | +1.8% (+1.5% to +2.1%) | -1.0% (-1.3% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 441 | 418 (200) | 68% | 63% | +3.8% (-2.6% to +10.1%) | 397 (191) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 441 | 418 (200) | 68% | 63% | +3.8% (-2.6% to +10.1%) | 397 (191) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 384 | 348 (180) | 41% | 46% | -7.7% (-18.5% to +3.7%) | 366 (193) | +2.2% (+1.7% to +2.8%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 364 | 323 (168) | 46% | 50% | -3.0% (-12.9% to +7.1%) | 324 (182) | +1.7% (+0.6% to +3.1%) | -1.7% (-3.6% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 274 | 263 (167) | 60% | 57% | +6.8% (-2.6% to +16.0%) | 241 (160) | -2.1% (-2.6% to -1.6%) | -0.8% (-1.2% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 265 | 259 (169) | 63% | 68% | -10.1% (-19.7% to -0.7%) | 247 (162) | -3.5% (-4.0% to -3.0%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 340 | 259 (169) | 63% | 68% | -10.1% (-19.7% to -0.7%) | 314 (221) | -3.4% (-3.9% to -3.0%) | +0.1% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 182 | 141 (94) | 57% | 68% | -18.1% (-30.8% to -5.6%) | 172 (123) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 182 | 141 (94) | 57% | 68% | -18.1% (-30.8% to -5.6%) | 172 (123) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 157 | 118 (75) | 69% | 67% | -0.5% (-14.0% to +12.7%) | 141 (98) | -3.2% (-3.9% to -2.5%) | +0.4% (-0.3% to +1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 159 | 118 (75) | 69% | 67% | -0.5% (-14.0% to +12.7%) | 143 (100) | -3.1% (-3.8% to -2.4%) | +0.4% (-0.3% to +1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 131 | 118 (82) | 70% | 62% | +6.2% (-6.4% to +18.4%) | 115 (79) | -5.0% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 131 | 118 (82) | 70% | 62% | +6.2% (-6.4% to +18.4%) | 115 (79) | -5.0% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 162 | 103 (83) | 35% | 38% | -5.3% (-26.2% to +16.5%) | 143 (115) | +3.8% (+3.0% to +4.7%) | +0.5% (-0.2% to +1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 488 | 72 (49) | 43% | 48% | -3.2% (-27.4% to +20.9%) | 392 (140) | +7.6% (+6.3% to +9.2%) | -2.6% (-4.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 297 | 0 (0) | – | – | – (–) | 222 (82) | +7.4% (+6.2% to +8.9%) | -1.2% (-2.4% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 171 | 0 (0) | – | – | – (–) | 141 (69) | +6.3% (+5.4% to +7.2%) | -1.4% (-2.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 92 | 0 (0) | – | – | – (–) | 77 (54) | -5.6% (-6.1% to -5.0%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 580 | 0 (0) | – | – | – (–) | 458 (87) | +6.5% (+5.7% to +7.3%) | -1.4% (-2.1% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 672 | 0 (0) | – | – | – (–) | 535 (88) | +4.7% (+4.0% to +5.6%) | -1.3% (-1.8% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| sport = nfl, stat/market = moneyline | 50 | 0 (0) | – | – | – (–) | 43 (35) | -3.7% (-4.3% to -3.1%) | -0.4% (-0.9% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 40 | 0 (0) | – | – | – (–) | 34 (25) | -3.5% (-5.3% to -1.8%) | -2.2% (-3.3% to -1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 38 | 0 (0) | – | – | – (–) | 37 (27) | +7.3% (-2.2% to +20.0%) | -8.2% (-23.4% to +3.2%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| stat/market = receptions | 40 | 0 (0) | – | – | – (–) | 34 (25) | -3.5% (-5.3% to -1.8%) | -2.2% (-3.3% to -1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
