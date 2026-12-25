# Research lab report

Built 2026-12-25T19:37:33Z UTC from 26647 logged code candidates (24586 settled, 8218 with a close, 420 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 20757, ROI -5.4%; CLV n 4245 over 383 games, -8.9%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 667, ROI -5.5%; CLV n 1107 over 330 games, +3.9%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 3162, ROI +2.1%; CLV n 2866 over 303 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 24586, ROI -4.4%; CLV n 7647 over 306 games, -5.4%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 534 over 87 games, +4.8%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 8718, ROI -5.5%; CLV n 3570 over 383 games, -8.7%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 262, ROI +6.5%; CLV n 240 over 159 games, -2.1%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 12039, ROI -5.3%; CLV n 682 over 251 games, -9.6%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 255, ROI -11.0%; CLV n 312 over 219 games, -3.4%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2765, ROI -1.9%; CLV n 1360 over 298 games, -5.4%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3744, ROI -5.7%; CLV n 2500 over 303 games, -5.8%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4474, ROI -3.5%; CLV n 920 over 270 games, -3.8%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3847, ROI -4.6%; CLV n 1413 over 297 games, -5.2%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 409, ROI +3.9%; CLV n 389 over 188 games, -5.7%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI +6.2%; CLV n 115 over 79 games, -5.0%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2936, ROI -3.8%; CLV n 522 over 221 games, -4.5%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1760, ROI -7.0%; CLV n 120 over 88 games, -10.3%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 33 over 24 games, -3.4%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1924, ROI -4.8%; CLV n 19 over 17 games, -21.1%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2354, ROI -7.0%; CLV n 44 over 32 games, -22.6%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 140, ROI -18.6%; CLV n 171 over 122 games, -3.7%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 4662, ROI +2.1%; CLV n 4329 over 345 games, -3.5%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 19669, ROI -5.9%; CLV n 3158 over 331 games, -8.1%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 115, ROI -1.9%; CLV n 142 over 99 games, -3.1%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 21859, ROI -4.5%; CLV n 5187 over 353 games, -6.5%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 2727, ROI -3.6%; CLV n 3031 over 382 games, -1.6%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 15453, ROI -5.5%; CLV n 1708 over 373 games, -9.4%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 2025, ROI +1.8%; CLV n 1777 over 299 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1690, ROI -1.4%; CLV n 2084 over 389 games, +1.7%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 5418, ROI -4.7%; CLV n 2649 over 310 games, -8.2%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 12654, ROI -5.4%; CLV n 4077 over 361 games, -8.9%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 2313, ROI +2.1%; CLV n 2060 over 307 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 103, ROI -5.3%; CLV n 143 over 115 games, +3.8%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 222 over 82 games, +7.4%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 141 over 69 games, +6.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 8053, ROI -5.4%; CLV n 170 over 121 games, -8.0%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 20747, ROI -5.4%; CLV n 4233 over 382 games, -8.9%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 598, ROI -5.6%; CLV n 718 over 299 games, +1.8%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 3169, ROI +2.3%; CLV n 2875 over 304 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 72, ROI -3.2%; CLV n 392 over 140 games, +7.6%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 2295, ROI -5.7%; CLV n 1142 over 207 games, -3.5%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 15239, ROI -4.2%; CLV n 4122 over 357 games, -5.4%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 7052, ROI -4.4%; CLV n 2954 over 377 games, -4.2%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 7780, ROI -6.5%; CLV n 3172 over 417 games, -3.8%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 16806, ROI -3.5%; CLV n 5046 over 306 games, -5.2%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 23112, ROI -5.1%; CLV n 6875 over 420 games, -5.1%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1474, ROI +5.8%; CLV n 1343 over 174 games, -2.7%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 667, ROI -5.5%; CLV n 636 over 237 games, +1.6%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 3162, ROI +2.1%; CLV n 2866 over 303 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 20757, ROI -5.4%; CLV n 4145 over 306 games, -9.0%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 458 over 87 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 76 over 53 games, -5.6%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 140, ROI -18.6%; CLV n 171 over 122 games, -3.7%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 320, ROI -2.8%; CLV n 322 over 181 games, +1.7%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 347, ROI -8.0%; CLV n 365 over 192 games, +2.2%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2546, ROI +4.3%; CLV n 2284 over 288 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 616, ROI -6.9%; CLV n 582 over 203 games, -1.3%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1796, ROI -0.2%; CLV n 1723 over 323 games, -6.5%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 115, ROI -1.9%; CLV n 140 over 97 games, -3.2%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 18706, ROI -5.8%; CLV n 2211 over 305 games, -11.5%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 2765, ROI -1.9%; CLV n 1360 over 298 games, -5.4%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 3744, ROI -5.7%; CLV n 2500 over 303 games, -5.8%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 4474, ROI -3.5%; CLV n 920 over 270 games, -3.8%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 3847, ROI -4.6%; CLV n 1413 over 297 games, -5.2%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 409, ROI +3.9%; CLV n 389 over 188 games, -5.7%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 255, ROI -11.0%; CLV n 245 over 160 games, -3.5%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 118, ROI +6.2%; CLV n 115 over 79 games, -5.0%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 2936, ROI -3.8%; CLV n 522 over 221 games, -4.5%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 1760, ROI -7.0%; CLV n 120 over 88 games, -10.3%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 418 over 87 games, +7.0%)
- **sport = nfl, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 43 over 35 games, -3.7%)
- **sport = nfl, stat/market = receptions**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 33 over 24 games, -3.4%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1924, ROI -4.8%; CLV n 19 over 17 games, -21.1%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative CLV (settled 2354, ROI -7.0%; CLV n 44 over 32 games, -22.6%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 26647 | 24586 (318) | 65% | 64% | -4.4% (-5.4% to -3.4%) | 8218 (420) | -4.7% (-4.9% to -4.5%) | -0.2% (-0.3% to -0.0%) |  |
| sport = nba | 25937 | 24586 (318) | 65% | 64% | -4.4% (-5.4% to -3.4%) | 7647 (306) | -5.4% (-5.6% to -5.2%) | -0.0% (-0.1% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 25107 | 23112 (317) | 65% | 65% | -5.1% (-6.2% to -4.0%) | 6875 (420) | -5.1% (-5.3% to -4.8%) | -0.2% (-0.4% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 23154 | 21859 (318) | 66% | 66% | -4.5% (-5.7% to -3.4%) | 5187 (353) | -6.5% (-6.8% to -6.2%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 22079 | 20757 (318) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 4245 (383) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 21962 | 20757 (318) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 4145 (306) | -9.0% (-9.2% to -8.8%) | -0.6% (-0.7% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 22068 | 20747 (318) | 67% | 67% | -5.4% (-6.6% to -4.3%) | 4233 (382) | -8.9% (-9.2% to -8.7%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 20837 | 19669 (317) | 66% | 67% | -5.9% (-7.3% to -4.6%) | 3158 (331) | -8.1% (-8.5% to -7.7%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 19806 | 18706 (311) | 68% | 68% | -5.8% (-7.1% to -4.5%) | 2211 (305) | -11.5% (-11.9% to -11.2%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 17546 | 16806 (318) | 65% | 64% | -3.5% (-4.7% to -2.3%) | 5046 (306) | -5.2% (-5.5% to -5.1%) | +0.1% (-0.0% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 16502 | 15453 (314) | 69% | 69% | -5.5% (-6.7% to -4.3%) | 1708 (373) | -9.4% (-9.8% to -9.1%) | -0.5% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 16693 | 15239 (286) | 66% | 66% | -4.2% (-5.5% to -3.0%) | 4122 (357) | -5.4% (-5.7% to -5.0%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 13457 | 12654 (318) | 64% | 64% | -5.4% (-6.8% to -4.0%) | 4077 (361) | -8.9% (-9.2% to -8.7%) | -0.6% (-0.7% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 12748 | 12039 (305) | 71% | 71% | -5.3% (-6.7% to -4.0%) | 682 (251) | -9.6% (-10.3% to -8.9%) | -0.5% (-0.8% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 9338 | 8718 (318) | 62% | 62% | -5.5% (-7.1% to -4.0%) | 3570 (383) | -8.7% (-8.9% to -8.4%) | -0.7% (-1.1% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 8569 | 8053 (291) | 73% | 73% | -5.4% (-6.8% to -4.0%) | 170 (121) | -8.0% (-9.5% to -6.6%) | -0.1% (-0.5% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 9101 | 7780 (313) | 64% | 65% | -6.5% (-8.4% to -4.7%) | 3172 (417) | -3.8% (-4.2% to -3.4%) | -0.6% (-0.9% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 7521 | 7052 (311) | 63% | 63% | -4.4% (-6.1% to -2.8%) | 2954 (377) | -4.2% (-4.5% to -3.9%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 5699 | 5418 (318) | 62% | 61% | -4.7% (-6.6% to -2.9%) | 2649 (310) | -8.2% (-8.5% to -8.0%) | -0.6% (-0.8% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 4934 | 4662 (317) | 57% | 55% | +2.1% (-0.7% to +4.8%) | 4329 (345) | -3.5% (-3.6% to -3.3%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 4702 | 4474 (317) | 65% | 64% | -3.5% (-5.2% to -1.7%) | 920 (270) | -3.8% (-4.2% to -3.5%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 4702 | 4474 (317) | 65% | 64% | -3.5% (-5.2% to -1.7%) | 920 (270) | -3.8% (-4.2% to -3.5%) | +0.2% (+0.1% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 4038 | 3847 (315) | 62% | 63% | -4.6% (-6.7% to -2.6%) | 1413 (297) | -5.2% (-5.5% to -4.8%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 4038 | 3847 (315) | 62% | 63% | -4.6% (-6.7% to -2.6%) | 1413 (297) | -5.2% (-5.5% to -4.8%) | +0.4% (+0.1% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 3950 | 3744 (318) | 62% | 63% | -5.7% (-7.6% to -3.7%) | 2500 (303) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 3950 | 3744 (318) | 62% | 63% | -5.7% (-7.6% to -3.7%) | 2500 (303) | -5.8% (-6.0% to -5.7%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 4287 | 3567 (315) | 49% | 49% | +0.4% (-3.1% to +3.6%) | 3726 (394) | -0.1% (-0.4% to +0.1%) | +0.2% (+0.0% to +0.4%) | hypothesis (range includes zero) |
| edge = 0-3% | 3292 | 3169 (315) | 51% | 50% | +2.3% (-1.9% to +5.9%) | 2875 (304) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 3284 | 3162 (315) | 51% | 50% | +2.1% (-1.8% to +5.8%) | 2866 (303) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 3284 | 3162 (315) | 51% | 50% | +2.1% (-1.8% to +5.8%) | 2866 (303) | -1.8% (-1.9% to -1.6%) | +0.7% (+0.5% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 3092 | 2936 (312) | 65% | 65% | -3.8% (-5.8% to -1.8%) | 522 (221) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 3092 | 2936 (312) | 65% | 65% | -3.8% (-5.8% to -1.8%) | 522 (221) | -4.5% (-5.0% to -4.0%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 2926 | 2765 (317) | 63% | 62% | -1.9% (-4.3% to +0.6%) | 1360 (298) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 2926 | 2765 (317) | 63% | 62% | -1.9% (-4.3% to +0.6%) | 1360 (298) | -5.4% (-5.7% to -5.1%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 3493 | 2727 (303) | 53% | 54% | -3.6% (-6.7% to -0.4%) | 3031 (382) | -1.6% (-1.9% to -1.3%) | -0.3% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 2637 | 2546 (300) | 52% | 51% | +4.3% (+0.2% to +8.5%) | 2284 (288) | -1.9% (-2.1% to -1.7%) | +0.8% (+0.6% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 2489 | 2354 (290) | 67% | 68% | -7.0% (-9.2% to -4.6%) | 44 (32) | -22.6% (-24.8% to -20.6%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pr | 2489 | 2354 (290) | 67% | 68% | -7.0% (-9.2% to -4.6%) | 44 (32) | -22.6% (-24.8% to -20.6%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 2416 | 2313 (304) | 53% | 53% | +2.1% (-2.1% to +6.1%) | 2060 (307) | -2.1% (-2.3% to -1.9%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 2433 | 2295 (202) | 60% | 61% | -5.7% (-8.7% to -2.8%) | 1142 (207) | -3.5% (-3.8% to -3.1%) | -0.3% (-0.4% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 2108 | 2025 (304) | 53% | 53% | +1.8% (-2.7% to +6.3%) | 1777 (299) | -2.4% (-2.5% to -2.2%) | +0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 2044 | 1924 (291) | 69% | 68% | -4.8% (-7.3% to -2.4%) | 19 (17) | -21.1% (-24.2% to -17.5%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 2044 | 1924 (291) | 69% | 68% | -4.8% (-7.3% to -2.4%) | 19 (17) | -21.1% (-24.2% to -17.5%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| lane = likely, side = under | 1935 | 1796 (313) | 66% | 62% | -0.2% (-3.6% to +2.9%) | 1723 (323) | -6.5% (-6.7% to -6.4%) | -0.6% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1861 | 1760 (298) | 67% | 68% | -7.0% (-9.9% to -4.2%) | 120 (88) | -10.3% (-12.3% to -8.3%) | -2.4% (-3.3% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1861 | 1760 (298) | 67% | 68% | -7.0% (-9.9% to -4.2%) | 120 (88) | -10.3% (-12.3% to -8.3%) | -2.4% (-3.3% to -1.5%) | IN-SAMPLE SIGNAL: negative CLV |
| price = +101 or longer | 2338 | 1690 (309) | 45% | 46% | -1.4% (-6.0% to +3.2%) | 2084 (389) | +1.7% (+1.4% to +2.1%) | +0.1% (-0.2% to +0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| status change = yes | 1540 | 1474 (184) | 57% | 54% | +5.8% (+1.7% to +10.2%) | 1343 (174) | -2.7% (-2.9% to -2.5%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 1513 | 1413 (303) | 45% | 46% | -0.8% (-5.8% to +4.1%) | 1398 (317) | +0.1% (-0.1% to +0.4%) | +0.7% (+0.5% to +0.9%) | hypothesis (range includes zero) |
| lane = value | 1284 | 667 (246) | 43% | 48% | -5.5% (-12.7% to +1.5%) | 1107 (330) | +3.9% (+3.3% to +4.5%) | -1.6% (-2.3% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 691 | 667 (246) | 43% | 48% | -5.5% (-12.7% to +1.5%) | 636 (237) | +1.6% (+1.2% to +1.9%) | -1.1% (-1.5% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 647 | 616 (212) | 45% | 49% | -6.9% (-15.5% to +1.3%) | 582 (203) | -1.3% (-1.7% to -1.0%) | +0.4% (+0.1% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 799 | 598 (239) | 44% | 48% | -5.6% (-12.5% to +1.9%) | 718 (299) | +1.8% (+1.5% to +2.1%) | -1.0% (-1.3% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 440 | 409 (196) | 68% | 63% | +3.9% (-2.7% to +10.6%) | 389 (188) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 440 | 409 (196) | 68% | 63% | +3.9% (-2.7% to +10.6%) | 389 (188) | -5.7% (-6.0% to -5.4%) | -0.4% (-0.7% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = over | 384 | 347 (179) | 41% | 46% | -8.0% (-18.8% to +3.7%) | 365 (192) | +2.2% (+1.7% to +2.8%) | -1.9% (-2.5% to -1.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = under | 362 | 320 (166) | 47% | 50% | -2.8% (-12.7% to +7.2%) | 322 (181) | +1.7% (+0.6% to +3.2%) | -1.7% (-3.6% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 274 | 262 (166) | 60% | 57% | +6.5% (-3.0% to +15.7%) | 240 (159) | -2.1% (-2.6% to -1.6%) | -0.8% (-1.2% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 264 | 255 (166) | 62% | 68% | -11.0% (-20.9% to -1.8%) | 245 (160) | -3.5% (-4.0% to -2.9%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 339 | 255 (166) | 62% | 68% | -11.0% (-20.9% to -1.8%) | 312 (219) | -3.4% (-3.9% to -2.9%) | +0.1% (-0.3% to +0.6%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 182 | 140 (93) | 57% | 68% | -18.6% (-31.0% to -5.3%) | 171 (122) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 182 | 140 (93) | 57% | 68% | -18.6% (-31.0% to -5.3%) | 171 (122) | -3.7% (-4.2% to -3.1%) | -0.1% (-0.6% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 131 | 118 (82) | 70% | 62% | +6.2% (-6.4% to +18.4%) | 115 (79) | -5.0% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 131 | 118 (82) | 70% | 62% | +6.2% (-6.4% to +18.4%) | 115 (79) | -5.0% (-5.7% to -4.4%) | -0.3% (-0.7% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = away | 156 | 115 (73) | 68% | 67% | -1.9% (-15.9% to +12.6%) | 140 (97) | -3.2% (-3.9% to -2.4%) | +0.4% (-0.4% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 158 | 115 (73) | 68% | 67% | -1.9% (-15.9% to +12.6%) | 142 (99) | -3.1% (-3.8% to -2.4%) | +0.4% (-0.3% to +1.1%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 162 | 103 (83) | 35% | 38% | -5.3% (-26.2% to +16.5%) | 143 (115) | +3.8% (+3.0% to +4.7%) | +0.5% (-0.2% to +1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| edge = 6%+ | 488 | 72 (49) | 43% | 48% | -3.2% (-27.4% to +20.9%) | 392 (140) | +7.6% (+6.3% to +9.2%) | -2.6% (-4.6% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 57 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 2 (2) | +77.6% (2 games) | -98.0% (2 games) | hypothesis (range includes zero) |
| chance = 10-20% | 297 | 0 (0) | – | – | – (–) | 222 (82) | +7.4% (+6.2% to +8.9%) | -1.2% (-2.4% to +0.2%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 171 | 0 (0) | – | – | – (–) | 141 (69) | +6.3% (+5.4% to +7.2%) | -1.4% (-2.0% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 5 | 0 (0) | – | – | – (–) | 5 (2) | +20.7% (2 games) | -37.1% (2 games) | hypothesis |
| lane = likely, sport = nfl | 92 | 0 (0) | – | – | – (–) | 76 (53) | -5.6% (-6.1% to -5.0%) | -0.5% (-0.9% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 25 | 0 (0) | – | – | – (–) | 24 (24) | -2.2% (-3.0% to -1.4%) | +3.4% (+2.7% to +4.1%) | hypothesis |
| lane = value, side = away | 2 | 0 (0) | – | – | – (–) | 2 (2) | +2.6% (2 games) | -1.1% (2 games) | hypothesis |
| lane = value, side = yes | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 580 | 0 (0) | – | – | – (–) | 458 (87) | +6.5% (+5.7% to +7.3%) | -1.4% (-2.1% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 13 | 0 (0) | – | – | – (–) | 13 (6) | +24.9% (6 games) | -29.6% (6 games) | hypothesis |
| side = yes | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 672 | 0 (0) | – | – | – (–) | 534 (87) | +4.8% (+4.0% to +5.6%) | -1.3% (-1.9% to -0.6%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 536 | 0 (0) | – | – | – (–) | 418 (87) | +7.0% (+6.2% to +7.9%) | -1.2% (-1.9% to -0.4%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 13 | 0 (0) | – | – | – (–) | 12 (12) | +1.3% (-0.5% to +2.7%) | -1.9% (-2.4% to -1.4%) | hypothesis |
| sport = nfl, stat/market = moneyline | 50 | 0 (0) | – | – | – (–) | 43 (35) | -3.7% (-4.3% to -3.1%) | -0.4% (-0.9% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 26 | 0 (0) | – | – | – (–) | 22 (22) | -4.4% (-5.8% to -3.0%) | -1.1% (-1.8% to -0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 40 | 0 (0) | – | – | – (–) | 33 (24) | -3.4% (-5.4% to -1.7%) | -2.3% (-3.4% to -1.0%) | IN-SAMPLE SIGNAL: negative CLV |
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
| stat/market = receptions | 40 | 0 (0) | – | – | – (–) | 33 (24) | -3.4% (-5.4% to -1.7%) | -2.3% (-3.4% to -1.0%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = rush_att | 6 | 0 (0) | – | – | – (–) | 5 (5) | -2.1% (5 games) | -6.3% (5 games) | hypothesis |
| stat/market = spread | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.3% (–) | -3.6% (–) | hypothesis |
| stat/market = team_total | 9 | 0 (0) | – | – | – (–) | 9 (3) | +34.4% (3 games) | -42.2% (3 games) | hypothesis |
| stat/market = total | 3 | 0 (0) | – | – | – (–) | 3 (3) | +4.9% (3 games) | -0.6% (3 games) | hypothesis |
