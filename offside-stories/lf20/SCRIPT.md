# LF-20 script: Man City v Tottenham, four stories behind the fixture

Made 2 Jan 2027, for posting the same day (the day before Man City v Tottenham, Premier League, Sunday 3 Jan 2027).
Order of work followed: (1) facts checked (FACTS.md), (2) hooks and script, (3) audit, (4) colour script and shot list, (5) build.
The spoken text lives in `lines.py` (spoken column has respellings for the synthetic voice). 649 spoken words, 47 lines.

## 1. Three hooks

| # | Hook (first 10 s) | Why / why not |
|---|---|---|
| A (chosen) | "Tottenham are 3-0 up at half-time. Man City are down to 10 men. And City win." then "15 years later, City score in stoppage time to knock Spurs out of Europe. Then the goal is ruled out." | Both clubs and the stake in the first sentence; two payoffs inside 13 s, one for each fan base, so neither side clicks away feeling it is a hit piece. Matches the thumbnail (3-0 UP. LOST.). |
| B | "Man City scored the goal that knocked Tottenham out of the Champions League. Then it was taken away." | Strongest single image, but it needs 2019 context before it lands, and it opens on a refereeing moment, which invites the argument we want to stay out of. Used as the second beat of A instead. |
| C | "£100 million. That is what Man City reportedly offered Tottenham for Harry Kane. Spurs said no." | A number hook, good for search, but it is a boardroom story: no picture in it. Kept as chapter 3. |

## 2. Script (as captioned; chapter cards in capitals)

**COLD OPEN**
1. Tottenham are 3-0 up at half-time. Man City are down to 10 men. And City win.
2. 15 years later, City score in stoppage time to knock Spurs out of Europe. Then the goal is ruled out.
3. Man City against Tottenham. Four stories behind the fixture. *(title card)*
4. They meet again this Sunday. So here's what came before.

**STORY 1 · 2004 · THE COMEBACK**
5. Story one. The night a manager asked for the job centre. *(tease)*
6. The 4th of February, 2004. An FA Cup replay at White Hart Lane.
7. King scores after 2 minutes. Keane gets a second. Ziege adds a free kick. 3-0 Spurs at the break.
8. And it gets worse for City. Their top scorer, Anelka, has already gone off injured.
9. Then, on the half-time whistle, Joey Barton is sent off. The reported reason: a second yellow card, for dissent.
10. So City are 3-0 down, with 10 men, away from home.
11. Their manager, Kevin Keegan, turns to his coach and asks: "Where's the nearest job centre?"
12. Then the second half starts. Distin pulls one back. 3-1.
13. Bosvelt. 3-2.
14. Wright-Phillips, on 80 minutes. 3-3.
15. And in stoppage time, Jon Macken, the man who replaced Anelka, heads in the winner.
16. 4-3 to City. With 10 men.

**STORY 2 · 2019 · THE SCREEN**
17. Story two. 15 years on, the drama goes the other way. And a video screen decides it. *(tease)*
18. The 17th of April, 2019. Champions League quarter-final, second leg, at the Etihad.
19. Spurs lead 1-0 from the first game. City are chasing four trophies.
20. Sterling scores after 4 minutes. Son scores twice. Then Bernardo Silva. Four goals in the first 11 minutes.
21. Sterling again on 21. Aguero on 59. City lead 4-2 on the night, and 4-3 overall.
22. Then a Spurs corner goes in off Fernando Llorente. The referee checks the screen for handball. And gives the goal.
23. 4-3 on the night. 4-4 on aggregate. And Spurs are ahead on away goals.
24. Stoppage time. Sterling scores. City's fans celebrate. They think they're through.
25. But the video assistant checks the build-up. Aguero is ruled offside. No goal.
26. City win the match, 4-3. Tottenham go through, to their first Champions League semi-final.

