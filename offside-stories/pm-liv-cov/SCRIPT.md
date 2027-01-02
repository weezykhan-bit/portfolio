# PM-LIV-COV script: Liverpool 2-1 Coventry City, post-match analysis

Vertical Reel, 1080x1920, 30 fps. Made Saturday 2 January 2027, a few hours after full time, at the owner's request.
Order of work followed: (1) facts confirmed (FACTS.md), (2) three hooks and the full script, (3) audit against the Script gate,
(4) colour script and shot list, (5) build.
Voice: Kokoro `bm_george`, speed 1.14 (owner decision, 2 Jan 2027).
Owner additions during the build (all in): Rio Ngumoha's take-ons, a Barcola stat card, Isak (heat map asked for; a touches card was
made instead, see FACTS.md section 4), man of the match, every stat explained in a plain sentence, and the real Coventry City crest.
Later the same day the owner asked for it to go out tonight at the short end (75 to 100 s), with a short section on Iraola's changes and real player photos where a licence-clean one exists. The script below is that final version: 27 lines, 249 spoken words, 98.2 s.

## 1. Three hooks

| # | Hook (line 1) | Claim word lands | Verdict |
|---|---|---|---|
| A | "Liverpool two, Coventry one. But Coventry led at half-time." | "led" at about 3 s | Rejected: opens on the result, so the stake arrives late. |
| B | "17th-placed Coventry led Liverpool at Anfield." then "Liverpool won it in stoppage time." | "led" at about 1.3 s | **Chosen.** Both clubs, the stake (17th, at Anfield) and the claim word inside 1.5 s; the payoff is on screen at frame 0. |
| C | "Liverpool needed the 91st minute to beat the team in 17th." | "needed" at about 0.6 s | Rejected: 90+1' is the first minute of added time; "91st minute" is loose, and the line hides that Coventry led. |

## 2. Script (as captioned, with measured start times)

| # | Key | Part | Starts (s) | Caption (on screen) |
|---|---|---|---|---|
| 1 | h1 | Hook | 0.00 | 17th-placed Coventry led Liverpool at Anfield. |
| 2 | h2 | Hook | 3.53 | Liverpool won it in stoppage time. |
| 3 | br | Question and bridge | 5.90 | How? Here's how it happened. |
| 4 | f2 | Torp's goal | 7.69 | Minute 42. Jay Dasilva slips a pass down the left of the box. |
| 5 | f3 | Torp's goal | 12.13 | Victor Torp shoots from a tight angle. |
| 6 | f4 | Torp's goal | 14.27 | It goes under Alisson at the near post. 1-0 Coventry. |
| 7 | sk | Stake | 18.29 | Half-time: 5th is losing at home to 17th. |
| 8 | tn | Turn | 21.60 | Here's the turn: Andoni Iraola's changes. |
| 9 | t1 | Iraola: shape and change | 24.75 | Liverpool start 4-2-3-1. At half-time, Frimpong off, Trey Nyoni on. |
| 10 | p1 | Iraola: step 1 | 30.11 | Nyoni goes into midfield. Dominik Szoboszlai moves to right-back. |
| 11 | p2 | Iraola: step 2 | 34.45 | Minute 67: left-back Kerkez off, forward Chiesa on. |
| 12 | e1 | Equaliser | 38.60 | Two minutes later, Nyoni plays it into Florian Wirtz. |
| 13 | e2 | Equaliser | 42.13 | Wirtz lays it back. Nyoni hits it first time. |
| 14 | e3 | Equaliser | 45.12 | Bottom corner. 1-1. |
| 15 | w1 | Winner | 47.09 | Then, stoppage time. A corner at the Kop end. |
| 16 | w2 | Winner | 49.92 | Szoboszlai swings it in to the near post. |
| 17 | w3 | Winner | 52.38 | Alexis Mac Allister heads it in. 90+1. 2-1. |
| 18 | n1 | Numbers | 56.83 | The numbers. 30 shots to 14. |
| 19 | n2 | Numbers | 59.17 | 10 on target: Carl Rushworth saved 8, and 2 went in. |
| 20 | r1 | Ngumoha | 63.24 | Rio Ngumoha completed 5 take-ons: beating a defender one against one. |
| 21 | r2 | Ngumoha | 68.45 | The most of any player, by Rousing the Kop's count. |
| 22 | bb | Barcola | 71.52 | Bradley Barcola created 2 chances: passes that led to a shot. |
| 23 | i1 | Isak | 75.94 | Alexander Isak had 26 touches in 67 minutes: the fewest of any Liverpool starter, per Sofascore. |
| 24 | mm | Man of the match | 83.69 | Man of the match, for This Is Anfield and GoalPost: Trey Nyoni. |
| 25 | tb | Caution and table | 87.89 | Liverpool had to come from behind again. But tonight they go from 5th to 3rd. |
| 26 | cm | Comment prompt | 92.86 | LUCK or QUALITY? Comment one word. |
| 27 | cta | Share prompt | 95.37 | Send this to a Liverpool fan. |

