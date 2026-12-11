# Cartoon test scene (10 s) — Man City began as a church team, Gorton 1880

A test of the `cartoon-story` skill, approved by the owner as a test. **Not posted, not queued.** Nothing here touches the content queue CSV or the Google Sheet.

## What was made

| File | What |
|---|---|
| `cartoon-test.mp4` | 1080x1920, 24 fps, 10.00 s (240 frames). Voice + drum hits + own music bed. -14.1 LUFS integrated, -1.5 dBFS peak. Not committed. |
| `cartoon-test-nomusic.mp4` | Same picture, voice + drum hits only. -14.1 LUFS, -1.4 dBFS peak. Not committed. |
| `design-sheet.png` | 4 characters front + side, 4 background/prop cards, the 8 locked palette swatches with hex. |
| `contact-sheet.png` | Top row: one still per shot, numbered. Bottom row: frames at 0.0, 0.5, 1.0, 2.0, 3.0 s. |
| `build.py` | Draws everything as SVG (cast, backgrounds, ink outlines), writes `index.html`, `compositions/s1..s6.html`, `caps.html`, `paper.html`, `sheet.html`. |
| `lines.py`, `gen_vo.py` | Script + Kokoro voice (copied from o04: `bm_george`, 1.14x, same trim). |
| `build_audio.py` | Assembles `vo.wav`; synthesises a soft floor-tom hit on every cut (numpy, seeded; no sound files). |
| `make_bed.py`, `mix.sh` | o04's procedural bed (reads the kick/hat/snare one-shots from `../o04/mus/`) and o04's mix chain (sidechain duck, loudnorm -14). |

Rebuild: `../.venv/bin/python gen_vo.py` (with `HYPERFRAMES_PYTHON` set as in the runbook) → `python3 build_audio.py` → `python3 make_bed.py` → `python3 build.py` → `npx hyperframes check` → `npx hyperframes render --fps 24 -q delivery -o body.mp4` → `./mix.sh`. Design sheet: open `sheet.html` in headless Chrome at 2400 px wide and screenshot (Archivo Black from the HyperFrames font cache).

## Script with timings (from `vo/script.json`)

23 words, Kokoro `bm_george` at 1.14x. First spoken word starts at 0.06 s.

| VO in–out (s) | Spoken | Captions (2-4 words, #F4C543, black outline) | Shot |
|---|---|---|---|
| 0.06–1.88 | "Manchester, eighteen eighty." | MANCHESTER, 1880. | 1 ECU fists (0.00–1.83) |
| 1.95–3.74 | "Young men fight in the streets." | YOUNG MEN FIGHT / IN THE STREETS. | 2 medium, street brawl (1.83–3.67) |
| 3.81–4.97 | "The reported fix?" | THE REPORTED FIX? | 3 low medium, churchman raises the ball (3.67–5.42) |
| 5.03–7.03 | "A church starts a football team." | A CHURCH STARTS / A FOOTBALL TEAM. | 4 CU, ball drops between two fighters, they freeze (5.42–7.00) |
| 7.09–8.59 | "It becomes Man City." | IT BECOMES / MAN CITY. (+ "MAN CITY" sky-blue banner stamp) | 5 medium-wide, kick, others run in (7.00–8.50) |
| 8.67–9.41 | "Did you know?" | DID YOU KNOW? | 6 CU, ball bounces at the lens (8.50–10.00) |

Label "Illustration · not real footage" from 8.50 s to the end, small, near the top of the safe area.

Changes from the suggested narration: "A church gives them a football" became "A church starts a football team" (FACTS claim 1 is that the church *formed a team*; "gives them a football" is not in the sources). "That team becomes Man City" became "It becomes Man City" to fit 10 s.

Facts used (all from `../o04/FACTS.md` "Used" table): #1 St Mark's Church forms a football team, 1880 (shown only as "Manchester, 1880" + "a church"); #3 the *reported* reason, gang fights; #8 it becomes Manchester City. Nothing new was claimed. The street, church and people are generic drawings, not St Mark's or real people. The 1880 team is not shown in sky blue (their early kit was not sky blue); sky blue appears only on the "MAN CITY" banner and the church window.

## Look

- 8 locked colours: Ink #1B1714, Paper #E8DBBF, Soot #4A4743, Ash #8F8A80, Umber #5B3A24, Tan #B08A5C, City sky #6CABDD (accent), Brick red #B8432C (accent). Caption yellow #F4C543 is the brand caption rule, kept outside the drawing palette.
- Ink: every shape is a flat fill over a black copy pushed out by a different width at each corner (5–22 px), so outlines are uneven and angular. Long flat shadows to the left.
- Line boil: an SVG feTurbulence + feDisplacementMap on each shot, with a new noise seed every 1/12 s. Paper grain: a second feTurbulence layer (multiply) re-seeded every 1/12 s, plus an umber vignette.
- On twos: every tween uses a quantising ease (`Q()` in the compositions) and starts on the 1/12 s grid; render at 24 fps. Checked: two snapshots inside one step are pixel-identical; in the encoded MP4 the median difference within a frame pair is 0.08 (encoder noise) against 6.9 between steps.
- No image files, no fonts beyond HyperFrames' bundled Archivo Black, no stock or AI art, no crest, no logo.

## Check

`npx hyperframes check`: **0 errors**. Warnings left: 3 captions touch TikTok's right-rail edge (Reels and Shorts pass); "10 timed elements in caps.html"; a craft heuristic that the "MAN CITY" banner is on screen only ~0.8 s. Snapshots were looked at before and after each fix (ball now sits on the churchman's fist, banner fits the safe box, stray ball shadow removed in shot 6).

