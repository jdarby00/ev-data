# Research lab report

Built 2026-12-02T11:11:13Z UTC from 14905 logged code candidates (13824 settled, 4854 with a close, 218 games with a close). 90% ranges resample whole games, because props in one game move together. A slice is flagged only with 30+ bets, 10+ games and a range that excludes zero, and even then it is an in-sample signal: a finding needs a pre-registered out-of-sample check (TEST_PLAN.md). Many slices are tested at once, so expect some flags by chance. CLV includes the market EV at flag time (the vig paid, or our edge when positive); "close move" (CLV minus that) is what the close did afterwards (descriptive, not flagged). Ranges on fewer than 10 games are not shown: a bootstrap over that few games is too narrow to trust (they stay in latest.json).

## In-sample signals

- **lane = likely**: IN-SAMPLE SIGNAL: negative CLV (settled 11336, ROI -5.0%; CLV n 2357 over 199 games, -8.8%)
- **lane = value**: IN-SAMPLE SIGNAL: positive CLV (settled 461, ROI -10.9%; CLV n 667 over 189 games, +3.7%)
- **lane = early**: IN-SAMPLE SIGNAL: negative CLV (settled 2027, ROI -0.8%; CLV n 1830 over 167 games, -1.8%)
- **sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 13824, ROI -4.6%; CLV n 4579 over 168 games, -5.1%)
- **sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 264 over 43 games, +4.6%)
- **tier = Straight**: IN-SAMPLE SIGNAL: negative CLV (settled 4805, ROI -5.7%; CLV n 2010 over 199 games, -8.5%)
- **tier = Lean**: IN-SAMPLE SIGNAL: negative CLV (settled 162, ROI +5.5%; CLV n 146 over 96 games, -2.2%)
- **tier = Value**: IN-SAMPLE SIGNAL: negative CLV (settled 2326, ROI -3.2%; CLV n 2348 over 211 games, -0.4%)
- **tier = Best bet**: IN-SAMPLE SIGNAL: negative CLV (settled 6531, ROI -4.4%; CLV n 350 over 136 games, -9.4%)
- **stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 143, ROI -13.3%; CLV n 160 over 107 games, -3.7%)
- **stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1610, ROI -2.6%; CLV n 823 over 164 games, -5.2%)
- **stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2177, ROI -8.6%; CLV n 1459 over 167 games, -5.7%)
- **stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2562, ROI -3.4%; CLV n 605 over 159 games, -3.3%)
- **stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2055, ROI -3.2%; CLV n 822 over 163 games, -4.3%)
- **stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 234, ROI +10.1%; CLV n 229 over 110 games, -5.6%)
- **stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 66, ROI +15.1%; CLV n 60 over 39 games, -5.5%)
- **stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1667, ROI -4.0%; CLV n 339 over 134 games, -4.4%)
- **stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 954, ROI -8.2%; CLV n 72 over 51 games, -9.1%)
- **stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1048, ROI -4.6%; CLV n 10 over 10 games, -16.6%)
- **stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1308, ROI -5.2%; CLV n 27 over 19 games, -20.6%)
- **side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 86, ROI -11.2%; CLV n 90 over 60 games, -3.9%)
- **side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 2876, ROI -1.2%; CLV n 2632 over 184 games, -3.4%)
- **side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 10805, ROI -5.3%; CLV n 1848 over 180 games, -7.3%)
- **side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 57, ROI -16.4%; CLV n 70 over 47 games, -3.4%)
- **side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **book = draftkings**: IN-SAMPLE SIGNAL: negative CLV (settled 12029, ROI -4.3%; CLV n 2942 over 185 games, -6.1%)
- **book = fanduel**: IN-SAMPLE SIGNAL: negative CLV (settled 1795, ROI -6.5%; CLV n 1912 over 212 games, -1.9%)
- **price = -200 or shorter**: IN-SAMPLE SIGNAL: negative CLV (settled 8366, ROI -4.8%; CLV n 899 over 191 games, -9.5%)
- **price = -129 to +100**: IN-SAMPLE SIGNAL: negative CLV (settled 1317, ROI -3.6%; CLV n 1150 over 165 games, -2.4%)
- **price = +101 or longer**: IN-SAMPLE SIGNAL: positive CLV (settled 1102, ROI -2.7%; CLV n 1280 over 210 games, +1.4%)
- **price = -199 to -130**: IN-SAMPLE SIGNAL: negative CLV (settled 3039, ROI -5.0%; CLV n 1525 over 169 games, -8.0%)
- **chance = 60-70%**: IN-SAMPLE SIGNAL: negative CLV (settled 6955, ROI -5.2%; CLV n 2270 over 192 games, -8.8%)
- **chance = 50-60%**: IN-SAMPLE SIGNAL: negative CLV (settled 1503, ROI -3.2%; CLV n 1334 over 168 games, -2.1%)
- **chance = 30-40%**: IN-SAMPLE SIGNAL: positive CLV (settled 61, ROI -2.1%; CLV n 79 over 62 games, +4.2%)
- **chance = 10-20%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 110 over 40 games, +8.4%)
- **chance = 20-30%**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 75 over 35 games, +5.3%)
- **chance = 70-80%**: IN-SAMPLE SIGNAL: negative CLV (settled 4331, ROI -4.7%; CLV n 88 over 61 games, -7.4%)
- **edge = under 0%**: IN-SAMPLE SIGNAL: negative CLV (settled 11325, ROI -5.0%; CLV n 2346 over 199 games, -8.8%)
- **edge = 3-6%**: IN-SAMPLE SIGNAL: positive CLV (settled 409, ROI -11.4%; CLV n 466 over 174 games, +1.7%)
- **edge = 0-3%**: IN-SAMPLE SIGNAL: negative CLV (settled 2035, ROI -0.6%; CLV n 1838 over 167 games, -1.8%)
- **edge = 6%+**: IN-SAMPLE SIGNAL: positive CLV (settled 55, ROI -4.5%; CLV n 204 over 78 games, +8.2%)
- **flagged = under 2h before**: IN-SAMPLE SIGNAL: negative CLV (settled 1719, ROI -6.4%; CLV n 911 over 149 games, -3.4%)
- **flagged = 6h+ before**: IN-SAMPLE SIGNAL: negative CLV (settled 7841, ROI -3.8%; CLV n 2092 over 179 games, -5.3%)
- **flagged = 2-6h before**: IN-SAMPLE SIGNAL: negative CLV (settled 4264, ROI -5.2%; CLV n 1851 over 207 games, -4.1%)
- **minutes moved = no**: IN-SAMPLE SIGNAL: negative CLV (settled 4527, ROI -7.1%; CLV n 1862 over 216 games, -3.7%)
- **minutes moved = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 9297, ROI -3.4%; CLV n 2992 over 168 games, -4.9%)
- **status change = no**: IN-SAMPLE SIGNAL: negative CLV (settled 12795, ROI -5.3%; CLV n 3934 over 218 games, -4.9%)
- **status change = yes**: IN-SAMPLE SIGNAL: negative CLV (settled 1029, ROI +4.9%; CLV n 920 over 98 games, -2.5%)
- **lane = value, sport = nba**: IN-SAMPLE SIGNAL: positive CLV (settled 461, ROI -10.9%; CLV n 438 over 144 games, +1.5%)
- **lane = early, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 2027, ROI -0.8%; CLV n 1830 over 167 games, -1.8%)
- **lane = likely, sport = nba**: IN-SAMPLE SIGNAL: negative CLV (settled 11336, ROI -5.0%; CLV n 2311 over 168 games, -8.9%)
- **lane = value, sport = nfl**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 224 over 43 games, +6.5%)
- **lane = likely, sport = nfl**: IN-SAMPLE SIGNAL: negative CLV (settled 0, ROI +0.0%; CLV n 40 over 25 games, -5.9%)
- **lane = likely, side = home**: IN-SAMPLE SIGNAL: negative CLV (settled 86, ROI -11.2%; CLV n 90 over 60 games, -3.9%)
- **lane = value, side = under**: IN-SAMPLE SIGNAL: positive CLV (settled 214, ROI -14.3%; CLV n 201 over 105 games, +1.9%)
- **lane = value, side = over**: IN-SAMPLE SIGNAL: positive CLV (settled 247, ROI -8.0%; CLV n 252 over 119 games, +2.4%)
- **lane = early, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1601, ROI +0.8%; CLV n 1424 over 162 games, -1.9%)
- **lane = early, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 426, ROI -6.5%; CLV n 406 over 125 games, -1.5%)
- **lane = likely, side = under**: IN-SAMPLE SIGNAL: negative CLV (settled 1061, ROI -1.5%; CLV n 1007 over 178 games, -6.6%)
- **lane = likely, side = away**: IN-SAMPLE SIGNAL: negative CLV (settled 57, ROI -16.4%; CLV n 70 over 47 games, -3.4%)
- **lane = likely, side = over**: IN-SAMPLE SIGNAL: negative CLV (settled 10132, ROI -5.2%; CLV n 1190 over 166 games, -11.3%)
- **lane = value, side = yes**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **sport = nba, stat/market = ast**: IN-SAMPLE SIGNAL: negative CLV (settled 1610, ROI -2.6%; CLV n 823 over 164 games, -5.2%)
- **sport = nba, stat/market = tpm**: IN-SAMPLE SIGNAL: negative CLV (settled 2177, ROI -8.6%; CLV n 1459 over 167 games, -5.7%)
- **sport = nba, stat/market = pts**: IN-SAMPLE SIGNAL: negative CLV (settled 2562, ROI -3.4%; CLV n 605 over 159 games, -3.3%)
- **sport = nba, stat/market = reb**: IN-SAMPLE SIGNAL: negative CLV (settled 2055, ROI -3.2%; CLV n 822 over 163 games, -4.3%)
- **sport = nba, stat/market = stl**: IN-SAMPLE SIGNAL: negative CLV (settled 234, ROI +10.1%; CLV n 229 over 110 games, -5.6%)
- **sport = nba, stat/market = moneyline**: IN-SAMPLE SIGNAL: negative CLV (settled 143, ROI -13.3%; CLV n 133 over 84 games, -3.7%)
- **sport = nba, stat/market = blk**: IN-SAMPLE SIGNAL: negative CLV (settled 66, ROI +15.1%; CLV n 60 over 39 games, -5.5%)
- **sport = nba, stat/market = pra**: IN-SAMPLE SIGNAL: negative CLV (settled 1667, ROI -4.0%; CLV n 339 over 134 games, -4.4%)
- **sport = nba, stat/market = ra**: IN-SAMPLE SIGNAL: negative CLV (settled 954, ROI -8.2%; CLV n 72 over 51 games, -9.1%)
- **sport = nfl, stat/market = anytime_td**: IN-SAMPLE SIGNAL: positive CLV (settled 0, ROI +0.0%; CLV n 214 over 43 games, +6.8%)
- **sport = nba, stat/market = pa**: IN-SAMPLE SIGNAL: negative ROI (settled 1048, ROI -4.6%; CLV n 10 over 10 games, -16.6%)
- **sport = nba, stat/market = pr**: IN-SAMPLE SIGNAL: negative ROI (settled 1308, ROI -5.2%; CLV n 27 over 19 games, -20.6%)

