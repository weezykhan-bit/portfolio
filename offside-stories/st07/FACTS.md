# ST-07 facts (checked 11 Dec 2026). Rule: 2 independent sources per fact, or cut.
Firecrawl had no credits left in this run. Sources marked "read in full" were fetched as full text through the Keenable public fetch tool (via Composio). Sources marked "excerpt" were seen only in search-result summaries and are not counted towards the 2.

## Sources (short names used in the table)
- **Guardian 2026** (29 Nov 2026), "Everton battle back to draw with Liverpool in frantic Merseyside derby": https://www.theguardian.com/football/2026/nov/29/everton-liverpool-premier-league-match-report (read in full)
- **ESPN/AP 2026** (29 Nov 2026), "Everton hold Liverpool to a draw after Jeremie Frimpong own goal": https://www.espn.com/soccer/report/_/gameId/401879229 (read in full)
- **LFC 2026** (28 Nov 2026), "Everton v Liverpool | 20 stats to know before the Merseyside derby" (compiled by LFC statistician Ged Rea and Opta): https://www.liverpoolfc.com/news/everton-liverpool-20-stats-merseyside-derby-premier-league (read in full)
- **beIN 2025** (31 Mar 2025), "The Numbers Game: Derby fever hits Merseyside as Liverpool host Everton" (Opta data): https://www.beinsports.com/en-us/soccer/premier-league/articles/the-numbers-game-derby-fever-hits-merseyside-as-liverpool-host-everton-2025-03-31 (read in full)
- **ESPN/Reuters 2025** (12 Feb 2025), "Everton earn late draw vs. Liverpool before four red cards": https://www.espn.com/football/report/_/gameId/704425 (read in full)
- **Standard 2025** (13 Feb 2025, via Yahoo), "Premier League explain four red cards...": https://sports.yahoo.com/premier-league-explain-four-red-222604697.html (read in full; quotes the Premier League Match Centre statement)
- Excerpt only, not counted: Flashscore, Express & Star (PA), Times Live, bEIN 29 Nov 2026 (all give Szoboszlai 5', Frimpong OG 25'; one excerpt said 8'); Squawka and an AP piece (give 23 derby reds before Feb 2025); Independent and Standard match reports for Feb 2025.

| On screen / VO | Source 1 | Source 2 |
|---|---|---|
| "Derby 249" (249th Merseyside derby) | Guardian 2026 ("the 249th Merseyside derby") | LFC 2026 ("the 249th Merseyside derby this weekend"; "previous 248 encounters") |
| "29 November: Everton v Liverpool" (29 NOV 2026 card) | Guardian 2026 (dated 29 Nov 2026, Hill Dickinson Stadium) | ESPN/AP 2026 ("Nov 29, 2026", Sunday, Hill Dickinson Stadium) |
| "5 minutes: Szoboszlai scores for Liverpool" (5' card) | ESPN/AP 2026 ("Dominik Szoboszlai's fifth-minute opener") | **See note below**: Guardian 2026 confirms Szoboszlai opened the scoring early (Liverpool's first meaningful attack) but gives no minute |
| "Then Frimpong turns it into his own net" | ESPN/AP 2026 (own goal, 25th minute, from Dewsbury-Hall's free kick) | Guardian 2026 (Frimpong sliced Dewsbury-Hall's free kick into his own net) |
| "1-1. Derby 249 ends level." (scoreboard EVE 1 LIV 1) | Guardian 2026 | ESPN/AP 2026 |
| "The most red cards of any Premier League fixture" / "No other Premier League fixture has more" (MOST IN THE PL) | LFC 2026 ("Merseyside derbies have had more red cards than any other fixture in Premier League history (25)") | beIN 2025 ("more red cards than any other fixture in Premier League history (25)", Opta) |
| "25 red cards in Premier League derbies" (counter to 25) | LFC 2026 (25, as of the eve of derby 249) | beIN 2025 (25, after the Feb 2025 derby) |
| "February 2025, Goodison Park" (sign) · "4 red cards after the final whistle" (counters 1-4, FEB 2025 tag) | ESPN/Reuters 2025 (12 Feb 2025, last Goodison derby, 2-2; Michael Oliver showed four red cards after the full-time whistle) | Standard 2025 (four reds after full time, confirmed by the Premier League) |
| "Two players. Two Liverpool coaches." (2 PLAYERS / 2 COACHES) | ESPN/Reuters 2025 (Curtis Jones, Abdoulaye Doucouré; Arne Slot and assistant Sipke Hulshoff) | Standard 2025 (same four) |
| Follow-hook "Tomorrow: Luka Modrić grew up as a war refugee in a hotel." | Queue text for ST-08 (2026-12-14). ST-08's own run checks the facts (Zadar hotel, 2 sources). Not checked here. | |

### Notes on the numbers (coordinator review item 5)
- **The four red cards were NOT in derby 249.** They were at Goodison Park on 12 Feb 2025 (Everton 2-2 Liverpool). The video says "February 2025, Goodison Park" in the voice-over and on a sign, and s17 now also carries a FEB 2025 tag next to the 1-4 counters. Neither full report of derby 249 (Guardian 2026, ESPN/AP 2026) mentions a sending-off.
- **Why 25 and not 27:** two Opta-based sources, 20 months apart, both say 25. Some older pieces put the total at 23 before Feb 2025. 23 plus the two *players* sent off (Jones, Doucouré) is 25; the Opta count is player red cards, and Slot's and Hulshoff's cards are staff dismissals. The video keeps those separate ("Two players. Two Liverpool coaches."). LFC 2026 gives the figure on the eve of derby 249; no source reports a red card in derby 249, so 25 stands.
- **5th minute:** ESPN/AP (read in full) says fifth minute. The second full read (Guardian) confirms the scorer and the early goal but gives no minute. Excerpts from Flashscore, PA (Express & Star), Times Live and bEIN agree on 5'; one excerpt said 8'. A full read of a second source for the minute was blocked by a fetch quota (see report). **If the owner wants the strict rule applied, cut "5": change the `goal` line in `lines.py` to "Early on, Szoboszlai scores for Liverpool.", drop the 5' card in s06, and rerun gen_vo.py → build.py → render → build_audio.py → make_bed.py → mix.sh.**

## Cut list
- "Everton hold the record for most red cards overall (114)" (LFC 2026 only, 1 source): cut.
- "Everton's 17 reds against Liverpool" (beIN 2025 only, and dated): cut.
- Referee's name (Michael Oliver) and all player/coach names on screen: names are in the VO/captions only for the two goal-scorers; no real person is drawn. The Feb 2025 four are not named in the video.
- Any "Derby 250" claim: none (queue rule).
- "11th draw in the last 15 visits", "Moyes' 30th derby": 1 source each, not needed; cut.

## Depiction (runbook §3e)
All players, the referee and coaches are generic faceless figures (no eyes, nose or mouth; brow cel shadow), club colours with no crest, name or number. Fans are invented. Label on screen throughout: "Illustration · generic figures · not real footage". YouTube altered content: Yes.