## Hook checklist (`virality` skill)

| # | Point | Result |
|---|---|---|
| 1 | Frame 0 already moving | Pass: fist mid-punch, burst rotating, camera shake from frame 0. |
| 2 | Frame 0 shows something instantly recognised | Partial: a fist reads as "fight" at once, but nothing on frame 0 says football or Man City. |
| 3 | Biggest element ≥40% of frame, moving from frame 1 | Pass: the near fist fills roughly half the frame and punches toward the lens. |
| 4 | Something extraordinary before 3 s | Weak: punches and a brawl, but the real turn (the ball dropping into the fight) lands at ~5.8 s. |
| 5 | Claim lands 1.2–1.6 s, word by word | Fail: "MANCHESTER, 1880." is up from 0 s and "YOUNG MEN FIGHT" lands at ~2.0 s. |
| 6 | First spoken word ≤0.5 s, and it is the subject | Pass: "Manchester" at 0.06 s. |
| 7 | Works on mute | Pass: every line is captioned. |
| 8 | About the viewer's account/business | Not applicable to this brand (football history); the curiosity line "Did you know?" stands in. |

Result: 4 pass, 1 partial, 1 weak, 1 fail, 1 n/a. A version for posting should put the ball on frame 0 (dropping into the fists) and land "A CHURCH'S FIX FOR STREET FIGHTS" around 1.3 s.

## Honest weaknesses

1. **The people read as cut-out puppets, close to mannequins.** Each figure is one body template with straight limbs that rotate at a single joint (no elbows, knees, hands opening, squash or stretch). The shot 2 fight looks like two paper dolls bumping, not a scuffle. The dot-eye faces are fine for the rules but give no acting; nobody reacts with anything but a head tilt and an eye nudge in shot 4.
2. **"Hand-drawn" is only half true.** The 12 fps steps and the boiling line give a handmade, paper cut-out feel (closer to stop-motion cut-outs than to 1930s inked cel animation). The boil is a uniform displacement wobble over the whole frame, not lines being redrawn, and the outline widths vary per corner, not along each stroke the way a brush does. It does not look like clip art, but it does look generated.
3. **The hook is soft.** The football (the thing that makes this a football story) first appears at ~3.9 s; frame 0 is a generic fist; the claim timing misses the 1.2–1.6 s window. The "MAN CITY" payoff is on screen under a second.

Smaller ones: backgrounds are simple (repeated terrace blocks, a generic church); captions are 66 px in two lines to stay inside the safe box, which is on the small side; caption splits inside a line are timed from estimated word positions, not a word-level transcript; sound is voice + bed + cut drums only, no foley for punches, the ball's thud or the kick; the churchman is small in his own shot even after the push-in.
