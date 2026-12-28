# Research lab report

Built 2026-12-28T19:37:53Z UTC from 28499 logged code candidates (26335 settled, 8752 with a close, 459 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 22283, ROI -5.3%; CLV n 4526 over 419 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 706, ROI -3.5%; CLV n 1188 over 358 games, +3.8%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3346, ROI +2.1%; CLV n 3038 over 327 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 26335, ROI -4.3%; CLV n 8120 over 331 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 594 over 100 games, +4.5%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 9330, ROI -5.6%; CLV n 3798 over 419 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 282, ROI +6.0%; CLV n 257 over 170 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 12953, ROI -5.2%; CLV n 735 over 271 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 274, ROI -10.0%; CLV n 337 over 235 games, -3.4%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2935, ROI -2.0%; CLV n 1429 over 322 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3974, ROI -5.5%; CLV n 2642 over 327 games, -5.9%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4786, ROI -3.2%; CLV n 980 over 292 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4153, ROI -4.6%; CLV n 1512 over 320 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 440, ROI +3.7%; CLV n 420 over 204 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 125, ROI +4.8%; CLV n 122 over 83 games, -5.1%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3148, ROI -4.4%; CLV n 554 over 237 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1891, ROI -6.7%; CLV n 130 over 94 games, -10.4%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 458 over 99 games, +6.8%)
- **stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2066, ROI -4.2%; CLV n 20 over 18 games, -21.0%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2543, ROI -6.6%; CLV n 47 over 35 games, -22.7%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 148, ROI -18.2%; CLV n 182 over 130 games, -3.6%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4948, ROI +2.3%; CLV n 4611 over 378 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 21113, ROI -5.8%; CLV n 3345 over 360 games, -8.1%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 126, ROI -0.3%; CLV n 156 over 107 games, -3.0%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 458 over 99 games, +6.8%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 23447, ROI -4.5%; CLV n 5509 over 381 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2888, ROI -3.2%; CLV n 3243 over 420 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 16622, ROI -5.4%; CLV n 1826 over 407 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2153, ROI +1.8%; CLV n 1890 over 322 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1781, ROI -0.7%; CLV n 2220 over 424 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5779, ROI -4.8%; CLV n 2816 over 335 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 13554, ROI -5.5%; CLV n 4346 over 397 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2458, ROI +2.0%; CLV n 2190 over 330 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 109, ROI -2.7%; CLV n 150 over 121 games, +3.6%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 249 over 92 games, +7.2%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 152 over 78 games, +6.2%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 8679, ROI -5.2%; CLV n 182 over 130 games, -7.8%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 22273, ROI -5.4%; CLV n 4514 over 418 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 634, ROI -3.6%; CLV n 773 over 327 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3353, ROI +2.3%; CLV n 3047 over 328 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 75, ROI -1.2%; CLV n 418 over 153 games, +7.5%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2466, ROI -5.8%; CLV n 1201 over 216 games, -3.6%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 16504, ROI -4.1%; CLV n 4460 over 392 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7365, ROI -4.5%; CLV n 3091 over 402 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 8248, ROI -6.5%; CLV n 3384 over 454 games, -3.8%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 18087, ROI -3.4%; CLV n 5368 over 331 games, -5.3%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 24820, ROI -5.0%; CLV n 7369 over 459 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1515, ROI +5.5%; CLV n 1383 over 184 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 706, ROI -3.5%; CLV n 673 over 253 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3346, ROI +2.1%; CLV n 3038 over 327 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 22283, ROI -5.3%; CLV n 4409 over 331 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 502 over 99 games, +6.4%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 92 over 63 games, -5.4%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 148, ROI -18.2%; CLV n 182 over 130 games, -3.6%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 343, ROI -0.0%; CLV n 345 over 195 games, +1.6%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 363, ROI -6.7%; CLV n 383 over 204 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2707, ROI +4.4%; CLV n 2434 over 311 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 639, ROI -7.7%; CLV n 604 over 216 games, -1.4%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1898, ROI -0.4%; CLV n 1832 over 354 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 126, ROI -0.3%; CLV n 154 over 105 games, -3.1%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 20111, ROI -5.8%; CLV n 2358 over 332 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 458 over 99 games, +6.8%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2935, ROI -2.0%; CLV n 1429 over 322 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3974, ROI -5.5%; CLV n 2642 over 327 games, -5.9%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4786, ROI -3.2%; CLV n 980 over 292 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 4153, ROI -4.6%; CLV n 1512 over 320 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 440, ROI +3.7%; CLV n 420 over 204 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 274, ROI -10.0%; CLV n 264 over 172 games, -3.4%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 125, ROI +4.8%; CLV n 122 over 83 games, -5.1%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 3148, ROI -4.4%; CLV n 554 over 237 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1891, ROI -6.7%; CLV n 130 over 94 games, -10.4%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 458 over 99 games, +6.8%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 48 over 38 games, -3.6%)
- **sport = nfl, stat/market = pass_tds**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 30 over 29 games, -4.5%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 28 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 2066, ROI -4.2%; CLV n 20 over 18 games, -21.0%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2543, ROI -6.6%; CLV n 47 over 35 games, -22.7%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 28499 | 26335 (343) | 65% | 65% | -4.3% (-5.3% to -3.4%) | 8752 (459) | -4.7% (-4.9% to -4.5%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 27726 | 26335 (343) | 65% | 65% | -4.3% (-5.3% to -3.4%) | 8120 (331) | -5.4% (-5.6% to -5.3%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 26918 | 24820 (342) | 65% | 65% | -5.0% (-6.0% to -3.9%) | 7369 (459) | -5.1% (-5.3% to -4.8%) | -0.2% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 24781 | 23447 (343) | 66% | 66% | -4.5% (-5.6% to -3.5%) | 5509 (381) | -6.5% (-6.8% to -6.3%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 23654 | 22283 (343) | 67% | 67% | -5.3% (-6.5% to -4.3%) | 4526 (419) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 23520 | 22283 (343) | 67% | 67% | -5.3% (-6.5% to -4.3%) | 4409 (331) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 23641 | 22273 (343) | 67% | 67% | -5.4% (-6.5% to -4.3%) | 4514 (418) | -8.9% (-9.1% to -8.7%) | -0.5% (-0.6% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 22318 | 21113 (342) | 66% | 67% | -5.8% (-7.1% to -4.6%) | 3345 (360) | -8.1% (-8.5% to -7.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 21249 | 20111 (336) | 68% | 68% | -5.8% (-7.0% to -4.4%) | 2358 (332) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 18867 | 18087 (343) | 65% | 64% | -3.4% (-4.6% to -2.2%) | 5368 (331) | -5.3% (-5.4% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 17711 | 16622 (339) | 69% | 69% | -5.4% (-6.6% to -4.2%) | 1826 (407) | -9.4% (-9.8% to -9.0%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 18114 | 16504 (308) | 66% | 66% | -4.1% (-5.2% to -2.9%) | 4460 (392) | -5.4% (-5.7% to -5.0%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 14409 | 13554 (343) | 64% | 64% | -5.5% (-6.7% to -4.1%) | 4346 (397) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 13660 | 12953 (330) | 71% | 71% | -5.2% (-6.4% to -3.9%) | 735 (271) | -9.5% (-10.3% to -8.9%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 10001 | 9330 (343) | 62% | 62% | -5.6% (-7.1% to -4.1%) | 3798 (419) | -8.7% (-8.9% to -8.4%) | -0.7% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 9192 | 8679 (316) | 73% | 73% | -5.2% (-6.5% to -3.9%) | 182 (130) | -7.8% (-9.4% to -6.4%) | +0.1% (-0.4% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 9632 | 8248 (337) | 64% | 65% | -6.5% (-8.3% to -4.6%) | 3384 (454) | -3.8% (-4.2% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7834 | 7365 (326) | 63% | 63% | -4.5% (-6.2% to -2.9%) | 3091 (402) | -4.2% (-4.5% to -3.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 6068 | 5779 (343) | 62% | 61% | -4.8% (-6.6% to -2.9%) | 2816 (335) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 5237 | 4948 (342) | 57% | 55% | +2.3% (-0.4% to +5.0%) | 4611 (378) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 5024 | 4786 (342) | 65% | 64% | -3.2% (-4.9% to -1.6%) | 980 (292) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 5024 | 4786 (342) | 65% | 64% | -3.2% (-4.9% to -1.6%) | 980 (292) | -3.8% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4342 | 4153 (340) | 62% | 63% | -4.6% (-6.6% to -2.6%) | 1512 (320) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4342 | 4153 (340) | 62% | 63% | -4.6% (-6.6% to -2.6%) | 1512 (320) | -5.2% (-5.6% to -4.9%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 4174 | 3974 (343) | 62% | 63% | -5.5% (-7.3% to -3.6%) | 2642 (327) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 4174 | 3974 (343) | 62% | 63% | -5.5% (-7.3% to -3.6%) | 2642 (327) | -5.9% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4545 | 3770 (339) | 49% | 49% | +0.8% (-2.6% to +4.0%) | 3962 (430) | -0.1% (-0.4% to +0.1%) | +0.2% (+0.1% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3485 | 3353 (339) | 51% | 50% | +2.3% (-1.6% to +5.8%) | 3047 (328) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3475 | 3346 (339) | 51% | 50% | +2.1% (-1.8% to +5.7%) | 3038 (327) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3475 | 3346 (339) | 51% | 50% | +2.1% (-1.8% to +5.7%) | 3038 (327) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3319 | 3148 (337) | 65% | 65% | -4.4% (-6.4% to -2.4%) | 554 (237) | -4.5% (-5.0% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3319 | 3148 (337) | 65% | 65% | -4.4% (-6.4% to -2.4%) | 554 (237) | -4.5% (-5.0% to -4.1%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 3100 | 2935 (342) | 63% | 62% | -2.0% (-4.3% to +0.4%) | 1429 (322) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 3100 | 2935 (342) | 63% | 62% | -2.0% (-4.3% to +0.4%) | 1429 (322) | -5.4% (-5.7% to -5.1%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3718 | 2888 (328) | 53% | 54% | -3.2% (-6.2% to -0.2%) | 3243 (420) | -1.6% (-1.9% to -1.3%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2808 | 2707 (323) | 52% | 51% | +4.4% (+0.4% to +8.4%) | 2434 (311) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2684 | 2543 (315) | 67% | 68% | -6.6% (-8.7% to -4.3%) | 47 (35) | -22.7% (-24.7% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2684 | 2543 (315) | 67% | 68% | -6.6% (-8.7% to -4.3%) | 47 (35) | -22.7% (-24.7% to -20.9%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2551 | 2466 (210) | 60% | 62% | -5.8% (-8.6% to -2.9%) | 1201 (216) | -3.6% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2565 | 2458 (327) | 53% | 53% | +2.0% (-2.2% to +6.0%) | 2190 (330) | -2.1% (-2.3% to -1.9%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2242 | 2153 (327) | 53% | 53% | +1.8% (-2.5% to +6.1%) | 1890 (322) | -2.4% (-2.5% to -2.2%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2193 | 2066 (315) | 70% | 68% | -4.2% (-6.7% to -1.8%) | 20 (18) | -21.0% (-24.0% to -17.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2193 | 2066 (315) | 70% | 68% | -4.2% (-6.7% to -1.8%) | 20 (18) | -21.0% (-24.0% to -17.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 2041 | 1898 (337) | 66% | 62% | -0.4% (-3.7% to +2.7%) | 1832 (354) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 2000 | 1891 (322) | 67% | 68% | -6.7% (-9.5% to -4.0%) | 130 (94) | -10.4% (-12.4% to -8.6%) | -2.5% (-3.4% to -1.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 2000 | 1891 (322) | 67% | 68% | -6.7% (-9.5% to -4.0%) | 130 (94) | -10.4% (-12.4% to -8.6%) | -2.5% (-3.4% to -1.7%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2478 | 1781 (332) | 45% | 46% | -0.7% (-5.1% to +3.8%) | 2220 (424) | +1.7% (+1.4% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1581 | 1515 (194) | 57% | 54% | +5.5% (+1.4% to +9.8%) | 1383 (184) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1591 | 1485 (325) | 45% | 46% | -0.1% (-5.1% to +4.8%) | 1476 (344) | +0.1% (-0.1% to +0.3%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1370 | 706 (263) | 44% | 48% | -3.5% (-10.2% to +3.2%) | 1188 (358) | +3.8% (+3.3% to +4.4%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 731 | 706 (263) | 44% | 48% | -3.5% (-10.2% to +3.2%) | 673 (253) | +1.5% (+1.2% to +1.9%) | -1.1% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 667 | 639 (225) | 45% | 49% | -7.7% (-16.0% to +0.1%) | 604 (216) | -1.4% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 857 | 634 (256) | 44% | 48% | -3.6% (-10.4% to +3.1%) | 773 (327) | +1.8% (+1.5% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 469 | 440 (212) | 68% | 63% | +3.7% (-2.6% to +9.8%) | 420 (204) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 469 | 440 (212) | 68% | 63% | +3.7% (-2.6% to +9.8%) | 420 (204) | -5.7% (-6.0% to -5.4%) | -0.5% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 402 | 363 (189) | 41% | 46% | -6.7% (-17.6% to +4.3%) | 383 (204) | +2.2% (+1.7% to +2.7%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 388 | 343 (179) | 48% | 50% | -0.0% (-9.2% to +9.4%) | 345 (195) | +1.6% (+0.6% to +2.9%) | -1.6% (-3.4% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 293 | 282 (177) | 60% | 57% | +6.0% (-3.4% to +15.2%) | 257 (170) | -2.2% (-2.7% to -1.7%) | -0.8% (-1.2% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 283 | 274 (178) | 63% | 68% | -10.0% (-19.0% to -0.7%) | 264 (172) | -3.4% (-4.0% to -2.9%) | +0.0% (-0.5% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 365 | 274 (178) | 63% | 68% | -10.0% (-19.0% to -0.7%) | 337 (235) | -3.4% (-3.8% to -2.9%) | +0.2% (-0.2% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 196 | 148 (99) | 57% | 68% | -18.2% (-30.7% to -5.8%) | 182 (130) | -3.6% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 196 | 148 (99) | 57% | 68% | -18.2% (-30.7% to -5.8%) | 182 (130) | -3.6% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 168 | 126 (79) | 69% | 67% | -0.3% (-12.9% to +12.8%) | 154 (105) | -3.1% (-3.8% to -2.3%) | +0.5% (-0.2% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 170 | 126 (79) | 69% | 67% | -0.3% (-12.9% to +12.8%) | 156 (107) | -3.0% (-3.7% to -2.3%) | +0.5% (-0.2% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 138 | 125 (86) | 69% | 62% | +4.8% (-8.0% to +16.6%) | 122 (83) | -5.1% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 138 | 125 (86) | 69% | 62% | +4.8% (-8.0% to +16.6%) | 122 (83) | -5.1% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 171 | 109 (88) | 36% | 38% | -2.7% (-22.9% to +19.3%) | 150 (121) | +3.6% (+2.8% to +4.4%) | +0.3% (-0.4% to +1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 516 | 75 (51) | 44% | 48% | -1.2% (-23.7% to +23.1%) | 418 (153) | +7.5% (+6.3% to +9.1%) | -2.5% (-4.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 326 | 0 (0) | – | – | – (–) | 249 (92) | +7.2% (+6.1% to +8.6%) | -1.3% (-2.3% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 183 | 0 (0) | – | – | – (–) | 152 (78) | +6.2% (+5.4% to +7.1%) | -1.3% (-1.9% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 108 | 0 (0) | – | – | – (–) | 92 (63) | -5.4% (-5.9% to -4.9%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 578 | 0 (0) | – | – | – (–) | 458 (99) | +6.8% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 626 | 0 (0) | – | – | – (–) | 502 (99) | +6.4% (+5.7% to +7.1%) | -1.4% (-2.0% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 578 | 0 (0) | – | – | – (–) | 458 (99) | +6.8% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 734 | 0 (0) | – | – | – (–) | 594 (100) | +4.5% (+3.9% to +5.3%) | -1.3% (-1.8% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 578 | 0 (0) | – | – | – (–) | 458 (99) | +6.8% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| sport = nfl, stat/market = moneyline | 56 | 0 (0) | – | – | – (–) | 48 (38) | -3.6% (-4.2% to -3.1%) | -0.3% (-0.7% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = receptions | 43 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| sport = soccer | 39 | 0 (0) | – | – | – (–) | 38 (28) | +7.1% (-2.2% to +19.9%) | -8.0% (-23.1% to +3.1%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 26 | 0 (0) | – | – | – (–) | 25 (25) | -2.2% (-3.0% to -1.5%) | +3.3% (+2.6% to +4.0%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 578 | 0 (0) | – | – | – (–) | 458 (99) | +6.8% (+6.1% to +7.7%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 15 | 0 (0) | – | – | – (–) | 14 (14) | +1.5% (-0.1% to +2.6%) | -2.1% (-2.6% to -1.6%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 34 | 0 (0) | – | – | – (–) | 30 (29) | -4.5% (-5.6% to -3.5%) | -0.8% (-1.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = receptions | 43 | 0 (0) | – | – | – (–) | 37 (28) | -3.5% (-5.3% to -1.9%) | -1.8% (-3.0% to -0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 7 | 0 (0) | – | – | – (–) | 6 (6) | -1.6% (6 games) | -5.6% (6 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
