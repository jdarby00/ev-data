# Research lab report

Built 2026-12-20T11:12:36Z UTC from 23346 logged code candidates (21740 settled, 7303 with a close, 368 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 18274, ROI -5.0%; CLV n 3737 over 334 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 603, ROI -6.3%; CLV n 984 over 292 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2863, ROI +1.2%; CLV n 2582 over 265 games, -1.7%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 21740, ROI -4.2%; CLV n 6807 over 268 games, -5.3%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 460 over 74 games, +5.1%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 7695, ROI -4.9%; CLV n 3157 over 334 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 235, ROI +6.7%; CLV n 215 over 141 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 10579, ROI -5.1%; CLV n 587 over 220 games, -9.5%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 226, ROI -10.1%; CLV n 276 over 193 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2457, ROI -2.5%; CLV n 1214 over 261 games, -5.3%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3347, ROI -6.1%; CLV n 2234 over 266 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3961, ROI -3.3%; CLV n 829 over 237 games, -3.7%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3363, ROI -3.6%; CLV n 1236 over 259 games, -5.1%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 361, ROI +6.0%; CLV n 342 over 166 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI +8.5%; CLV n 96 over 64 games, -5.3%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2614, ROI -3.6%; CLV n 476 over 200 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1551, ROI -6.5%; CLV n 108 over 77 games, -9.4%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 361 over 74 games, +7.3%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1683, ROI -5.1%; CLV n 17 over 15 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2078, ROI -6.4%; CLV n 39 over 28 games, -22.3%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 126, ROI -15.8%; CLV n 153 over 109 games, -3.8%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4170, ROI +1.8%; CLV n 3852 over 301 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 17344, ROI -5.6%; CLV n 2813 over 291 games, -7.9%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 100, ROI -3.0%; CLV n 124 over 86 games, -3.5%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 361 over 74 games, +7.3%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 19277, ROI -4.3%; CLV n 4596 over 309 games, -6.4%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2463, ROI -3.8%; CLV n 2707 over 331 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 13588, ROI -5.2%; CLV n 1492 over 324 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1840, ROI +0.8%; CLV n 1606 over 261 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1528, ROI -2.3%; CLV n 1864 over 340 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4784, ROI -4.1%; CLV n 2341 over 272 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 11151, ROI -4.9%; CLV n 3598 over 315 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2098, ROI +1.4%; CLV n 1858 over 269 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 93, ROI -9.7%; CLV n 126 over 100 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 191 over 69 games, +7.9%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 123 over 61 games, +6.4%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 7073, ROI -5.2%; CLV n 141 over 100 games, -8.0%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 18262, ROI -5.1%; CLV n 3723 over 333 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 538, ROI -6.8%; CLV n 639 over 264 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2872, ROI +1.4%; CLV n 2593 over 266 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 68, ROI -0.4%; CLV n 348 over 123 games, +7.9%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2236, ROI -5.8%; CLV n 1112 over 199 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 13409, ROI -3.9%; CLV n 3644 over 309 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 6095, ROI -4.5%; CLV n 2547 over 332 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7022, ROI -6.9%; CLV n 2819 over 365 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 14718, ROI -3.0%; CLV n 4484 over 268 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 20411, ROI -4.8%; CLV n 6101 over 368 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1329, ROI +4.8%; CLV n 1202 over 151 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 603, ROI -6.3%; CLV n 574 over 212 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2863, ROI +1.2%; CLV n 2582 over 265 games, -1.7%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 18274, ROI -5.0%; CLV n 3651 over 268 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 397 over 74 games, +6.8%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 63 over 43 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 126, ROI -15.8%; CLV n 153 over 109 games, -3.8%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 290, ROI -2.8%; CLV n 293 over 164 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 313, ROI -9.6%; CLV n 328 over 170 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2284, ROI +3.5%; CLV n 2042 over 251 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 579, ROI -7.8%; CLV n 540 over 184 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1596, ROI +0.3%; CLV n 1517 over 281 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 100, ROI -3.0%; CLV n 122 over 84 games, -3.6%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 16452, ROI -5.5%; CLV n 1945 over 268 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 361 over 74 games, +7.3%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2457, ROI -2.5%; CLV n 1214 over 261 games, -5.3%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3347, ROI -6.1%; CLV n 2234 over 266 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 3961, ROI -3.3%; CLV n 829 over 237 games, -3.7%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3363, ROI -3.6%; CLV n 1236 over 259 games, -5.1%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 361, ROI +6.0%; CLV n 342 over 166 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 226, ROI -10.1%; CLV n 216 over 140 games, -3.8%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 99, ROI +8.5%; CLV n 96 over 64 games, -5.3%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2614, ROI -3.6%; CLV n 476 over 200 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1551, ROI -6.5%; CLV n 108 over 77 games, -9.4%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 361 over 74 games, +7.3%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 37 over 30 games, -3.5%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1683, ROI -5.1%; CLV n 17 over 15 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2078, ROI -6.4%; CLV n 39 over 28 games, -22.3%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 23346 | 21740 (280) | 65% | 64% | -4.2% (-5.3% to -3.2%) | 7303 (368) | -4.6% (-4.9% to -4.4%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 22717 | 21740 (280) | 65% | 64% | -4.2% (-5.3% to -3.2%) | 6807 (268) | -5.3% (-5.5% to -5.1%) | -0.1% (-0.2% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 21957 | 20411 (279) | 65% | 65% | -4.8% (-6.0% to -3.7%) | 6101 (368) | -5.0% (-5.3% to -4.7%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 20218 | 19277 (280) | 66% | 66% | -4.3% (-5.5% to -3.1%) | 4596 (309) | -6.4% (-6.7% to -6.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 19240 | 18274 (280) | 68% | 67% | -5.0% (-6.3% to -3.9%) | 3737 (334) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 19138 | 18274 (280) | 68% | 67% | -5.0% (-6.3% to -3.9%) | 3651 (268) | -9.0% (-9.2% to -8.7%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 19227 | 18262 (280) | 68% | 67% | -5.1% (-6.3% to -3.9%) | 3723 (333) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 18183 | 17344 (279) | 67% | 67% | -5.6% (-7.0% to -4.3%) | 2813 (291) | -7.9% (-8.3% to -7.5%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 17238 | 16452 (273) | 68% | 68% | -5.5% (-6.9% to -4.1%) | 1945 (268) | -11.4% (-11.8% to -11.0%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 15265 | 14718 (280) | 65% | 64% | -3.0% (-4.3% to -1.7%) | 4484 (268) | -5.2% (-5.4% to -5.0%) | +0.1% (-0.1% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 14357 | 13588 (276) | 70% | 69% | -5.2% (-6.5% to -3.9%) | 1492 (324) | -9.4% (-9.8% to -9.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 14531 | 13409 (251) | 66% | 66% | -3.9% (-5.2% to -2.6%) | 3644 (309) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 11742 | 11151 (280) | 64% | 64% | -4.9% (-6.3% to -3.5%) | 3598 (315) | -8.9% (-9.1% to -8.7%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 11082 | 10579 (267) | 71% | 71% | -5.1% (-6.5% to -3.8%) | 587 (220) | -9.5% (-10.2% to -8.8%) | -0.6% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 8165 | 7695 (280) | 63% | 62% | -4.9% (-6.6% to -3.4%) | 3157 (334) | -8.7% (-8.9% to -8.3%) | -0.8% (-1.2% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 7445 | 7073 (253) | 73% | 73% | -5.2% (-6.7% to -3.8%) | 141 (100) | -8.0% (-9.7% to -6.5%) | -0.3% (-0.9% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 8081 | 7022 (276) | 64% | 65% | -6.9% (-8.8% to -4.9%) | 2819 (365) | -3.7% (-4.2% to -3.2%) | -0.6% (-1.0% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 6499 | 6095 (276) | 63% | 63% | -4.5% (-6.2% to -2.7%) | 2547 (332) | -4.1% (-4.4% to -3.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 4988 | 4784 (280) | 62% | 61% | -4.1% (-6.1% to -2.2%) | 2341 (272) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4388 | 4170 (279) | 57% | 55% | +1.8% (-1.1% to +4.8%) | 3852 (301) | -3.4% (-3.6% to -3.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4125 | 3961 (279) | 65% | 64% | -3.3% (-5.2% to -1.5%) | 829 (237) | -3.7% (-4.1% to -3.4%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4125 | 3961 (279) | 65% | 64% | -3.3% (-5.2% to -1.5%) | 829 (237) | -3.7% (-4.1% to -3.4%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3485 | 3363 (277) | 63% | 62% | -3.6% (-5.8% to -1.5%) | 1236 (259) | -5.1% (-5.5% to -4.7%) | +0.3% (+0.0% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3485 | 3363 (277) | 63% | 62% | -3.6% (-5.8% to -1.5%) | 1236 (259) | -5.1% (-5.5% to -4.7%) | +0.3% (+0.0% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3491 | 3347 (280) | 62% | 62% | -6.1% (-8.1% to -4.0%) | 2234 (266) | -5.8% (-6.0% to -5.6%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3491 | 3347 (280) | 62% | 62% | -6.1% (-8.1% to -4.0%) | 2234 (266) | -5.8% (-6.0% to -5.6%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 3853 | 3231 (277) | 48% | 49% | -0.6% (-4.1% to +3.1%) | 3344 (343) | -0.1% (-0.4% to +0.2%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 2964 | 2872 (277) | 51% | 50% | +1.4% (-2.8% to +5.5%) | 2593 (266) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2954 | 2863 (277) | 50% | 50% | +1.2% (-3.0% to +5.4%) | 2582 (265) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2954 | 2863 (277) | 50% | 50% | +1.2% (-3.0% to +5.4%) | 2582 (265) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2737 | 2614 (274) | 66% | 65% | -3.6% (-5.7% to -1.5%) | 476 (200) | -4.4% (-4.9% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2737 | 2614 (274) | 66% | 65% | -3.6% (-5.7% to -1.5%) | 476 (200) | -4.4% (-4.9% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3128 | 2463 (265) | 53% | 54% | -3.8% (-7.1% to -0.4%) | 2707 (331) | -1.6% (-2.0% to -1.3%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2583 | 2457 (279) | 63% | 62% | -2.5% (-5.2% to +0.1%) | 1214 (261) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2583 | 2457 (279) | 63% | 62% | -2.5% (-5.2% to +0.1%) | 1214 (261) | -5.3% (-5.7% to -5.0%) | -0.2% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2355 | 2284 (263) | 52% | 51% | +3.5% (-0.8% to +8.2%) | 2042 (251) | -1.9% (-2.1% to -1.7%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2316 | 2236 (195) | 60% | 61% | -5.8% (-8.7% to -2.8%) | 1112 (199) | -3.5% (-3.9% to -3.2%) | -0.4% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2184 | 2098 (267) | 53% | 53% | +1.4% (-3.1% to +5.9%) | 1858 (269) | -2.1% (-2.3% to -1.9%) | -0.1% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2173 | 2078 (252) | 68% | 68% | -6.4% (-8.8% to -3.9%) | 39 (28) | -22.3% (-24.4% to -20.0%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2173 | 2078 (252) | 68% | 68% | -6.4% (-8.8% to -3.9%) | 39 (28) | -22.3% (-24.4% to -20.0%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1909 | 1840 (267) | 52% | 53% | +0.8% (-4.1% to +5.3%) | 1606 (261) | -2.4% (-2.6% to -2.2%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1770 | 1683 (253) | 69% | 68% | -5.1% (-7.7% to -2.5%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1770 | 1683 (253) | 69% | 68% | -5.1% (-7.7% to -2.5%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1703 | 1596 (276) | 66% | 62% | +0.3% (-3.4% to +3.7%) | 1517 (281) | -6.5% (-6.7% to -6.3%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1628 | 1551 (260) | 68% | 68% | -6.5% (-9.7% to -3.4%) | 108 (77) | -9.4% (-11.5% to -7.4%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1628 | 1551 (260) | 68% | 68% | -6.5% (-9.7% to -3.4%) | 108 (77) | -9.4% (-11.5% to -7.4%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2092 | 1528 (273) | 44% | 46% | -2.3% (-7.3% to +2.4%) | 1864 (340) | +1.7% (+1.4% to +2.1%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1389 | 1329 (162) | 56% | 53% | +4.8% (+0.5% to +9.3%) | 1202 (151) | -2.6% (-2.9% to -2.4%) | -0.2% (-0.5% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1355 | 1275 (268) | 44% | 46% | -1.8% (-7.0% to +3.7%) | 1259 (278) | +0.1% (-0.2% to +0.3%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1152 | 603 (221) | 43% | 48% | -6.3% (-13.8% to +1.0%) | 984 (292) | +3.9% (+3.2% to +4.6%) | -1.7% (-2.5% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 625 | 603 (221) | 43% | 48% | -6.3% (-13.8% to +1.0%) | 574 (212) | +1.5% (+1.1% to +1.8%) | -1.3% (-1.7% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 599 | 579 (194) | 45% | 49% | -7.8% (-16.5% to +0.7%) | 540 (184) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 715 | 538 (214) | 43% | 48% | -6.8% (-14.4% to +0.7%) | 639 (264) | +1.7% (+1.4% to +2.1%) | -1.1% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 381 | 361 (174) | 70% | 63% | +6.0% (-1.2% to +12.6%) | 342 (166) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 381 | 361 (174) | 70% | 63% | +6.0% (-1.2% to +12.6%) | 342 (166) | -5.6% (-5.9% to -5.3%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 346 | 313 (160) | 40% | 46% | -9.6% (-20.5% to +2.1%) | 328 (170) | +2.1% (+1.5% to +2.7%) | -2.1% (-2.7% to -1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 330 | 290 (150) | 47% | 50% | -2.8% (-13.4% to +8.5%) | 293 (164) | +1.8% (+0.6% to +3.4%) | -2.0% (-4.1% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 246 | 235 (147) | 60% | 57% | +6.7% (-3.2% to +16.2%) | 215 (141) | -2.1% (-2.7% to -1.5%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 232 | 226 (146) | 62% | 67% | -10.1% (-20.0% to -0.5%) | 216 (140) | -3.8% (-4.4% to -3.3%) | -0.4% (-1.0% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 300 | 226 (146) | 62% | 67% | -10.1% (-20.0% to -0.5%) | 276 (193) | -3.7% (-4.1% to -3.2%) | -0.1% (-0.5% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 163 | 126 (83) | 59% | 68% | -15.8% (-29.3% to -2.3%) | 153 (109) | -3.8% (-4.4% to -3.2%) | -0.2% (-0.8% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 163 | 126 (83) | 59% | 68% | -15.8% (-29.3% to -2.3%) | 153 (109) | -3.8% (-4.4% to -3.2%) | -0.2% (-0.8% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 136 | 100 (63) | 67% | 67% | -3.0% (-19.0% to +11.5%) | 122 (84) | -3.6% (-4.2% to -2.9%) | +0.0% (-0.7% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 138 | 100 (63) | 67% | 67% | -3.0% (-19.0% to +11.5%) | 124 (86) | -3.5% (-4.2% to -2.8%) | +0.0% (-0.7% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 112 | 99 (67) | 72% | 62% | +8.5% (-5.4% to +21.2%) | 96 (64) | -5.3% (-5.9% to -4.8%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 112 | 99 (67) | 72% | 62% | +8.5% (-5.4% to +21.2%) | 96 (64) | -5.3% (-5.9% to -4.8%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 143 | 93 (75) | 33% | 38% | -9.7% (-32.3% to +15.0%) | 126 (100) | +4.2% (+3.3% to +5.1%) | +0.9% (+0.1% to +1.7%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 440 | 68 (45) | 44% | 48% | -0.4% (-25.3% to +24.7%) | 348 (123) | +7.9% (+6.4% to +9.7%) | -2.5% (-4.8% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 263 | 0 (0) | – | – | – (–) | 191 (69) | +7.9% (+6.4% to +9.6%) | -0.9% (-2.3% to +0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 152 | 0 (0) | – | – | – (–) | 123 (61) | +6.4% (+5.4% to +7.4%) | -1.4% (-2.1% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 78 | 0 (0) | – | – | – (–) | 63 (43) | -5.5% (-6.0% to -4.8%) | -0.6% (-1.1% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 24 | 0 (0) | – | – | – (–) | 23 (23) | -2.3% (-3.1% to -1.5%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 474 | 0 (0) | – | – | – (–) | 361 (74) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 514 | 0 (0) | – | – | – (–) | 397 (74) | +6.8% (+5.9% to +7.7%) | -1.2% (-2.0% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 474 | 0 (0) | – | – | – (–) | 361 (74) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 592 | 0 (0) | – | – | – (–) | 460 (74) | +5.1% (+4.3% to +6.0%) | -1.2% (-1.8% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 474 | 0 (0) | – | – | – (–) | 361 (74) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| sport = nfl, stat/market = moneyline | 44 | 0 (0) | – | – | – (–) | 37 (30) | -3.5% (-4.1% to -2.9%) | -0.4% (-0.8% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| sport = nfl, stat/market = receptions | 34 | 0 (0) | – | – | – (–) | 28 (20) | -2.8% (-5.0% to -0.9%) | -2.7% (-3.9% to -1.3%) | hypothesis |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 37 | 0 (0) | – | – | – (–) | 36 (26) | +7.6% (-2.3% to +21.0%) | -8.5% (-23.9% to +3.2%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 24 | 0 (0) | – | – | – (–) | 23 (23) | -2.3% (-3.1% to -1.5%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 474 | 0 (0) | – | – | – (–) | 361 (74) | +7.3% (+6.4% to +8.3%) | -1.0% (-1.8% to -0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 11 | 0 (0) | – | – | – (–) | 10 (10) | +1.5% (-0.6% to +3.0%) | -1.8% (-2.2% to -1.2%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 22 | 0 (0) | – | – | – (–) | 18 (18) | -4.6% (-6.0% to -3.1%) | -1.0% (-1.8% to -0.2%) | hypothesis |
| stat/market = receptions | 34 | 0 (0) | – | – | – (–) | 28 (20) | -2.8% (-5.0% to -0.9%) | -2.7% (-3.9% to -1.3%) | hypothesis |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