**STORY 3 · 2021 · THE NO**
27. Story three. The transfer that never happened. *(tease)*
28. Summer 2021. Harry Kane, England's captain, wants to leave Tottenham.
29. Man City want him. In June, they make an offer reported at £100 million.
30. Tottenham's chairman, Daniel Levy, says no. Reports say Spurs would not even negotiate.
31. In August, City spend a British record £100 million anyway. On Jack Grealish.
32. And on the 25th of August, Kane posts this: "I will be staying at Tottenham this summer."
33. Here's the twist. Two years later, he does leave. Not for Manchester. For Munich.
34. Bayern pay a reported 100 million euros up front. And Kane goes as Tottenham's all-time top scorer, with 280 goals.

**STORY 4 · 2017 · THE YES**
35. Story four. The one who did make the move. *(tease)*
36. July 2017. Kyle Walker, Tottenham's right-back, signs for Man City on a five-year deal.
37. The fee is reported at around £50 million.
38. Reports at the time call it a world record for a defender, or level with it. And the most ever paid for an English player.
39. Walker had joined Spurs from Sheffield United in 2009.
40. Why leave? His words: Pep Guardiola "can help me take my game to a new level."
41. So one England star made the move from Spurs to City. Four years later, the other one didn't.

**CLOSE**
42. So that's the fixture. A comeback with 10 men.
43. A goal that was given, and a goal that was taken away.
44. A £100 million no. And a £50 million yes.
45. Man City against Tottenham. Premier League. This Sunday, the 3rd of January.
46. Which of the four is the biggest story? Tell me in the comments.
47. And subscribe to Offside Stories for the next one.

Respellings for the voice (spoken column only): Ziege "Zeeguh", Anelka "Annelka", Distin "Distan", Aguero "Agwairo",
Llorente "Yorentay", Levy "Leevy", Grealish "Greelish", Bayern "Byern", Guardiola "Gwardeeola", "F.A. Cup"; scores, dates and money spelled out.

## 3. Script audit (the Reel gate, adapted to a 4-5 minute video)

| Check | Result |
|---|---|
| Line 1 names both clubs and the stake; the claim ("3-0 up") is spoken inside 1.5 s | PASS. "Tottenham are three nil up" is the first four words. |
| Hook inside the first 10 s, both clubs named | PASS. Line 1 ends at about 6 s; the second payoff ends at about 13 s; the title card is at about 13-17 s. |
| Frame 0 already moves and shows something a fan recognises | PASS by design: both crests and the 3-0 scoreboard are landing on frame 0 (shot 1). |
| One idea per sentence, short sentences, conversational, present tense for the action | PASS. Longest sentence is 21 words (line 38); it is split on screen into three captions. |
| A one-line tease before each chapter, and an on-screen chapter card | PASS: lines 5, 17, 27, 35. |
| A turn in every chapter ("it gets worse", "the other way", "here's the twist", "the one who did") | PASS. The whole-video turn is line 33 (about 71% through). |
| Every fact has 2 independent sources; single-source quotes cut | PASS, see FACTS.md. Cut for one source or disagreement: the second £127m City offer, the £150m/£160m asking price, Guardiola's "it's finished" quote, the minute of Sterling's disallowed goal (93 or 94), Walker's exact fee split, Bosvelt's minute. |
| Fees are "reported"; "sent off" with the reported reason; neutral on VAR | PASS. The VAR lines say what was checked and what was decided, with no view on whether it was right. "Ruled offside", "gives the goal". |
| Never "robbed" / "cheat"; no betting; nothing predictive about Sunday | PASS. Sunday is named as a fixture (clubs, competition, date) and nothing else. |
| Balance between fan bases | PASS. City win story 1 and sign Walker; Spurs go through in story 2 and keep Kane in story 3. |
| Last lines: a question for the comments, then subscribe | PASS: lines 46-47. |
| Length | 649 spoken words, 47 lines. Estimated 4:35 at am_michael 1.06 (target 4:00-5:00). One word under the 650-780 band: left as is, because the running time is in the middle of the target. |
| Risk notes | "They think they're through" (line 24) describes the celebration reported by the Guardian and ESPN. "wants to leave" (line 28) is as reported by the Guardian, Sky and the BBC ("had asked to leave"). "England star" (line 41) is our phrase: both were England internationals at the time (BBC). |

## 4. Colour script (one palette per beat; grade layer changes with it)

