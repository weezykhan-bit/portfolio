# Cartoon test 2: "A church started Man City?" (1880, St Mark's, Gorton)

A 35.0 s vertical 1080x1920 Reel at 24 fps, animated on twos (12 drawings a second).
Outputs: `cartoon2-ig.mp4` (with the own-made bed) and `cartoon2-ig-nomusic.mp4`. Neither has been posted.

## Gate: figure design sheet

**Result: PASS** (on the third sheet). Sheets: `gate/design-sheet-v1.png`, `gate/design-sheet-v2.png`, `gate/design-sheet-v3.png` (= `design-sheet.png`, the final figures).

- **v1.** Jointed rig with faces, but two bugs. The torso and head leaned backwards (sign error), and the limbs read as "sausage links" because each segment was inked separately.
- **v2.** Lean fixed. Each limb is now inked as one chain and then filled, so bent arms and legs read as one continuous limb.
- **v3.** Added a cel shadow on the back of the torso and head, hatching, and darker far limbs. The churchman's whiskers no longer cross his eye, his coat skirt now covers his legs, and his front view no longer tilts.

Compared with round 1, these are clearly not the same puppets. Round 1 had blocky template bodies with dot faces, and every figure was the same shape. Round 2 has:
- four distinct silhouettes: tall thin Long Bert, short stocky bald Brick, the stooped old churchman with specs, whiskers and collar, and the young lad Alfie;
- real shoulder, elbow, hip and knee pivots, with bent elbows and knees in the punch, kick, run and point poses;
- acting with brows and mouth shapes (angry, worried, shout, grit, grin);
- outlines whose width changes along the stroke;
- line boil between redraws.

All figures are generic, and none has a crest or a real face.

Honest limit: the style reads as a clean modern vector or Flash cartoon with a brush outline, not true hand-drawn 1930s cel ink. The owner should judge whether that is "not a puppet" enough. My view: it is clearly past puppet and clip-art, but it is not hand-drawn.

## What changed vs round 1

1. **Figures.** New jointed rig and four body types (`figures.py`, `sheet.py`). Every drawing is computed frame by frame at 12 fps with seeded line boil. Nothing is tweened, so there is no puppet sliding.
2. **Hook.**
   - Frame 0 already shows the laced ball flying at the lens over a waving, crest-free "MAN CITY" banner, with a kick SFX.
   - The VO "Eighteen eighty." starts at 0.06 s.
   - The claim "A CHURCH STARTED MAN CITY?" lands word by word at 1.25, 1.33, 1.50 and 1.58 s.
   - The churchman under the ringing bell follows at 2.0 s.
3. **Sound.** 39 SFX cues, all synthesised in numpy (`build_audio.py`, logged in `vo/sfx_cues.json`): punches, kicks, ball thuds, bat crack, church bell (inharmonic partials), whooshes, rubber stamp, winter wind, crowd (formant-filtered noise voices) and a tom on every cut. No libraries and no commercial music. The bed (`make_bed.py`) is the round-1 own underscore, built from the project's own one-shots in `o04/mus` plus synthesised bass and pad.
4. **Pacing.** 20 shots of 1.5 to 2.5 s (shot list in `shots.json`). It opens on an extreme close-up (ball and banner), then a close-up of the churchman.

## Hook checklist

| Check | Result |
|---|---|
| Ball and "MAN CITY" banner on frame 0, already moving | PASS |
| No crest or logo on the banner | PASS (plain lettering on a sky-blue cloth) |
| Claim lands word by word in about 1.2 to 1.6 s | PASS (1.25 to 1.58 s) |
| First spoken word within 0.5 s | PASS (0.06 s) |
| Opens on a close-up | PASS (s01 extreme close-up, s02 close-up) |
| 18 to 22 shots, each 1.5 to 2.5 s | PASS (20 shots) |
| SFX on each hit | PASS (39 cues) |
| "Illustration · not real footage" label visible throughout | PASS (0 to 35 s, top) |
| Captions #F4C543 with black outline, 2 to 4 words | PASS (the claim box holds 4 words across 3 lines) |
| Ends on a question, no follow-tease | PASS ("Which club's story should we draw next?") |

## Check

The final project passes `hyperframes check --json` with ok true: 0 errors in lint, runtime, layout, motion, contrast, craft and audio.

- **Lint:** 1 warning. `caps.html` holds 29 timed elements (it is the caption track).
- **Layout:** 16 safe-zone and overlap warnings.
  - The waving banner letters in s01 and the s18 banner touch the platform side margins.
  - Captions sit at y 1290 to 1462. That is above the brand rule's bottom 20%, but inside the strictest platform (TikTok) bottom zone.
  - After the check I moved the claim box up to y 1205 and the label down to y 320, out of the Reels top bar.
- **Craft:** 72 "line_unread" warnings. These are false positives: the banner and notice text is redrawn in every 1/12 s cel, so the checker sees each copy as a separate line on screen for 0.08 s. On screen the text holds still for the whole shot.

## Loudness

Measured with ffmpeg `ebur128` on the final files. Both pass the brand target (about -14 LUFS, true peak no higher than -1 dBTP).

| File | Integrated | True peak | LRA |
|---|---|---|---|
| `cartoon2-ig.mp4` (with bed) | -14.4 LUFS | -1.1 dBTP | 3.2 LU |
| `cartoon2-ig-nomusic.mp4` | -14.4 LUFS | -1.3 dBTP | 3.3 LU |

The true peak on the bed version sits only 0.1 dB inside the limit. To get more headroom, drop loudnorm to TP=-2 in `mix.sh`.

## Weakest points (honest)

- **Style.** Clean vector cartoon with a brush outline. Not true hand-inked cel, and the front views are weaker than the side views.
- **Hands and feet.** Small and simple; the hands are mitten-like.
- **Brick.** The darker far leg can look patchy on him.
- **Crowd shot (s06).** Small figures and repeated poses. It reads as "many" more than as a fight, and the dust clouds are still a bit blobby.
- **s19.** The ball flying at the lens covers Bert, so the kick itself is brief.
- **Close-ups.** The faces have only a few expressions; there is no lip sync.
- **Captions** sit over the figures' bodies in some medium shots. The 3-line claim box is large.
- **Facts.** The motive ("wanted them off the streets") is told as "the story goes", because sources give it as tradition. The drink angle was cut because only one source could be read in full.
- **Voice.** The Kokoro voice (bm_george at 1.14) reads "Eighteen eighty" a little flat.

## Rebuild

```bash
cd offside-stories/cartoon-test-2
python3 sheet.py                         # design sheets (review/)
HYPERFRAMES_PYTHON=$PWD/../.venv/bin/python ../.venv/bin/python gen_vo.py   # Kokoro bm_george, speed 1.14
python3 build.py                         # compositions/ (generated, about 41 MB, not committed)
../.venv/bin/python build_audio.py       # vo.wav, sfx.wav
../.venv/bin/python make_bed.py          # bed.wav
node ../../.claude/skills/hyperframes/scripts/plugin-cli.mjs check --json
node ../../.claude/skills/hyperframes/scripts/plugin-cli.mjs render --fps 24 -q delivery -o body.mp4
./mix.sh                                 # cartoon2-ig.mp4 and cartoon2-ig-nomusic.mp4, loudnorm I=-14 TP=-1.5
```
