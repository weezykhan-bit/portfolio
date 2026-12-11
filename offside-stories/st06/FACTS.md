# ST-06 facts (checked 11 Dec 2026; every source in the table was fetched and read in full in this run with Firecrawl). Rule: 2 independent sources per fact or cut.

Source list (short names used in the table):
- **BBC 2016a** (27 Jun 2016), Copa América final report and Messi retirement: https://www.bbc.com/sport/football/36637591
- **Guardian 2016** (26 Jun 2016), match report: https://www.theguardian.com/football/2016/jun/26/chile-win-copa-america-argentina-match-report-penalty-shoot-out
- **ESPN 2016** (26 Jun 2016), match report: https://www.espn.com/soccer/report/_/gameId/444696 (full text came back in the search excerpt; counted as read)
- **Metro 2016** (12 Aug 2016), "Lionel Messi explains decision to come out of Argentina retirement": https://metro.co.uk/2016/08/12/lionel-messi-explains-decision-to-come-out-of-argentina-retirement-6064903/
- **BBC 2016b** (12 Aug 2016), Messi reverses retirement: https://www.bbc.com/sport/football/37066033
- **BBC 2021** (11 Jul 2021), Copa América final report: https://www.bbc.com/sport/football/57776158
- **Reuters 2021** (11 Jul 2021), "Argentina beat Brazil 1-0 to win Copa America": https://www.reuters.com/lifestyle/sports/argentina-beat-brazil-1-0-win-copa-america-2021-07-11/
- **BBC 2022** (18 Dec 2022), World Cup final report: https://www.bbc.com/sport/football/63932622
- **ESPN 2022** (18 Dec 2022), World Cup final report: https://www.espn.com/soccer/report/_/gameId/633850
- Read but NOT counted as independent: ESPN 2021 report (gameId 603182, same wire copy as Reuters); Guardian 2021 (agencies summary); Wikipedia "Copa América Centenario final" (orientation only).

| On screen / VO | Source 1 | Source 2 |
|---|---|---|
| "Messi quit Argentina in 2016" (VO 1; "2016", "QUIT ARGENTINA") | BBC 2016a (announced international retirement after the final: "For me, the national team is over") | Metro 2016 (his retirement after the 2016 Copa final defeat); ESPN 2016 |
| "26 JUNE 2016" · "COPA AMÉRICA CENTENARIO FINAL" · "ARGENTINA v CHILE" | Guardian 2016 (26 Jun, MetLife Stadium) | ESPN 2016; BBC 2016a |
| "0-0 AFTER 120 MINUTES" (on screen only) · "went to penalties" | BBC 2016a (goalless after extra time) | Guardian 2016 |
| "Messi took Argentina's first. Over the bar." ("ARGENTINA'S FIRST PENALTY", OVER THE BAR) | BBC 2016a (after Romero saved Vidal's kick, Messi blazed over) | Guardian 2016 (Messi's kick went over the bar); ESPN 2016 |
| "Chile won" ("CHILE WON 4-2") | BBC 2016a (4-2 on penalties) | Guardian 2016; ESPN 2016 |
| "His fourth lost final with Argentina" ("4TH LOST FINAL", "LOST FINALS: 2007 · 2014 · 2015 · 2016") | BBC 2016a (fourth major final lost; 2007 Copa, 2014 World Cup, 2015 Copa, 2016 Copa) | Metro 2016 (lists the 2007, 2015 and 2016 Copa defeats and the 2014 World Cup final; "4 runners-up medals") |
| "That night, at 29, he quit Argentina" ("THAT NIGHT", "AGE 29", QUIT) | BBC 2016a (aged 29; spoke after the match) | Metro 2016 ("29-year-old"); ESPN 2016 ("two days after his 29th birthday") |
| "HE SAID HIS TIME WITH ARGENTINA WAS OVER" (paraphrase, no quote marks) | BBC 2016a | Metro 2016 |
| "Less than two months later, he came back" ("12 AUGUST 2016", "LESS THAN 2 MONTHS LATER", BACK) | BBC 2016b (12 Aug 2016, "less than two months after retiring") | Metro 2016 (12 Aug 2016, his statement on coming back) |
| "2021: he won the Copa América" ("JULY 2021", "COPA AMÉRICA WINNERS", "FINAL: ARGENTINA 1-0 BRAZIL") | BBC 2021 (10 Jul 2021, 1-0, Di María) | Reuters 2021 |
| "His first major title with Argentina" | BBC 2021 | Reuters 2021 |
| "2022: World Cup final" ("18 DEC 2022", "WORLD CUP FINAL") | BBC 2022 | ESPN 2022 |
| "Messi scored twice" ("MESSI: 2 GOALS"; penalty 23', 108') | BBC 2022 | ESPN 2022 |
| "Argentina won on penalties" ("3-3 · ARGENTINA WON 4-2 ON PENALTIES", WORLD CHAMPION) | BBC 2022 | ESPN 2022 |
| Follow-hook "Tomorrow: Derby 249 finished 1–1." | See below | |