Spoken words: 249. Minutes, scores and ranks are spelled out for the voice.

Respellings for the synthetic voice (spoken column of `lines.py` only): Szoboszlai "Soboslye", Nyoni "Nee-oh-nee", Dasilva "Da Silva",
Mac Allister "Mac Alister", Wirtz "Virts", Iraola "Ee-ra-ola", Chiesa "Kee-ayza", Ngumoha "Engoomoha", Isak "Eesack",
Sofascore "Sofa score", GoalPost "Goal Post", 4-2-3-1 "four two three one". Torp, Alisson, Rushworth, Frimpong, Kerkez, Barcola unchanged.

Cut on the way from the first draft (33 lines, 117 s): the Rushworth first-half line, "It changes in two steps", the separate
corners line (kept as an on-screen note), the separate caution line (merged into the table line), Joe Gomez's header against the
bar and the Jacquet injury line (the injury stays as a small on-screen note).

## 3. Audit against the Script gate (adapted to the long-breakdown shape)

| Check | Result |
|---|---|
| Line 1 names both clubs and the stake | PASS. Coventry, Liverpool, 17th, at Anfield, in one 6-word line. |
| Claim word inside 1.5 s | CLOSE: "led" is spoken at about 1.7 s (the voice needs 1.3 s for "Seventeenth-placed Coventry"). "COVENTRY LED AT ANFIELD" and the 0-1 board are on screen from frame 0, so the claim is readable before it is heard. |
| Frame 0 already moves and shows something a fan recognises; biggest element 40%+ | PASS: both crests and the score board fill the upper half, mid push-in. Checked on the hook strip. |
| Payoff on screen by 1.5 s | PASS for the stake (0-1, 17TH, LED AT ANFIELD at frame 0). The board flips to 2-1 on "won it" at about 4.1 s. |
| One idea per line, 12 words or fewer | PASS with four longer lines (t1, i1, mm, tb: 11 to 15 words), each carrying an attribution or a definition that has to stay attached to its number. |
| A new visual for every line | PASS. 27 lines over 16 scenes, each line triggering at least one new element. |
| 90 to 105 spoken words | ADAPTED. Long format: 249 words, 98 s. |
| A turn at 55% to 75% | ADAPTED. "Here's the turn" comes at 22% because the structure puts it after the first half; the 90+1' winner, the second peak, lands at 56%. |
| Every fact has 2 sources; one-source quotes cut | PASS with three declared exceptions, each named on screen and in the voice: Ngumoha's 5 take-ons (Rousing the Kop), Barcola's 2 chances (same source, named on screen), Isak's 26 touches (Sofascore via Rousing the Kop). No quotes used. |
| Every stat explained in a plain sentence; terms defined in under ten words | PASS. Shots on target (8 saved, 2 went in), take-on ("beating a defender one against one"), chance created ("passes that led to a shot"), touches (fewest of any Liverpool starter). Corners 16-5 is an on-screen note that explains itself ("the winner came from one"). |
| No invented tactics; no "it looked like" | PASS. The Iraola section shows the starting shape from the line-ups and the substitutions and position changes that two or more reports state. It does not say why they worked. |
| Neutral wording; nothing on refereeing; no betting; no predictions | PASS. |
| No creator catchphrases | PASS. Bridge: "How? Here's how it happened." |
| Last lines: either-or comment prompt, then a share prompt to one fan base | PASS. |
| Captions on screen at least 0.8 s | MOSTLY. 74 of 83 pass; nine run 0.55 to 0.78 s because the next phrase starts (the shortest is "Liverpool" at 0.55 s before "won it in stoppage time"). |

## 4. Colour script (one palette per beat)

| Beat | Lines | Field | Grade tint | Mood |
|---|---|---|---|---|
| Hook | h1, h2 | Coventry sky / Liverpool red split | none; red flash on 2-1 | tension |
| Bridge | br | dark | cool | a breath |
| Torp's goal | f2 to f4 | green pitch board | cold; sky flash on 0-1 | build-up, impact |
| Stake | sk | sky | cold | Liverpool in trouble |
| Turn | tn | red | warm | impact |
| Iraola's changes | t1, p1, p2 | green pitch board | warm | working it out |
| Equaliser | e1 to e3 | green pitch board | warm; red flash on 1-1 | build-up, impact |
| Winner | w1 to w3 | dark, floodlit board | warm; red flash on 2-1 | the peak |
| Numbers | n1, n2 | dark | cool | aftermath |
| Ngumoha | r1, r2 | green | warm | lively |
| Barcola | bb | deep red | none | factual |
| Isak | i1 | dark | cold | quiet |
| Man of the match | mm | red | warm | bright |
| Caution and table | tb | cream paper | none | sober, then a lift |
| Prompt and share | cm, cta | red / sky split | none | bright |

