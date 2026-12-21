# Research lab report

Built 2026-12-21T19:37:08Z UTC from 24693 logged code candidates (22488 settled, 7599 with a close, 390 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 18923, ROI -4.8%; CLV n 3886 over 354 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 619, ROI -5.9%; CLV n 1050 over 309 games, +4.0%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2946, ROI +0.9%; CLV n 2663 over 275 games, -1.7%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 22488, ROI -4.1%; CLV n 7040 over 278 games, -5.3%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 522 over 85 games, +4.9%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 7954, ROI -4.8%; CLV n 3282 over 354 games, -8.6%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 242, ROI +7.3%; CLV n 222 over 146 games, -2.2%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 10969, ROI -4.9%; CLV n 611 over 229 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 235, ROI -9.9%; CLV n 291 over 204 games, -3.5%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2534, ROI -2.2%; CLV n 1253 over 270 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3456, ROI -5.9%; CLV n 2311 over 276 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4099, ROI -3.4%; CLV n 852 over 245 games, -3.7%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3496, ROI -3.5%; CLV n 1283 over 269 games, -5.0%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 376, ROI +4.9%; CLV n 357 over 172 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 105, ROI +6.5%; CLV n 102 over 69 games, -5.4%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2693, ROI -3.4%; CLV n 492 over 206 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1605, ROI -6.3%; CLV n 109 over 78 games, -9.7%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 409 over 85 games, +7.0%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1740, ROI -4.8%; CLV n 17 over 15 games, -20.5%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2149, ROI -6.2%; CLV n 39 over 28 games, -22.3%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 131, ROI -15.9%; CLV n 162 over 115 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4304, ROI +1.5%; CLV n 3986 over 316 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 17949, ROI -5.4%; CLV n 2912 over 304 games, -7.9%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 104, ROI -2.3%; CLV n 130 over 91 games, -3.2%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 409 over 85 games, +7.0%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 19951, ROI -4.1%; CLV n 4763 over 324 games, -6.4%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2537, ROI -3.9%; CLV n 2836 over 352 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 14084, ROI -5.0%; CLV n 1562 over 344 games, -9.3%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1887, ROI +0.3%; CLV n 1650 over 271 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1575, ROI -2.2%; CLV n 1962 over 360 games, +1.8%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 4942, ROI -4.0%; CLV n 2425 over 282 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 11535, ROI -4.8%; CLV n 3737 over 332 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2155, ROI +0.8%; CLV n 1912 over 279 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 96, ROI -3.8%; CLV n 135 over 108 games, +4.0%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 215 over 80 games, +7.5%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 141 over 69 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 7338, ROI -4.9%; CLV n 151 over 107 games, -7.8%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 18911, ROI -4.9%; CLV n 3872 over 353 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 553, ROI -6.2%; CLV n 671 over 278 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2955, ROI +1.0%; CLV n 2674 over 276 games, -1.7%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 69, ROI -1.8%; CLV n 382 over 135 games, +7.7%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2278, ROI -6.0%; CLV n 1130 over 203 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 13836, ROI -3.7%; CLV n 3809 over 327 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 6374, ROI -4.3%; CLV n 2660 over 348 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7247, ROI -6.7%; CLV n 2968 over 387 games, -3.6%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 15241, ROI -2.9%; CLV n 4631 over 278 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 21145, ROI -4.7%; CLV n 6386 over 390 games, -5.0%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1343, ROI +4.4%; CLV n 1213 over 152 games, -2.6%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 619, ROI -5.9%; CLV n 588 over 218 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2946, ROI +0.9%; CLV n 2663 over 275 games, -1.7%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 18923, ROI -4.8%; CLV n 3789 over 278 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 449 over 85 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 73 over 52 games, -5.5%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 131, ROI -15.9%; CLV n 162 over 115 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 300, ROI -2.6%; CLV n 302 over 169 games, +1.8%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 319, ROI -8.9%; CLV n 337 over 177 games, +2.1%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2358, ROI +3.0%; CLV n 2114 over 261 games, -1.8%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 588, ROI -7.6%; CLV n 549 over 189 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1646, ROI +0.0%; CLV n 1570 over 295 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 104, ROI -2.3%; CLV n 128 over 89 games, -3.3%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 17042, ROI -5.2%; CLV n 2026 over 278 games, -11.4%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 409 over 85 games, +7.0%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2534, ROI -2.2%; CLV n 1253 over 270 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3456, ROI -5.9%; CLV n 2311 over 276 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4099, ROI -3.4%; CLV n 852 over 245 games, -3.7%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3496, ROI -3.5%; CLV n 1283 over 269 games, -5.0%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 376, ROI +4.9%; CLV n 357 over 172 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 235, ROI -9.9%; CLV n 225 over 146 games, -3.6%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 105, ROI +6.5%; CLV n 102 over 69 games, -5.4%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2693, ROI -3.4%; CLV n 492 over 206 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1605, ROI -6.3%; CLV n 109 over 78 games, -9.7%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 409 over 85 games, +7.0%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 42 over 34 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 31 over 23 games, -3.2%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1740, ROI -4.8%; CLV n 17 over 15 games, -20.5%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2149, ROI -6.2%; CLV n 39 over 28 games, -22.3%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 24693 | 22488 (290) | 65% | 64% | -4.1% (-5.1% to -3.1%) | 7599 (390) | -4.6% (-4.8% to -4.3%) | -0.2% (-0.4% to -0.0%) |  |
| sport = nba | 23996 | 22488 (290) | 65% | 64% | -4.1% (-5.1% to -3.1%) | 7040 (278) | -5.3% (-5.5% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 23290 | 21145 (289) | 65% | 65% | -4.7% (-5.8% to -3.5%) | 6386 (390) | -5.0% (-5.2% to -4.7%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 21403 | 19951 (290) | 66% | 66% | -4.1% (-5.3% to -3.0%) | 4763 (324) | -6.4% (-6.7% to -6.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 20399 | 18923 (290) | 68% | 67% | -4.8% (-6.0% to -3.7%) | 3886 (354) | -8.8% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 20286 | 18923 (290) | 68% | 67% | -4.8% (-6.0% to -3.7%) | 3789 (278) | -9.0% (-9.2% to -8.7%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 20386 | 18911 (290) | 68% | 67% | -4.9% (-6.1% to -3.6%) | 3872 (353) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 19257 | 17949 (289) | 67% | 67% | -5.4% (-6.8% to -4.0%) | 2912 (304) | -7.9% (-8.3% to -7.5%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 18289 | 17042 (283) | 68% | 68% | -5.2% (-6.6% to -3.8%) | 2026 (278) | -11.4% (-11.8% to -11.0%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 16183 | 15241 (290) | 65% | 64% | -2.9% (-4.2% to -1.6%) | 4631 (278) | -5.2% (-5.4% to -5.0%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 15236 | 14084 (286) | 70% | 69% | -5.0% (-6.3% to -3.7%) | 1562 (344) | -9.3% (-9.8% to -8.9%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 15521 | 13836 (258) | 66% | 66% | -3.7% (-4.9% to -2.5%) | 3809 (327) | -5.3% (-5.6% to -4.9%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 12445 | 11535 (290) | 64% | 64% | -4.8% (-6.2% to -3.4%) | 3737 (332) | -8.9% (-9.1% to -8.6%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 11758 | 10969 (277) | 71% | 71% | -4.9% (-6.2% to -3.5%) | 611 (229) | -9.4% (-10.2% to -8.7%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 8648 | 7954 (290) | 63% | 62% | -4.8% (-6.4% to -3.2%) | 3282 (354) | -8.6% (-8.9% to -8.3%) | -0.8% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 7901 | 7338 (263) | 73% | 73% | -4.9% (-6.3% to -3.5%) | 151 (107) | -7.8% (-9.4% to -6.4%) | -0.2% (-0.7% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 8510 | 7247 (286) | 64% | 65% | -6.7% (-8.5% to -4.7%) | 2968 (387) | -3.6% (-4.1% to -3.1%) | -0.6% (-1.0% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 6813 | 6374 (284) | 63% | 63% | -4.3% (-6.1% to -2.6%) | 2660 (348) | -4.1% (-4.4% to -3.7%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5276 | 4942 (290) | 62% | 61% | -4.0% (-5.9% to -2.0%) | 2425 (282) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4588 | 4304 (289) | 57% | 55% | +1.5% (-1.4% to +4.3%) | 3986 (316) | -3.4% (-3.6% to -3.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4350 | 4099 (289) | 65% | 64% | -3.4% (-5.2% to -1.6%) | 852 (245) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4350 | 4099 (289) | 65% | 64% | -3.4% (-5.2% to -1.6%) | 852 (245) | -3.7% (-4.1% to -3.4%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 3699 | 3496 (287) | 63% | 62% | -3.5% (-5.5% to -1.5%) | 1283 (269) | -5.0% (-5.4% to -4.6%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 3699 | 3496 (287) | 63% | 62% | -3.5% (-5.5% to -1.5%) | 1283 (269) | -5.0% (-5.4% to -4.6%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3671 | 3456 (290) | 62% | 63% | -5.9% (-8.0% to -3.9%) | 2311 (276) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3671 | 3456 (290) | 62% | 63% | -5.9% (-8.0% to -3.9%) | 2311 (276) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4030 | 3323 (287) | 48% | 49% | -0.9% (-4.5% to +2.7%) | 3484 (364) | -0.1% (-0.3% to +0.2%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3077 | 2955 (287) | 50% | 50% | +1.0% (-3.0% to +5.0%) | 2674 (276) | -1.7% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3067 | 2946 (287) | 50% | 50% | +0.9% (-3.1% to +4.9%) | 2663 (275) | -1.7% (-1.9% to -1.5%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3067 | 2946 (287) | 50% | 50% | +0.9% (-3.1% to +4.9%) | 2663 (275) | -1.7% (-1.9% to -1.5%) | +0.7% (+0.5% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 2889 | 2693 (284) | 66% | 65% | -3.4% (-5.5% to -1.3%) | 492 (206) | -4.4% (-4.9% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 2889 | 2693 (284) | 66% | 65% | -3.4% (-5.5% to -1.3%) | 492 (206) | -4.4% (-4.9% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3290 | 2537 (275) | 52% | 54% | -3.9% (-7.0% to -0.7%) | 2836 (352) | -1.6% (-1.9% to -1.2%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2712 | 2534 (289) | 63% | 62% | -2.2% (-4.8% to +0.4%) | 1253 (270) | -5.4% (-5.7% to -5.0%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2712 | 2534 (289) | 63% | 62% | -2.2% (-4.8% to +0.4%) | 1253 (270) | -5.4% (-5.7% to -5.0%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2455 | 2358 (273) | 52% | 51% | +3.0% (-1.4% to +7.3%) | 2114 (261) | -1.8% (-2.0% to -1.6%) | +0.8% (+0.6% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2359 | 2278 (198) | 60% | 61% | -6.0% (-8.9% to -3.0%) | 1130 (203) | -3.5% (-3.9% to -3.2%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2258 | 2155 (277) | 52% | 53% | +0.8% (-3.5% to +5.0%) | 1912 (279) | -2.1% (-2.3% to -1.9%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2297 | 2149 (262) | 68% | 68% | -6.2% (-8.4% to -3.7%) | 39 (28) | -22.3% (-24.4% to -20.0%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2297 | 2149 (262) | 68% | 68% | -6.2% (-8.4% to -3.7%) | 39 (28) | -22.3% (-24.4% to -20.0%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1970 | 1887 (277) | 52% | 53% | +0.3% (-4.4% to +4.9%) | 1650 (271) | -2.4% (-2.5% to -2.1%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1882 | 1740 (263) | 69% | 68% | -4.8% (-7.4% to -2.2%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1882 | 1740 (263) | 69% | 68% | -4.8% (-7.4% to -2.2%) | 17 (15) | -20.5% (-23.9% to -16.6%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1791 | 1646 (286) | 66% | 62% | +0.0% (-3.7% to +3.2%) | 1570 (295) | -6.6% (-6.7% to -6.4%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1723 | 1605 (270) | 68% | 68% | -6.3% (-9.4% to -3.3%) | 109 (78) | -9.7% (-11.8% to -7.6%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1723 | 1605 (270) | 68% | 68% | -6.3% (-9.4% to -3.3%) | 109 (78) | -9.7% (-11.8% to -7.6%) | -2.4% (-3.5% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2211 | 1575 (282) | 44% | 46% | -2.2% (-6.9% to +2.4%) | 1962 (360) | +1.8% (+1.5% to +2.2%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1403 | 1343 (163) | 56% | 53% | +4.4% (-0.2% to +8.9%) | 1213 (152) | -2.6% (-2.9% to -2.4%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1412 | 1314 (277) | 44% | 46% | -1.9% (-6.9% to +3.2%) | 1301 (291) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.4% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1227 | 619 (227) | 43% | 48% | -5.9% (-13.1% to +1.3%) | 1050 (309) | +4.0% (+3.3% to +4.6%) | -1.6% (-2.4% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 643 | 619 (227) | 43% | 48% | -5.9% (-13.1% to +1.3%) | 588 (218) | +1.5% (+1.1% to +1.9%) | -1.2% (-1.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 612 | 588 (199) | 45% | 49% | -7.6% (-16.3% to +0.7%) | 549 (189) | -1.3% (-1.7% to -0.9%) | +0.5% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 751 | 553 (220) | 43% | 48% | -6.2% (-13.5% to +1.4%) | 671 (278) | +1.8% (+1.4% to +2.1%) | -1.1% (-1.4% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 406 | 376 (180) | 69% | 63% | +4.9% (-1.8% to +11.8%) | 357 (172) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 406 | 376 (180) | 69% | 63% | +4.9% (-1.8% to +11.8%) | 357 (172) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 356 | 319 (164) | 40% | 46% | -8.9% (-20.0% to +2.9%) | 337 (177) | +2.1% (+1.6% to +2.8%) | -2.0% (-2.6% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 342 | 300 (154) | 47% | 50% | -2.6% (-13.0% to +8.2%) | 302 (169) | +1.8% (+0.6% to +3.3%) | -1.8% (-4.0% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 257 | 242 (152) | 60% | 57% | +7.3% (-2.5% to +16.4%) | 222 (146) | -2.2% (-2.7% to -1.6%) | -0.9% (-1.3% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 246 | 235 (152) | 63% | 67% | -9.9% (-19.7% to -0.2%) | 225 (146) | -3.6% (-4.2% to -3.1%) | -0.2% (-0.8% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 320 | 235 (152) | 63% | 67% | -9.9% (-19.7% to -0.2%) | 291 (204) | -3.5% (-4.0% to -3.0%) | +0.0% (-0.4% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 175 | 131 (86) | 59% | 68% | -15.9% (-29.5% to -3.1%) | 162 (115) | -3.7% (-4.3% to -3.2%) | -0.1% (-0.7% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 175 | 131 (86) | 59% | 68% | -15.9% (-29.5% to -3.1%) | 162 (115) | -3.7% (-4.3% to -3.2%) | -0.1% (-0.7% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 121 | 105 (72) | 70% | 62% | +6.5% (-7.0% to +19.4%) | 102 (69) | -5.4% (-5.9% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 121 | 105 (72) | 70% | 62% | +6.5% (-7.0% to +19.4%) | 102 (69) | -5.4% (-5.9% to -4.9%) | -0.5% (-0.9% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 144 | 104 (66) | 67% | 67% | -2.3% (-17.1% to +11.8%) | 128 (89) | -3.3% (-4.0% to -2.5%) | +0.3% (-0.5% to +1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 146 | 104 (66) | 67% | 67% | -2.3% (-17.1% to +11.8%) | 130 (91) | -3.2% (-4.0% to -2.5%) | +0.2% (-0.5% to +1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 154 | 96 (78) | 35% | 38% | -3.8% (-26.8% to +19.5%) | 135 (108) | +4.0% (+3.2% to +4.9%) | +0.7% (-0.0% to +1.5%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 479 | 69 (46) | 43% | 48% | -1.8% (-26.2% to +22.9%) | 382 (135) | +7.7% (+6.4% to +9.4%) | -2.5% (-4.6% to -0.9%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 291 | 0 (0) | – | – | – (–) | 215 (80) | +7.5% (+6.2% to +9.1%) | -1.1% (-2.4% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 170 | 0 (0) | – | – | – (–) | 141 (69) | +6.3% (+5.4% to +7.2%) | -1.4% (-2.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 88 | 0 (0) | – | – | – (–) | 73 (52) | -5.5% (-6.1% to -5.0%) | -0.6% (-1.0% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 527 | 0 (0) | – | – | – (–) | 409 (85) | +7.0% (+6.2% to +8.0%) | -1.1% (-1.8% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 571 | 0 (0) | – | – | – (–) | 449 (85) | +6.5% (+5.8% to +7.4%) | -1.3% (-2.0% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 527 | 0 (0) | – | – | – (–) | 409 (85) | +7.0% (+6.2% to +8.0%) | -1.1% (-1.8% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 659 | 0 (0) | – | – | – (–) | 522 (85) | +4.9% (+4.1% to +5.7%) | -1.2% (-1.8% to -0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 527 | 0 (0) | – | – | – (–) | 409 (85) | +7.0% (+6.2% to +8.0%) | -1.1% (-1.8% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| sport = nfl, stat/market = moneyline | 49 | 0 (0) | – | – | – (–) | 42 (34) | -3.7% (-4.3% to -3.1%) | -0.4% (-0.8% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 37 | 0 (0) | – | – | – (–) | 31 (23) | -3.2% (-5.2% to -1.5%) | -2.5% (-3.6% to -1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| sport = soccer | 38 | 0 (0) | – | – | – (–) | 37 (27) | +7.3% (-2.2% to +20.0%) | -8.2% (-23.4% to +3.2%) | hypothesis (range includes zero) |
| sport = soccer, stat/market = moneyline | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| sport = soccer, stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| sport = soccer, stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| sport = soccer, stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
| stat/market = anytime_td | 527 | 0 (0) | – | – | – (–) | 409 (85) | +7.0% (+6.2% to +8.0%) | -1.1% (-1.8% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| stat/market = receptions | 37 | 0 (0) | – | – | – (–) | 31 (23) | -3.2% (-5.2% to -1.5%) | -2.5% (-3.6% to -1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
