# UCL Matchday 6 recap · styleframes

Stills only, no render. Three directions, the same three moments in each: frame-0 hook, result card, table beat.
Every number is in `../FACTS.md`.

- `A.png`, `B.png`, `C.png`: three stills side by side per direction. `all.png`: all nine.
- `stills/`: the nine frames at 1080x1920.
- Rebuild: `python3 styleframes/build_stills.py` in `offside-stories/ucl6`, then from the repo root
  `node .claude/skills/hyperframes/scripts/plugin-cli.mjs snapshot offside-stories/ucl6 --at 1.5,4.5,7.5,10.5,13.5,16.5,19.5,22.5,25.5`, then `python3 styleframes/sheets_stills.py`.
- `check` passes with 0 errors. Its warnings are expected for a sheet of stills: no sound, 3 s holds, small shirt numbers.

Key content sits between y 192 and y 1632 (clear of the top 10% and bottom 15%). In B the avatar's body runs into the bottom margin, as §3v allows.

## A · Collage scoreboard

- **Hook:** both crest stickers slam in from off-frame at 0.0 s (the ghost copies show the path), the board shakes, the second flip digit is mid-flip from 3 to 4. The red label slaps down at 0.5 s, the yellow one at 1.3 s.
- **Result:** the score flips up goal by goal while six scorer strips are slapped on in match order, left for Arsenal, right for Madrid. The red stamp lands last.
- **Table:** strips deal in from the top like cards, a torn-paper wipe rips across under 8th, and the Arsenal strip drops below it and turns red. Scene changes are paper tears.
- **Build:** about 1 day. Closest to the shipped C-01 kit. **Risk:** it looks like our other Reels, so it may not read as "last night's results" in the first second; newsprint texture also costs legibility on small phones.

## B · Tactics board + avatar

- **Hook:** the avatar is already waving at frame 0 while the first goal draws itself: dotted pass, ball travelling, shot arrow, tag. The claim line lands word by word.
- **Result:** each of the six goals is a 1.2 s move on the board (dots run, arrows draw, the ball goes in), the matching scorer tag lights up and the score bar ticks. The avatar points and nods on the VO.
- **Table:** the pitch dims, rows slide in, the yellow top-8 bar wipes across and the Arsenal row drops under it. The avatar points at it.
- **Build:** 1.5 to 2 days. Six goal moves need a described path each, and only two are described well enough in the sources read; the rest must stay generic and labelled "illustrative". **Risk:** accuracy. A drawn goal invites "that's not how it happened"; it is also the slowest of the three and the densest frame.

## C · Data broadcast

- **Hook:** two counters roll at once. The left "4" has a bar that fills across the frame to 450 minutes; the right "4" slams in with a bar that stops at 45. The score lock-up wipes in underneath.
- **Result:** the big digits count up as six goal pills pop along the timeline in order, then the 1st-half bar races to 6 while the 2nd-half bar stays empty.
- **Table:** rows physically swap places as Wednesday's results land (Madrid up to 1st, Liverpool down, Arsenal sliding under the dashed line), points bars grow, the Arsenal row turns red.
- **Build:** about 1 to 1.5 days. Reuses the H2H-02 counter code; the row-swap needs each club's position before the round, which is not yet sourced. **Risk:** it is the nearest to a TV results show, so it must keep our type, colours and paper-cream to stay clearly ours; with no crest for five of the top nine it leans on text tiles.

## Ranking for retention on Reels/Shorts

1. **C · Data broadcast.** The hook is a number contrast that reads on mute in under a second, and something moves on every beat. It also scales to more matches without new drawing.
2. **A · Collage scoreboard.** Strong brand recognition and the scorer ladder is the clearest result card of the three, but the hook is two labels to read rather than one number.
3. **B · Tactics board + avatar.** Best for shares on a single match (the avatar Reels have our best share counts), weakest for a multi-match recap: one drawn goal takes the time three results need.

A mix is possible: C for the hook and table, A's scorer ladder for the result card.