| Beat | Time (approx) | Background field | Grade tint | Accent | Music |
|---|---|---|---|---|---|
| Cold open | 0:00-0:21 | split: Spurs navy left, City sky right | neutral, strong vignette | yellow | full kit, fast |
| 1 set-up (Spurs 3-0) | 0:21-0:54 | Spurs navy with white paper | cool blue, calm | yellow | sparse: kick + bass |
| 1 crisis (Anelka, Barton, Keegan) | to 1:02 | navy darkening | red wash on the card | red | drop to pad |
| 1 comeback | to 1:22 | sky blue rising from the bottom | warm, brighter | green on 4-3 | build, snare in |
| 2 set-up + goals | 1:22-1:55 | City sky with white paper | warm gold (European night) | yellow | busy hats |
| 2 the screen (VAR) | to 2:25 | near-black with a monitor blue glow | cold cyan, desaturated | cyan, then red for NO GOAL | tension: pad + tick, drop on the decision |
| 3 the no (Kane) | 2:25-3:20 | Spurs navy left / cream cheque paper | green-grey "money" tint | red stamp | half-time feel |
| 3 twist (Munich) | in 3 | Bayern red field | warm red | white | lift |
| 4 the yes (Walker) | 3:20-4:05 | navy wiping to sky blue | clean, bright | green stamp | light, major |
| Close | 4:05-4:38 | split navy / sky again | neutral | yellow | full, then out for the last line |

## 5. Shot list (16:9, 1920x1080; one camera move per shot; three layers: colour field 0.3x, paper/mid 1x, stickers 1.6x)