## 5. Shot list as built (one camera move per scene; pitch boards are top-down with an ILLUSTRATION tag)

| # | Lines | Move | On screen | Sound |
|---|---|---|---|---|
| 1 | h1, h2 | push-in from frame 0, hit stop on the flip | both crests, board LIVERPOOL 0 / COVENTRY 1, 17TH, COVENTRY LED AT ANFIELD; flips to 2 / 1, LIVERPOOL WON IT, Mac Allister photo card | impact, key-press, slam, sub |
| 2 | br | pull-back | HOW?, HERE'S HOW IT HAPPENED, date and venue | whoosh, pops |
| 3 | f2 to f4 | push-in, hit stop on the goal | box diagram: DASILVA to TORP down the left of the box, Torp's run, shot arrow to the near post, zone glow, TIGHT ANGLE, UNDER ALISSON, board 0 / 1 | whoosh per arrow, chalk tick, slam |
| 4 | sk | pull-back | HALF-TIME, 5TH LIVERPOOL 0, 17TH COVENTRY 1 | pops, impact |
| 5 | tn | push-in | HERE'S THE TURN, ANDONI IRAOLA'S CHANGES | riser, slams |
| 6 | t1, p1 | pull-back | half-pitch diagram: 4-2-3-1 from the line-ups, FRIMPONG leaves, NYONI comes on and goes into midfield (zone), SZOBOSZLAI slides to right-back along an arrow | pops, whooshes |
| 7 | p2 | push-in | same board: KERKEZ off at left-back, ON: CHIESA, A FORWARD, ALSO 67': MUÑOZ ON FOR ISAK | pops, whoosh |
| 8 | e1 to e3 | push-in, hit stop on the goal | box diagram: NYONI to WIRTZ, lay-off, first-time shot to the bottom corner, board 1 / 1, Nyoni photo card | whoosh per arrow, slam |
| 9 | w1 to w3 | pull-back, hit stop on the header | corner diagram: SZOBOSZLAI at the flag (photo card), curved delivery to the near-post zone, MAC ALLISTER's run and header, board 2 / 1, Mac Allister photo card | riser, whoosh, slam, sparkle |
| 10 | n1, n2 | push-in | bars counting to 30 and 14; ten balls: 8 turn sky (SAVED · RUSHWORTH), 2 turn red (GOALS); corners note | typing, pops |
| 11 | r1, r2 | push-in | RIO NGUMOHA, 1 v 1 patch: NGUMOHA goes round a DEFENDER on a curved arrow, counter to 5 TAKE-ONS, MOST OF ANY PLAYER, source | whoosh, typing |
| 12 | bb | pull-back | BRADLEY BARCOLA, drawn shirt, 2 CHANCES CREATED, definition, source | pops |
| 13 | i1 | push-in | ALEXANDER ISAK, drawn shirt, 26 dots, 26 TOUCHES, 67 MINUTES, FEWEST OF ANY LIVERPOOL STARTER, source | typing, pops |
| 14 | mm | push-in | MAN OF THE MATCH, PER THIS IS ANFIELD + GOALPOST, Nyoni photo card, TREY NYONI | sparkle, impact |
| 15 | tb | pull-back | FROM BEHIND, AGAIN; ladder 3RD / 4TH / 5TH, LIVERPOOL climbs to 3RD, 36 PTS; COVENTRY STAY 17TH | whoosh, impact |
| 16 | cm, cta | push-in | LUCK or QUALITY?, COMMENT ONE WORD; then both crests, SEND THIS TO A LIVERPOOL FAN, source, photo and not-affiliated lines | impacts, pops; bed out |

Hit stops: four (hook flip 4.2 s, Torp 16.8 s, Nyoni 46.2 s, Mac Allister 55.4 s). The skill allows three per 30 to 36 s Reel; this is
four in 98 s.

## 6. Measured scene times

| # | First line | Seconds | Field |
|---|---|---|---|
| 1 | h1 | 0.00 to 5.78 | split |
| 2 | br | 5.78 to 7.57 | dark |
| 3 | f2 | 7.57 to 18.17 | green |
| 4 | sk | 18.17 to 21.50 | sky |
| 5 | tn | 21.50 to 24.63 | red |
| 6 | t1 | 24.63 to 34.33 | green |
| 7 | p2 | 34.33 to 38.48 | green |
| 8 | e1 | 38.48 to 46.97 | green |
| 9 | w1 | 46.97 to 56.71 | dark |
| 10 | n1 | 56.71 to 63.12 | dark |
| 11 | r1 | 63.12 to 71.40 | green |
| 12 | bb | 71.40 to 75.82 | deep |
| 13 | i1 | 75.82 to 83.57 | dark |
| 14 | mm | 83.57 to 87.77 | red |
| 15 | tb | 87.77 to 92.74 | cream |
| 16 | cm | 92.74 to 98.16 | tils |