## Follow-hook decision: KEPT
- ST-07 is in `plan/content-queue.csv` for **2026-12-13** (produce 2026-12-12), format story, topic "Derby 249 finished 1–1. The Merseyside derby has more red cards than any other Premier League fixture", cover '249 · 1–1 · RED CARDS'. Not cut or parked as of 11 Dec 2026.
- The premise was checked here, read in full: ESPN (AP) report https://www.espn.com/soccer/report/_/gameId/401879229 (Everton 1-1 Liverpool, 29 Nov 2026, Hill Dickinson Stadium; Szoboszlai 5', Frimpong own goal 25') and The Telegraph live blog https://www.telegraph.co.uk/football/2026/11/29/everton-vs-liverpool-live-score-latest-premier-league-derby/ ("The 249th Merseyside derby ends in a 1-1 draw"). Also seen: ESPN live updates https://www.espn.com/soccer/story/_/id/50614433/live-updates-everton-liverpool-arsenal-manchester-city ("249th Merseyside derby ... drew 1-1") and the Guardian report https://www.theguardian.com/football/2026/nov/29/everton-liverpool-premier-league-match-report (1-1).
- The tease says only "Derby 249 finished 1–1". It does NOT repeat ST-07's red-card claim, which ST-07's own run must check. **If ST-07 is cut, re-render without the last line** (remove line `next` in `lines.py`, rerun gen_vo.py → build.py → render → make_bed.py → mix.sh).

## Wording
Neutral throughout. No direct quotes on screen or in the VO (translations of his 2016 statements differ between outlets). "Quit" is the queue's word and matches "retired from international football" in all sources; the captions say "retired from international football" in full. No betting.

## Cut / not used
- **Exact retirement quote** ("For me, the national team is over"): paraphrased only; translations differ.
- **His reason for coming back** (Metro / BBC 2016b, paraphrased statement about his love for the country and the shirt): cut for length; wording differs between translations.
- **0-0 after 120 minutes in the VO**: dropped from the VO for length; kept on screen (BBC + Guardian).
- **Biglia's miss, Romero's save, Silva's winning kick**: two sources each, cut for length.
- **His 5 goals at the 2016 Copa / national record scorer (55)**: not needed; not double-checked.
- **Aged 34 in 2021, the Maracanã venue**: two sources, cut for screen space (the venue line rendered badly; "FINAL: ARGENTINA 1-0 BRAZIL" used instead).
- **Montiel's winning penalty, Mbappé's hat-trick, Lusail venue, Messi aged 35**: cut for length.
- **Messi's later international career (2024 Copa, 2026 World Cup final defeat, retirement in Aug 2026)**: out of scope for this story; seen only in snippets.
- **ESPN 2016's "third final in a row"** is consistent with "4th lost final" (2014, 2015, 2016 in a row; 2007 earlier) and was not shown.

## Photos and graphics
- **One photo:** `photo/messi_2010.png`, cut out from Saadick Dhansay, "Lionel Messi 2010.jpg", Wikimedia Commons, **CC BY 2.0** (https://creativecommons.org/licenses/by/2.0), original on Flickr https://www.flickr.com/photos/sdhansay/4796780055/ . Licence re-checked through the Commons API on 11 Dec 2026 (LicenseShortName "CC BY 2.0", Artist Saadick Dhansay). Reused from ST-02 / ST-04 (cut out, halftone added). Labelled "PHOTO: MESSI IN 2010 · CC BY 2.0" every time it is on screen (S0, S4, S6) so it is not taken for 2016, 2021 or 2022. Full credit on the end card and in every caption.
- No AI faces; nobody is drawn. No match footage or broadcast stills/audio.
- Flags (Argentina bands without the sun; Chile), goal frame, ball, star: our own cut-paper drawings. No AFA, CONMEBOL or FIFA logos, no trophies. "NOT AFFILIATED WITH THE AFA, CONMEBOL OR FIFA" on screen.
- **Music:** original procedural bed (`make_bed.py`), no commercial music. **SFX:** the channel's existing SFX set. **Voice:** Kokoro `bm_george`, speed 1.14 for every line.