| # | Lines | Size / move | What is on screen |
|---|---|---|---|
| 1 | 1 | hook, wide, fast push-in | both crests, scoreboard TOTTENHAM 3-0 MAN CITY + HALF-TIME on frame 0; "10 MEN" slams; City digit flips 0 to 4; hit stop on "CITY WIN" |
| 2 | 2 | close on a monitor, snap zoom | "15 YEARS LATER"; stoppage-time clock chip; STERLING shirt; GOAL flips to NO GOAL (hit stop) |
| 3 | 3-4 | title, pull-back | crests either side, "MAN CITY v TOTTENHAM", "FOUR STORIES BEHIND THE FIXTURE"; then "THIS SUNDAY" + timeline 2004 · 2019 · 2021 · 2017 |
| 4 | 5 | chapter card, timeline wipe | "STORY 1 · 2004 · THE COMEBACK", year marker slides along the timeline |
| 5 | 6 | establishing, slow push | FA CUP · REPLAY · 4 FEB 2004 · WHITE HART LANE, both crests |
| 6 | 7 | scoreboard, drift | goals land as chips: KING 2', KEANE, ZIEGE (FREE KICK); Spurs digit flips 0-1-2-3 |
| 7 | 8 | close on shirt, tilt | ANELKA shirt tips over; "TOP SCORER", "OFF INJURED" |
| 8 | 9 | close on cards, punch-in | BARTON shirt; two yellow cards then red; "SENT OFF"; small "REPORTED: SECOND YELLOW, FOR DISSENT" |
| 9 | 10 | wide | 3-0 DOWN · 10 MEN · AWAY FROM HOME stacked |
| 10 | 11 | low hero on name, slow push | KEEGAN big; quote on cream paper; source line "THE GUARDIAN, 5 FEB 2004" |
| 11 | 12-14 | scoreboard, three punch-ins | DISTIN, BOSVELT, WRIGHT-PHILLIPS 80' chips; City digit flips 1, 2, 3 |
| 12 | 15-16 | close, ball in, then pull back | MACKEN big (on for Anelka), HEADER; digit flips to 4; hit stop, confetti; "4-3 · WITH 10 MEN" |
| 13 | 17 | chapter card, timeline wipe | "STORY 2 · 2019 · THE SCREEN" |
| 14 | 18-19 | establishing, crane down | CHAMPIONS LEAGUE · QUARTER-FINAL · 2ND LEG · 17 APR 2019 · ETIHAD; "FIRST LEG: SPURS 1-0" |
| 15 | 20-21 | scoreboard + goal ticker | STERLING 4', SON 7', SON 10', B. SILVA 11' race in; "4 GOALS IN 11 MINUTES"; STERLING 21', AGUERO 59'; board reaches 4-2; "AGG 4-3" |
| 16 | 22-23 | monitor close-up, rack to result | LLORENTE shirt; monitor "CHECK: HANDBALL?" then "GOAL GIVEN"; board 4-3; "AGG 4-4 · SPURS AHEAD ON AWAY GOALS" |
| 17 | 24-25 | hook shot again, snap zoom | STOPPAGE TIME; STERLING; GOAL; monitor "CHECK: OFFSIDE"; AGUERO; "NO GOAL" (hit stop, flash, shake) |
| 18 | 26 | wide, pull back | MAN CITY 4-3 TOTTENHAM · AGG 4-4 · SPURS THROUGH ON AWAY GOALS · FIRST SEMI-FINAL |
| 19 | 27 | chapter card | "STORY 3 · 2021 · THE NO" |
| 20 | 28-29 | hero name, push | KANE shirt (Spurs); SUMMER 2021; City crest slides in; cheque "£100m (REPORTED)" |
| 21 | 30 | stamp close-up | LEVY chip; red stamp "NO" on the cheque (hit stop); "WOULD NOT NEGOTIATE (REPORTED)" |
| 22 | 31 | whip-pan | GREALISH shirt (City); "£100m · BRITISH RECORD · AUG 2021" |
| 23 | 32 | quote card, slow push | 25 AUG 2021; Kane's sentence word by word on cream paper |
| 24 | 33-34 | colour wipe to red, push | "2 YEARS LATER"; MANCHESTER struck through; MUNICH; "€100m UP FRONT (REPORTED)"; counter races to 280 GOALS |
| 25 | 35 | chapter card | "STORY 4 · 2017 · THE YES" |
| 26 | 36-38 | shirt slide, navy to sky wipe | WALKER shirt slides from the Spurs side to the City side; JULY 2017; FIVE-YEAR DEAL; "£50m (REPORTED)"; "WORLD RECORD FOR A DEFENDER, OR LEVEL WITH IT (REPORTS)"; "MOST FOR AN ENGLISH PLAYER" |
| 27 | 39-40 | timeline, then quote card | SHEFFIELD UNITED to SPURS 2009 to CITY 2017 line draw; Walker's words on cream paper |
| 28 | 41 | split screen | WALKER: YES (green) / KANE: NO (red) |
| 29 | 42-44 | four tiles, one per line | four stickers recap: 4-3 · GIVEN / TAKEN AWAY · £100m NO · £50m YES |
| 30 | 45 | fixture card, push | both crests, MAN CITY v TOTTENHAM · PREMIER LEAGUE · SUNDAY 3 JANUARY 2027 |
| 31 | 46-47 | end card | "WHICH IS THE BIGGEST STORY?" 1-4 tiles; SUBSCRIBE; sources and not-affiliated lines |

Captions: lower third, bold sans, two to four words at a time, numbers in yellow. Sound: a landing sound on every chip, whoosh on every scene change, deep hit on the hit stops, riser into each chapter twist, original code-made bed following the colour script.

## 6. Build notes (added after the build; the script above was not changed)

- The build has 33 scenes against 31 planned shots: shot 1 and the 2019 review sequence were each split in two so that every
  scene holds one idea. Scene times are in `events.json`.
- Chapter times in the finished video: 0:00 cold open · 0:21 story 1 (2004) · 1:16 story 2 (2019) · 2:19 story 3 (2021) ·
  3:06 story 4 (2017) · 3:43 close. Length 4:07 (246.8 s), 649 spoken words.
- Captions are cut by clause into 2 to 4 word chunks (205 captions) and timed by character share inside each voice line, not by
  a word-level transcript, so a caption can lead or trail the voice by a fraction of a second.
- No photographs: drawn shirts with surnames stand in for the players (see FACTS.md, "Cut").
- Small on-screen numbers that are not spoken: "45" on the Barton scene (half-time), "90+" behind the stoppage-time scenes,
  "11'" behind the four-goals scene, "2023" behind the Bayern scene, "FIRST GAME, 25 JAN: MAN CITY 1-1 TOTTENHAM".