## Every slice

| Slice | Logged | Settled (games) | Win rate | Chance given | ROI (90%) | CLV n (games) | CLV (90%) | Close move (90%) | Read |
|---|---|---|---|---|---|---|---|---|---|
| all | 14905 | 13824 (178) | 64% | 64% | -4.6% (-6.0% to -3.2%) | 4854 (218) | -4.5% (-4.7% to -4.2%) | -0.2% (-0.4% to -0.1%) |  |
| sport = nba | 14510 | 13824 (178) | 64% | 64% | -4.6% (-6.0% to -3.2%) | 4579 (168) | -5.1% (-5.3% to -4.8%) | -0.1% (-0.3% to -0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| status change = no | 13840 | 12795 (177) | 65% | 65% | -5.3% (-6.9% to -3.7%) | 3934 (218) | -4.9% (-5.3% to -4.5%) | -0.2% (-0.4% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| book = draftkings | 12664 | 12029 (178) | 66% | 66% | -4.3% (-5.9% to -2.7%) | 2942 (185) | -6.1% (-6.5% to -5.8%) | -0.1% (-0.3% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely | 11998 | 11336 (178) | 68% | 67% | -5.0% (-6.6% to -3.4%) | 2357 (199) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = nba | 11938 | 11336 (178) | 68% | 67% | -5.0% (-6.6% to -3.4%) | 2311 (168) | -8.9% (-9.2% to -8.6%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = under 0% | 11987 | 11325 (178) | 68% | 67% | -5.0% (-6.6% to -3.5%) | 2346 (199) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| side = over | 11374 | 10805 (177) | 67% | 66% | -5.3% (-7.2% to -3.5%) | 1848 (180) | -7.3% (-7.8% to -6.8%) | -0.5% (-0.8% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = over | 10666 | 10132 (171) | 68% | 68% | -5.2% (-7.1% to -3.5%) | 1190 (166) | -11.3% (-11.7% to -10.9%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = yes | 9691 | 9297 (178) | 65% | 64% | -3.4% (-5.1% to -1.6%) | 2992 (168) | -4.9% (-5.2% to -4.7%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -200 or shorter | 8889 | 8366 (174) | 70% | 69% | -4.8% (-6.5% to -3.0%) | 899 (191) | -9.5% (-9.9% to -9.1%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 6h+ before | 8581 | 7841 (154) | 66% | 65% | -3.8% (-5.6% to -2.1%) | 2092 (179) | -5.3% (-5.7% to -4.8%) | -0.2% (-0.4% to +0.0%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 60-70% | 7359 | 6955 (178) | 64% | 64% | -5.2% (-7.1% to -3.4%) | 2270 (192) | -8.8% (-9.1% to -8.5%) | -0.7% (-0.9% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Best bet | 6886 | 6531 (165) | 72% | 71% | -4.4% (-6.2% to -2.6%) | 350 (136) | -9.4% (-10.1% to -8.7%) | -0.7% (-1.1% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Straight | 5115 | 4805 (178) | 62% | 62% | -5.7% (-7.8% to -3.6%) | 2010 (199) | -8.5% (-8.9% to -8.1%) | -0.7% (-0.8% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| minutes moved = no | 5214 | 4527 (175) | 63% | 65% | -7.1% (-9.5% to -4.5%) | 1862 (216) | -3.7% (-4.2% to -3.1%) | -0.5% (-0.8% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 70-80% | 4585 | 4331 (151) | 74% | 73% | -4.7% (-6.4% to -2.9%) | 88 (61) | -7.4% (-9.1% to -6.0%) | -0.1% (-0.7% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = 2-6h before | 4535 | 4264 (177) | 62% | 63% | -5.2% (-7.6% to -2.9%) | 1851 (207) | -4.1% (-4.4% to -3.7%) | -0.1% (-0.4% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -199 to -130 | 3180 | 3039 (178) | 62% | 61% | -5.0% (-7.2% to -2.8%) | 1525 (169) | -8.0% (-8.4% to -7.7%) | -0.6% (-0.9% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| side = under | 3032 | 2876 (177) | 55% | 55% | -1.2% (-4.8% to +2.5%) | 2632 (184) | -3.4% (-3.7% to -3.1%) | -0.0% (-0.2% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pts | 2676 | 2562 (177) | 64% | 64% | -3.4% (-5.9% to -1.0%) | 605 (159) | -3.3% (-3.7% to -2.9%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pts | 2676 | 2562 (177) | 64% | 64% | -3.4% (-5.9% to -1.0%) | 605 (159) | -3.3% (-3.7% to -2.9%) | +0.2% (+0.0% to +0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| tier = Value | 2738 | 2326 (177) | 47% | 49% | -3.2% (-7.5% to +1.1%) | 2348 (211) | -0.4% (-0.7% to -0.1%) | +0.1% (-0.1% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = tpm | 2285 | 2177 (178) | 60% | 62% | -8.6% (-11.1% to -6.1%) | 1459 (167) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = tpm | 2285 | 2177 (178) | 60% | 62% | -8.6% (-11.1% to -6.1%) | 1459 (167) | -5.7% (-5.9% to -5.5%) | -0.3% (-0.5% to -0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = reb | 2133 | 2055 (175) | 62% | 61% | -3.2% (-6.3% to -0.3%) | 822 (163) | -4.3% (-4.8% to -3.9%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = reb | 2133 | 2055 (175) | 62% | 61% | -3.2% (-6.3% to -0.3%) | 822 (163) | -4.3% (-4.8% to -3.9%) | +0.2% (-0.2% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 0-3% | 2101 | 2035 (177) | 50% | 50% | -0.6% (-5.5% to +4.7%) | 1838 (167) | -1.8% (-2.1% to -1.6%) | +0.5% (+0.4% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early | 2093 | 2027 (177) | 49% | 50% | -0.8% (-6.0% to +4.5%) | 1830 (167) | -1.8% (-2.1% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, sport = nba | 2093 | 2027 (177) | 49% | 50% | -0.8% (-6.0% to +4.5%) | 1830 (167) | -1.8% (-2.1% to -1.6%) | +0.6% (+0.4% to +0.8%) | IN-SAMPLE SIGNAL: negative CLV |
| book = fanduel | 2241 | 1795 (178) | 51% | 53% | -6.5% (-10.7% to -2.5%) | 1912 (212) | -1.9% (-2.3% to -1.5%) | -0.3% (-0.5% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| flagged = under 2h before | 1789 | 1719 (147) | 59% | 61% | -6.4% (-9.8% to -2.9%) | 911 (149) | -3.4% (-3.8% to -3.0%) | -0.4% (-0.5% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pra | 1752 | 1667 (172) | 65% | 65% | -4.0% (-6.7% to -1.2%) | 339 (134) | -4.4% (-5.0% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = pra | 1752 | 1667 (172) | 65% | 65% | -4.0% (-6.7% to -1.2%) | 339 (134) | -4.4% (-5.0% to -3.9%) | +0.3% (+0.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ast | 1700 | 1610 (177) | 62% | 61% | -2.6% (-6.0% to +0.9%) | 823 (164) | -5.2% (-5.6% to -4.8%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ast | 1700 | 1610 (177) | 62% | 61% | -2.6% (-6.0% to +0.9%) | 823 (164) | -5.2% (-5.6% to -4.8%) | -0.4% (-0.7% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = early, side = under | 1654 | 1601 (172) | 50% | 51% | +0.8% (-5.0% to +6.3%) | 1424 (162) | -1.9% (-2.2% to -1.7%) | +0.6% (+0.4% to +0.9%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 50-60% | 1560 | 1503 (172) | 50% | 53% | -3.2% (-8.6% to +2.2%) | 1334 (168) | -2.1% (-2.3% to -1.8%) | -0.1% (-0.3% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| price = -129 to +100 | 1365 | 1317 (172) | 50% | 53% | -3.6% (-9.1% to +2.2%) | 1150 (165) | -2.4% (-2.6% to -2.1%) | -0.0% (-0.2% to +0.2%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pr | 1377 | 1308 (150) | 68% | 68% | -5.2% (-8.2% to -2.2%) | 27 (19) | -20.6% (-22.3% to -18.7%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pr | 1377 | 1308 (150) | 68% | 68% | -5.2% (-8.2% to -2.2%) | 27 (19) | -20.6% (-22.3% to -18.7%) | -2.9% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| price = +101 or longer | 1471 | 1102 (176) | 44% | 46% | -2.7% (-8.3% to +2.9%) | 1280 (210) | +1.4% (+1.0% to +1.9%) | +0.2% (-0.1% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = under | 1149 | 1061 (177) | 65% | 62% | -1.5% (-6.0% to +3.1%) | 1007 (178) | -6.6% (-6.9% to -6.4%) | -0.8% (-1.0% to -0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = pa | 1105 | 1048 (151) | 69% | 69% | -4.6% (-8.0% to -1.4%) | 10 (10) | -16.6% (-20.4% to -12.1%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| stat/market = pa | 1105 | 1048 (151) | 69% | 69% | -4.6% (-8.0% to -1.4%) | 10 (10) | -16.6% (-20.4% to -12.1%) | -4.4% (2 games) | IN-SAMPLE SIGNAL: negative ROI |
| status change = yes | 1065 | 1029 (106) | 56% | 53% | +4.9% (-0.4% to +10.1%) | 920 (98) | -2.5% (-2.8% to -2.2%) | -0.2% (-0.5% to +0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = ra | 1003 | 954 (158) | 66% | 68% | -8.2% (-12.5% to -4.0%) | 72 (51) | -9.1% (-11.5% to -6.6%) | -2.5% (-3.7% to -1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = ra | 1003 | 954 (158) | 66% | 68% | -8.2% (-12.5% to -4.0%) | 72 (51) | -9.1% (-11.5% to -6.6%) | -2.5% (-3.7% to -1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 40-50% | 976 | 924 (174) | 44% | 46% | -1.8% (-7.4% to +4.3%) | 895 (175) | -0.1% (-0.4% to +0.2%) | +0.4% (+0.1% to +0.7%) | hypothesis (range includes zero) |
| lane = value | 814 | 461 (152) | 41% | 48% | -10.9% (-19.4% to -2.1%) | 667 (189) | +3.7% (+2.8% to +4.7%) | -1.3% (-1.7% to -0.7%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nba | 479 | 461 (152) | 41% | 48% | -10.9% (-19.4% to -2.1%) | 438 (144) | +1.5% (+1.0% to +1.9%) | -1.4% (-1.8% to -1.0%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = early, side = over | 439 | 426 (128) | 46% | 49% | -6.5% (-17.1% to +4.1%) | 406 (125) | -1.5% (-1.8% to -1.0%) | +0.4% (+0.0% to +0.7%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 3-6% | 533 | 409 (147) | 41% | 48% | -11.4% (-20.1% to -2.4%) | 466 (174) | +1.7% (+1.2% to +2.1%) | -1.2% (-1.6% to -0.8%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, side = over | 269 | 247 (115) | 40% | 46% | -8.0% (-21.4% to +5.8%) | 252 (119) | +2.4% (+1.7% to +3.1%) | -1.7% (-2.3% to -1.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nba, stat/market = stl | 252 | 234 (114) | 72% | 63% | +10.1% (+1.7% to +18.6%) | 229 (110) | -5.6% (-6.0% to -5.3%) | -0.5% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = stl | 252 | 234 (114) | 72% | 63% | +10.1% (+1.7% to +18.6%) | 229 (110) | -5.6% (-6.0% to -5.3%) | -0.5% (-0.8% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = value, side = under | 229 | 214 (104) | 41% | 50% | -14.3% (-26.8% to -1.4%) | 201 (105) | +1.9% (+0.3% to +4.4%) | -1.0% (-1.7% to -0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| tier = Lean | 166 | 162 (103) | 59% | 57% | +5.5% (-6.2% to +17.5%) | 146 (96) | -2.2% (-2.9% to -1.5%) | -0.7% (-1.2% to -0.1%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = moneyline | 149 | 143 (90) | 60% | 68% | -13.3% (-26.3% to -0.9%) | 133 (84) | -3.7% (-4.5% to -2.9%) | -0.3% (-1.1% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = moneyline | 183 | 143 (90) | 60% | 68% | -13.3% (-26.3% to -0.9%) | 160 (107) | -3.7% (-4.3% to -3.0%) | -0.2% (-0.8% to +0.5%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, side = home | 101 | 86 (55) | 62% | 68% | -11.2% (-27.8% to +4.6%) | 90 (60) | -3.9% (-4.6% to -3.1%) | -0.4% (-1.2% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| side = home | 101 | 86 (55) | 62% | 68% | -11.2% (-27.8% to +4.6%) | 90 (60) | -3.9% (-4.6% to -3.1%) | -0.4% (-1.2% to +0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| sport = nba, stat/market = blk | 78 | 66 (42) | 76% | 62% | +15.1% (-0.3% to +28.9%) | 60 (39) | -5.5% (-6.1% to -4.8%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| stat/market = blk | 78 | 66 (42) | 76% | 62% | +15.1% (-0.3% to +28.9%) | 60 (39) | -5.5% (-6.1% to -4.8%) | -0.9% (-1.4% to -0.4%) | IN-SAMPLE SIGNAL: negative CLV |
| chance = 30-40% | 92 | 61 (47) | 36% | 38% | -2.1% (-30.8% to +28.4%) | 79 (62) | +4.2% (+3.0% to +5.6%) | +1.1% (-0.1% to +2.4%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = likely, side = away | 82 | 57 (35) | 58% | 68% | -16.4% (-37.1% to +5.0%) | 70 (47) | -3.4% (-4.5% to -2.4%) | +0.1% (-0.9% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| side = away | 82 | 57 (35) | 58% | 68% | -16.4% (-37.1% to +5.0%) | 70 (47) | -3.4% (-4.5% to -2.4%) | +0.1% (-0.9% to +1.2%) | IN-SAMPLE SIGNAL: negative CLV |
| edge = 6%+ | 284 | 55 (35) | 42% | 48% | -4.5% (-33.0% to +25.6%) | 204 (78) | +8.2% (+5.9% to +11.2%) | -1.4% (-2.7% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 80-90% | 56 | 50 (10) | 80% | 81% | -7.3% (-17.7% to +3.7%) | 1 (1) | +162.8% (–) | +4.8% (–) | hypothesis (range includes zero) |
| chance = 10-20% | 172 | 0 (0) | – | – | – (–) | 110 (40) | +8.4% (+6.3% to +11.0%) | +0.1% (-1.9% to +2.7%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 20-30% | 103 | 0 (0) | – | – | – (–) | 75 (35) | +5.3% (+4.3% to +6.2%) | -1.9% (-2.5% to -1.3%) | IN-SAMPLE SIGNAL: positive CLV |
| chance = 90-100% | 2 | 0 (0) | – | – | – (–) | 2 (1) | +60.7% (–) | +1.2% (–) | hypothesis |
| lane = likely, sport = nfl | 53 | 0 (0) | – | – | – (–) | 40 (25) | -5.9% (-6.6% to -5.2%) | -1.0% (-1.6% to -0.3%) | IN-SAMPLE SIGNAL: negative CLV |
| lane = likely, sport = soccer | 7 | 0 (0) | – | – | – (–) | 6 (6) | -2.0% (6 games) | +4.1% (6 games) | hypothesis |
| lane = value, side = yes | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = nfl | 330 | 0 (0) | – | – | – (–) | 224 (43) | +6.5% (+5.3% to +8.0%) | -1.1% (-2.3% to +0.3%) | IN-SAMPLE SIGNAL: positive CLV |
| lane = value, sport = soccer | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| side = yes | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl | 383 | 0 (0) | – | – | – (–) | 264 (43) | +4.6% (+3.5% to +6.0%) | -1.1% (-2.1% to +0.1%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| sport = nfl, stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| sport = nfl, stat/market = moneyline | 27 | 0 (0) | – | – | – (–) | 21 (17) | -3.8% (-4.6% to -3.0%) | -0.5% (-1.3% to +0.2%) | hypothesis |
| sport = nfl, stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| sport = nfl, stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| sport = nfl, stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| sport = nfl, stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| sport = soccer | 12 | 0 (0) | – | – | – (–) | 11 (7) | +29.3% (7 games) | +3.0% (7 games) | hypothesis |
| sport = soccer, stat/market = moneyline | 7 | 0 (0) | – | – | – (–) | 6 (6) | -2.0% (6 games) | +4.1% (6 games) | hypothesis |
| sport = soccer, stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
| stat/market = anytime_td | 316 | 0 (0) | – | – | – (–) | 214 (43) | +6.8% (+5.6% to +8.3%) | -0.9% (-2.2% to +0.5%) | IN-SAMPLE SIGNAL: positive CLV |
| stat/market = ints | 3 | 0 (0) | – | – | – (–) | 2 (2) | +2.4% (2 games) | -1.2% (2 games) | hypothesis |
| stat/market = pass_cmp | 1 | 0 (0) | – | – | – (–) | 1 (1) | +0.6% (–) | -5.8% (–) | hypothesis |
| stat/market = pass_tds | 14 | 0 (0) | – | – | – (–) | 10 (10) | -6.7% (-7.3% to -6.2%) | -0.0% (-0.5% to +0.4%) | hypothesis |
| stat/market = receptions | 17 | 0 (0) | – | – | – (–) | 12 (10) | -7.0% (-8.7% to -5.2%) | -2.9% (-4.3% to -1.5%) | hypothesis |
| stat/market = rush_att | 5 | 0 (0) | – | – | – (–) | 4 (4) | -3.0% (4 games) | -7.4% (4 games) | hypothesis |
| stat/market = team_total | 5 | 0 (0) | – | – | – (–) | 5 (2) | +67.0% (2 games) | +1.7% (2 games) | hypothesis |
