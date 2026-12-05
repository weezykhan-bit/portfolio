# PM-00 Match Explained: Chelsea 3-0 Liverpool (Premier League, Sat 5 Dec 2026, Stamford Bridge)

Format: §3u PM- row, avatar presenter (§3v), tactics board, no footage. Target 30-36 s of content.
Voice: Kokoro `bm_george` (one variable, `VOICE` in gen_vo.py). Facts: FACTS.md (every line below is sourced there).

## Hook check (virality 8 points)
1. Frame 0 moving: both crests slap in as die-cut stickers (scale 2.4 -> 1) and a giant 3-0 stamp is already mid-slam; avatar is mid-wave; camera punch 1.08 -> 1.
2. Recognisable on frame 0: Chelsea + Liverpool crests, the scoreline.
3. Biggest element >= 40%: crests + 3-0 block cover the top ~55% of the frame and move from frame 1.
4. Extraordinary before 3 s: 3-0 stamp slams, then a red card flips in at ~2.2 s and the Liverpool side "loses" a dot (11 -> 10).
5. Claim on screen word by word, complete by ~1.3 s.
6. First word "Xabi" spoken at ~0.1 s (the subject).
7. Works on mute: every line captioned word by word, numbers yellow.
8. About the viewer's thing: their club's result, their match from yesterday.

## Lines (time = approximate; build.py uses the real VO times)
| # | Spoken (VO) | On screen |
|---|---|---|
| 0 hook | "Xabi Alonso just beat his old club, three nil." | Frame 0: Chelsea + Liverpool crests slap in big, 3-0 stamp slams, avatar waves. Caption "Xabi Alonso just beat his old club *3-0*." lands word by word, done by ~1.3 s. Strip: "CHELSEA 3-0 LIVERPOOL · PL · 5 DEC". Small tag under Alonso word: "LIVERPOOL PLAYER 2004-09". |
| 1 stakes | "Liverpool finished with ten men." | Crests fly to the strip corners; board fades in; red dots pop in, 11 of them; a red card flips in; one red dot shrinks away, counter "11 -> 10". Avatar points at the card. |
| 2 loop | "And it started with a ball kicked away." | Ball on the board rolls off the pitch; "?" tag; avatar shrug. |
| 3 goal 1 | "Seventeen minutes. Caicedo heads in a corner." | Board: corner flag pulses, ball arcs from the corner to a blue dot in the box (dashed arrow), then into the top goal. "17' CAICEDO" sticker + goal flash. 1-0. |
| 4 VAR | "VAR checked two Chelsea penalty shouts. Both stayed no penalty." | Two yellow rings in the Liverpool box, each with a "VAR CHECK" tag that resolves to "NO PENALTY ✓". Avatar hand up. |
| 5 card 1 | "Then Barcola is booked for kicking the ball away." | Red dot #9 glows; ball kicked off the pitch (arrow); yellow card flips in beside him: "YELLOW 1". |
| 6 card 2 | "Sixty minutes. A foul on Chavarria. Second yellow." | Red dot runs into a blue dot from behind (arrow), impact flash, second yellow flips, both yellows merge into a red: "60'". Dot removed. Counter 10 MEN. |
| 7 law | "Law twelve: two cautions in one game means a red card." | Law card: "LAW 12: 2nd CAUTION = SENDING-OFF". Avatar counts on fingers (pose 'count'). |
| 8 goals | "Against ten men, Emegha scores on eighty two. Estevao, five minutes later." | Board: shot hits the post, rebound arrow to blue dot, in: "82' EMEGHA". Then a run and shot: "87' ESTÊVÃO". Score ticker 1-0 -> 2-0 -> 3-0. |
| 9 numbers | "Shots on target: ten to two." | Counters race 0 -> 10 and 0 -> 2 side by side with crests. |
| 10 xG | "Expected goals: two point seven three, to nought point six five." | Counters 0.00 -> 2.73 / 0.65; bar chart grows. |
| 11 table | "Chelsea move up to sixth." | Table strip slides: CHELSEA arrow up to 6th. |
| 12 quote | "Iraola said: they were better than us." | Quote card with Liverpool crest; avatar nods. |
| 13 end | "First yellow. Right call? Yes or no?" | Big question card "FIRST YELLOW: RIGHT CALL?" + "YES or NO" buttons, held to the loop point. No outro on the IG/FB cut. |

Caption (not on screen): "Send this to a Liverpool fan 👀".
Neutral wording throughout: "VAR checked", "the referee showed", no "robbed/bottled/cheated", no odds.
