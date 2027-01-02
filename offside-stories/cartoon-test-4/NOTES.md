# cartoon-test-4: 3D figure look test

Look test only. Not committed, not posted, not scheduled.

Rebuild everything with `./build.sh` (CPU only, about 25 minutes on this 4-core machine).

## What it is

17.5 s, 1080x1920, 24 fps, H.264 + AAC, 9.3 MB. Three set-ups: Keane from behind walking at Haaland (then a low
tracking shot as he breaks into a run), a side-on challenge with a slow-motion slide and a contact frame, and a
low-angle red card with Keane walking off.

The brief asked for about 12 s. The three prescribed voice lines alone run 15.6 s at Kokoro `am_michael` speed
1.06, so the cut is 17.5 s. Shot 1 is split into two camera set-ups to cover the first two lines.

## Figure: source and licence

- Model and animation clips: **Quaternius, Universal Animation Library 1 and 2 (Standard edition)**, licence
  **CC0 1.0** (public domain dedication). Original author: https://quaternius.com
- Downloaded from the GitHub mirror `IAFahim/humanoid-clips`, commit `da6b21774bf831ce5aa82e0fb5d18d675f2cf64a`:
  - https://github.com/IAFahim/humanoid-clips/blob/da6b21774bf831ce5aa82e0fb5d18d675f2cf64a/com.humanoid.clips/Models/UAL1_Standard.fbx
  - https://github.com/IAFahim/humanoid-clips/blob/da6b21774bf831ce5aa82e0fb5d18d675f2cf64a/com.humanoid.clips/Models/UAL2_Standard.fbx
  - The mirror's licence statement is kept at `assets/quaternius/LICENSE-quaternius-mirror.md`.
- The FBX files (47 MB) are git-ignored; `fetch_assets.sh` fetches them again at the pinned commit.
- No Mixamo-derived or CC BY-SA material is used. Clips used: `Walk_Loop`, `Jog_Fwd_Loop`, `Slide_Start`,
  `Slide_Loop`, `Hit_Knockback` (two frames of it), `A_TPose`.

What was done to the mannequin (`lib.py`):

1. The library mannequin is built from separate rigid segments with ball joints, which open up when posed. It is
   voxel-remeshed (5.5 mm) in T-pose into one continuous skin, the bone weights are copied from the nearest
   original surface and then blurred along the surface (36 passes) so shoulders, elbows, hips and knees bend as
   soft tissue.
2. Shirt and shorts are separate shells cut from that skin with clean planes, inflated, with a free-hanging hem.
   Socks, boots and a hair cap are material regions. Skin hidden under the kit is deleted so nothing pokes through.
3. Name and number are a texture projected on the back of the shirt, so they deform with the cloth.
4. Heads are featureless on all three figures. Keane and Haaland are identified only by surname and number.
   No crests, sponsors, real stadium, footage or commercial music.

Everything else (pitch, stands, crowd speckle, floodlights, ball, card) is procedural geometry made in `shots.py`.
The referee's arm raise is keyed by hand (damped overshoot); all locomotion comes from the library clips, moved
across the pitch at the speed each clip's planted foot implies (walk 0.98 m/s, jog 5.9 m/s).

## Render settings

- Blender 5.3.1 as a Python module (`pip install bpy`), Cycles, CPU, 4 cores, no GPU.
- 720x1280, 10 samples, OpenImageDenoise, max 3 bounces, Standard view transform. Upscaled to 1080x1920 (Lanczos
  + light unsharp) in `compose.py`.
- On twos: 12 unique frames per second, each held for 2 frames at 24 fps. 210 unique frames.
- Shading: Cycles Toon BSDF plus a little self-colour. Outline: inverted hull (Solidify with flipped normals and
  an ink material visible only to camera rays). Freestyle was tried first and dropped: it clotted on the fingers.
- Light: four cool "floodlight" suns from the corners and one warm fill. Depth of field on.

## Measured cost

- One process, 4 threads: about 5.5 s per frame at 8 samples, about 2.4 s at 2 samples (preview).
- Final render: two processes side by side, 2 threads each. 11.0 s per frame per process, 210 frames in
  **1191 s wall (19.9 min)**, so **5.7 s per delivered unique frame**.
- Figure set-up (import, remesh, re-weight, kit) costs about 20 s once per process.
- Composite + sound + sheets: under 1 minute.
- Total time to build this test from nothing, including finding the model, writing the scripts, four figure
  iterations and a low-res animatic: about 70 minutes.

## Honest estimate for a full 35 s Reel on this machine

- Render: 35 s x 12 = 420 unique frames x 5.7 s = **about 40 minutes** at these settings (no GPU). Three or more
  figures in shot, or 1080-wide native rendering, pushes that towards 60 to 90 minutes.
- The render is not the bottleneck. Staging is: each new action needs a clip that exists in the CC0 library (or
  hand-keyed poses), camera blocking, and a preview pass. Expect 2 to 4 hours of scripted staging for a 35 s story
  with 8 to 10 set-ups, less once a small library of reusable moves (walk, run, tackle, card, celebrate) exists.

## Checks run

- `shots.py --check` projects every joint of every visible figure to the screen for all 210 frames. Lowest joint:
  0.638 of frame height; the caption band starts at 0.6625 (1272 px). Captions never cover a figure.
- Planted-foot slip per 1/12 s: run 0.5 cm; walk up to 4.7 cm at toe-off (that is in the source clip).
- Integrated loudness -14.4 LUFS. Bed peak -14 dBTP in the mix (limit was -2).

## Known weak points

1. Build is heroic, not a footballer's: very broad shoulders and thick neck from the source mannequin. The shirt
   still shows small dents at the waist and chest, and a sliver of shorts lining shows under the front hem.
2. Shot 2 is the weakest frame-filling: in a 9:16 frame a side-on view of two players closing at speed forces a
   wide lens position, so the figures are small (about 17 to 29 % of frame height) and Haaland enters from the
   edge late.
3. The set is thin: flat pitch colour, a hard-edged crowd speckle that is too busy for a "blurred" backdrop, a
   floodlight halo cut by the frame edge in shot 3, and the referee is a static pose apart from his arm.
   Featureless heads read as mannequins in close shots; that is the rule for real people, not a fault to fix.

## Files

- `lib.py` figure, kit, clip sampling, materials, outline
- `shots.py` set, staging, cameras, render loop (`--check`, `--frames`, `--part i/n`, `--scale`, `--samples`)
- `turnaround.py`, `sheets.py` the three PNG sheets
- `build_audio.py` voice placement and all code-made sound (numpy synthesis only)
- `compose.py` upscale, captions, label, flash, final mix
- `vo/times.json` cut points timed to the voice
- `work/` (ignored) frames, logs, intermediates

---

# Round 2

Owner's review of round 1: bodies acceptable in structure, but it "looks like an old video game". Round 2 fixes
framing, captions, build and set, in that order. Not committed, not posted.

Round 1 outputs are untouched (`cartoon-test-4.mp4`, `contact-sheet.png`, `figure-turnaround.png`,
`before-after.png`) and round 1's scripts are copied to `round1/`. The scripts in this folder now build round 2:
`./build.sh` writes `cartoon-test-4-v2.mp4`, `figure-turnaround-v2.png`, `contact-sheet-v2.png` and
`round1-vs-round2.png`. Everything above this line describes round 1.

Same three voice lines, same cut points (`vo/times.json`), same story beats, 17.5 s, 1080x1920, 24 fps,
H.264 + AAC, 8.2 MB, -14.4 LUFS. Heads are still featureless; players are identified only by surname and number;
no crests, sponsors, real ground, footage or commercial music; assets are still only the CC0 Quaternius library.
The "Illustration · not real footage" label is unchanged.

## What changed

1. **Framing** (`shots.py`). Every set-up is now framed from a target figure size: `dist_for(fraction, lens)` puts
   the camera where a standing figure fills that fraction of the frame, and a lens shift puts the feet at about
   80 % of the height, so the picture uses the whole frame. Longer lenses (65 to 70 mm, was 40 to 50).
   - 1a: close behind Keane (name and number large), Haaland and the ball deeper on the right. 56 to 67 %.
   - 1b: low tracking run, closer. 48 to 60 % (measured head to lowest foot on a bent running figure).
   - The wide side-on tackle is gone. It is now two set-ups: 2a, a long lens over Haaland's shoulder (HAALAND 15
     large, 52 to 62 %) with Keane charging at the camera from deep; then, as the slow motion starts, 2b, a reverse
     angle low and close behind Keane as he goes to ground, ending with Haaland at 52 % and Keane across the
     foreground at contact.
   - 3: low angle on the referee at 48 to 60 %, Keane walking away on the left with his back to us.
2. **Captions** (`captions.py`, shared by `compose.py` and `shots.py --check`). The box is overlaid on the
   picture, centred at 75 % of the height (72 to 78 % asked), bottom edge at 82.7 % at most (limit 84 %), and hugs
   the text instead of spanning the frame. `--check` now tests, for all 210 frames: band centre and bottom in
   range; no head or torso joint of any visible figure under the box; main figure 45 to 70 % of frame height;
   head not cropped and not behind the label; plus the planted-foot slip as before.
3. **Build** (`lib.py`). Footballer proportions are applied as bone scales that every pose keeps: shoulders 16 %
   narrower (clavicle length), upper arm 16 % and forearm 20 % thinner, neck 10 %, chest 8 to 11 %, hands 10 %
   smaller, thigh +4.5 % and shin +5 % longer (figure is now 1.87 m with hair). Still one continuous skin with the
   same blurred weights. The kit is no longer cut from the body and inflated: it is cut from a second remesh of the
   mannequin with every rigid segment swollen by 18 mm, so the segments overlap and the union has no joint grooves.
   That removed the waist and chest dents and the "lining" shape under the front hem (it was the groove between
   pelvis and thighs). The collar is a clean tilted cut; the shorts waistband is tucked in under the shirt hem.
4. **Set** (`shots.py`). Pitch: 3 m mowing stripes both ways, soft mottling and grain in the shader, richer green.
   Crowd: soft round blobs on a dark base, lower contrast, darker towards the roof, and further out of focus
   behind the longer lenses. Floodlight halos: any halo the frame edge would cut at any point in a shot is switched
   off for that shot; the red-card shot has one glow placed fully inside the frame. Referee: strides in on the walk
   clip (one decelerating step, weight drop on the plant), card arm goes up with overshoot, the other arm follows
   through 0.45 s later pointing off, spine counter-rotates, head turns towards Keane. The shot is also moved off
   the halfway line.
5. **Polish**. Camera moves in every set-up (push-in, orbiting track, push over the shoulder, descending chase,
   low push). Soft contact shadows under each foot and under the hips (they deepen as the body goes to ground).
   Twenty grass clods on ballistic paths plus soft puffs come off the slide. Light grain in the composite, redrawn
   with every drawing (12 per second).

## Checks run (round 2)

- `shots.py --check`: 204 of 210 frames pass every rule. The 6 flagged frames are 14.33 to 14.75 s in set-up 2b:
  Keane is already sliding (a body on the ground cannot fill 45 % of the height) and Haaland, the larger figure,
  is at 38 to 44 % and growing; from 14.83 s he is at 45 % or more. No frame has a caption over a head or torso,
  and no main figure's head or torso is cropped.
- Planted-foot slip per 1/12 s: run 0.6 cm, walk up to 5.0 cm at toe-off (source clip), referee up to 11 cm while
  he settles from the stride into the stand.
- Contact sheet viewed after the final render; two things were fixed and re-rendered: shorts showing through the
  shirt hem in running poses, and the card touching the label.

## Measured cost (round 2)

- Render settings: 720x1280, **8 samples** (was 10), OpenImageDenoise at "balanced" quality with the fast
  prefilter, same bounces. The figures now cover three to four times more pixels; the cheaper denoise and two
  fewer samples pay for that.
- Final render, two processes with 2 threads each, 210 unique frames: **965 s wall, 4.6 s per delivered unique
  frame** (8.6 s per frame per process). An earlier full pass of the same scene took 1158 s (5.5 s per frame);
  the machine is shared, so treat the cost as 4.6 to 5.5 s. Round 1 was 5.7 s. The cost did not rise.
- Set-up per process about 75 s (import, two remeshes, kit, halo pre-pass). Composite + sheets about 1.5 min.
  `--check` about 1 min 50 s.

## Updated estimate for a 35 s Reel on this machine

- Render: 420 unique frames x 4.6 to 5.5 s = **32 to 39 minutes**, plus about 4 minutes of set-up, check,
  composite and sheets. Budget a second full pass (another 35 minutes) for fixes found on the contact sheet; this
  round needed one.
- Staging is still the real cost. Round 2 took about 2 hours 15 minutes end to end for 17.5 s and five set-ups,
  including the figure rebuild, which is a one-off. For a 35 s story with 8 to 10 set-ups expect 2 to 3 hours of
  staging and previews with the current library of moves, on top of the render.

## Remaining weak points

1. It is still a toon-shaded mannequin. Featureless heads (the rule) read as dummies most in 2b and in the
   red-card shot, where two of them face the camera.
2. The slide set-up (2b) leaves the bottom quarter of the frame as pitch with only the caption on it, and the top
   fifth as dark roof. The caption rule (never over a torso) and a body lying on the ground pull against each
   other there. Keane's trailing leg also leaves the right edge of frame for about half a second as he runs in.
3. Cloth is skinned, not simulated. The shirt hem still shows a small jagged edge at the waist in the deepest
   running poses, sleeves crease hard at the armpit, and the referee's shirt shades as a soft belly.
4. The referee's stride is one step of the walk clip blended into a stand: his feet slide a little as he settles
   and the pointing arm is stiff. Keane's walk-off is the plain walk loop with the head tilted down.
5. The shader grain on the pitch is mostly removed by the denoiser at 8 samples; what reads as grain comes from
   the composite. The stripes are clear; individual blades are not there at all.
6. The crowd is an abstract field of soft dots. It no longer fights the figures, but it does not read as people,
   and the sky and roof are flat dark shapes with one glow.
7. Contact at the tackle is staged, not solved: the boot meets the leg on the contact frame, but Haaland's
   reaction is two frames of a generic knock-back before the flash hides it.

---

## Round 3 (2 Jan 2027)

New files: `cartoon-test-4-v3.mp4`, `contact-sheet-v3.png`, `figure-turnaround-v3.png`, `round2-vs-round3.png`,
`grade-before-after-v3.png`. Round 1 and round 2 outputs are untouched; round 2's scripts are in `round2/` (copy them
over the root scripts to rebuild that round). Build: `./build.sh`. Not committed, not posted.

Honest scope note: I judged this round from stills (previews, the contact sheet, frame grabs around the hit stops)
and from measurements. I did not watch the video in motion or listen to the mix, so timing feel, the whip-pan, the
shake and the sound balance are unverified by eye and ear.

### What changed (the six original fixes)

1. **Brightness.** Dusk-blue gradient sky, two-tier stands that close at the corners, balcony front, roof with pale
   edge and a strip of lamps, plain colour-block boards (no text, no brands), a crowd in home red, brighter key and
   pitch. Mean luma (Rec.709, 8-bit) of the top 40 % of the frame, averaged over all 210 drawings:

   | | top 40 % | whole frame |
   |---|---|---|
   | round 2 video | 18.3 | 51.5 |
   | round 3 raw renders | 75.7 | 118.4 |
   | round 3 video (graded) | **61.2** | 106.3 |

   That is 3.3x round 2, a little over the 2-3x target. It still reads as a floodlit evening on the contact sheet
   (dark sky, lit pitch), but if it should come down, `--stand` (default 0.42) and the sky ramp in `dusk_world()` are
   the two dials; the grade's `SKY_BURN` already pulls the top of the frame back by up to 20 %.
2. **Captions.** The wide dark box is gone. Captions are two or three words at a time, bold white with a dark outline,
   the spoken word in yellow, one line centred at 80 % of the height (rectangle 77.4-82.6 %, inside 70-84 %).
   Composition does the clearing: every camera pins the ground at about 73.5 % and then shifts the lens so nothing
   protected sits lower than 75.2 %. `shots.py --check` now tests, for every drawing at both of its video frames, the
   ball, all boots (ankle, ball of foot, toe), heads, torso joints and the point of contact as circles against the
   chip rectangle (at its largest pop size) and the name-tag rectangles with an 8 px margin. Result: **CHECK OK, 0
   frames flagged**, lowest protected point 0.752 in every set-up. Legs between knee and ankle are not in the test.
3. **Build.** Clavicle width 0.84 -> 0.765 (about 9 % narrower), upper arm 0.84 -> 0.74, forearm 0.80 -> 0.72, neck
   0.90 -> 0.81, chest (spine_03) 0.89 -> 0.82, thigh 0.94 -> 0.855, calf 0.94 -> 0.89. Shirt weights are blurred at
   the hem and armpits and the shirt and shorts get a Corrective Smooth after the armature, which removes most of the
   jagged hem and the hard armpit crease. The collar front is still slightly ragged in the turnaround.
4. **Slide (2b).** The camera now crashes in as Keane goes to ground and ends nearly static, holding Haaland's size.
   The larger player fills 47-58 % of the frame for the whole set-up (round 2 dropped to 38-44 %), and Keane's joints
   stay inside the frame (checked every frame).
5. **Referee.** Feet are pinned by IK: slip is 1.9 cm per drawing at most (round 2: up to 11 cm). The arm dips before
   the card goes up, the pointing arm arrives later with a soft elbow and a dragging forearm, the head leads the turn.
6. **Identification.** Surname and number stay large on the backs. Lower-third name tags with a plain club-colour
   block: "ROY KEANE · MAN UNITED" (0.75-2.12 s, in the hook) and "ALFIE HAALAND · MAN CITY" (3.10-4.95 s).
   Weak point: Keane's tag appears in the hook beside Haaland's legs, because only Keane's boot is in that shot.
   **Crest slot:** each shirt has a plain shield in a lighter tone on the wearer's left chest. It is a second UV layer
   named `badge` on the shirt mesh (`lib.build_kit_templates`, position and size `BADGE_C`, `BADGE_W`, `BADGE_H`), read
   by the "CREST SLOT" block in `lib.toon()`. The placeholder mask is `assets/badge_shield.png`. To use a real crest
   later, pass a PNG path: `lib.make_figure(..., crest='path/to/crest.png')`; its own colours are then used. No real
   crest is on any shirt or on the set in this round.

Hard rules kept: featureless heads, no sponsors, generic stadium, no footage, no commercial music, CC0 assets only,
the "Illustration · not real footage" label, the same three voice lines and story beats.

### Render cost (measured)

- Final render: two processes, two threads each, 210 drawings at 720x1280. 1,119 s render wall, about 1,180 s from launch to
  finish including scene set-up: **5.3 s per unique frame (5.6 s with set-up)**; 10.65 s per frame per process. Inside the 4.6-6 s range.
- To stay in range I dropped Cycles samples from 8 to 6 (crops at 6 and even 4 samples were indistinguishable after
  denoising). At 8 samples the same scene measured about 14 s per process frame, i.e. 7 s per unique frame. Round 2's
  own scripts re-timed today under the same conditions: 10.0 s per process frame (5.0 s per unique frame).
- Another job was using the CPU for part of the session, so my A/B timings of individual additions are noisy
  (about +/- 2 s per process frame). Read the per-feature costs below as rough.
- Other steps: crowd bake about 1 min (once), `--check` about 1 min, composite 3 min, audio 10 s.
- **Estimate for a 35 s Reel** at this quality: 420 drawings x 5.3 s = 37 min render, plus about 6 min composite and
  2-3 min for bake, check and audio: **about 45-50 minutes** on four idle cores.

### Motion techniques: added and left out

Added, character: anticipation (crouch and lean before the run, drop before the slide, arm dip before the card);
eased starts (the run distance is the integral of an ease curve, the referee decelerates into his stand); follow-through
on the referee's pointing arm; head leads the referee's turn; body squash on the crouch and on the referee's plant.
Added, camera: speed ramp on the tackle (real time -> 0.42x -> hit stop -> real time); hit stop of two drawings at
contact and three in the hook, each with a three-frame flash, a short shake and a small punch-in; a whip-pan out of
the hook into the walk-up; slow push-in on every held set-up; seeded handheld drift on every camera.
Added, render/composite: a motion smear in `compose.py` on the run and the slide (horizontal blur where a drawing
differs from the previous one); a ground-dust streak, puffs and grass clods on the slide; chips pop in per word group.
Left out: **Cycles motion blur** (the staging is set per frame from Python, so there are no motion vectors, and
sub-frame rendering would roughly double the cost). **A strict 2-3 frame hold on every shot's strongest pose**: only
the two hit stops are true holds; elsewhere the handheld drift keeps the frame moving. **Shirt follow-through**: there
is no cloth simulation, so the kit does not settle after the body. Cost of this group: within timing noise, except
the smear, which adds about 0.1 s per video frame in the composite.

### The twelve techniques (3D column)

| # | Technique | Used | How | Cost impact |
|---|---|---|---|---|
| 1 | Colour script | yes | Key and rim colour and level per beat in `BEAT` (shots.py); matching grade per beat (grade.py) | none measurable |
| 2 | Parallax layers | yes | Foreground player in the hook and the over-the-shoulder shot, flags as a mid layer, stands behind; orbiting and crashing cameras | none |
| 3 | Atmospheric perspective | yes | Stand, crowd, flags mix towards sky colour with view depth in the shader (up to 28 %) | none measurable |
| 4 | Inverse kinematics | yes | Analytic two-bone leg solve; planted feet pinned where they touched down (walkers, run start, referee) | staging about 0.1 s per frame |
| 5 | Squash and stretch | partly | Ball stretches 1.3x for the one drawing after contact; body squash on crouch and plant (2-4 %) | none |
| 6 | Secondary motion | partly | Referee's forearm and hand drag behind the upper arm; wind flags. No cloth or hair | none |
| 7 | Procedural wind | yes | Plain red and white flags on the balcony fronts, seeded sine waves, one wind direction | negligible |
| 8 | Rim lighting | yes | One sun per shot aimed from behind the subject, 38 degrees off the camera axis (`set_rim`) | within noise |
| 9 | Volumetric light | weakly | Camera-facing beam billboards under the floodlight glows, no volume scatter. Barely visible at strength 0.16 | none measurable |
| 10 | Particle system | yes, hand-made | Seeded ballistic grass clods, soft puffs and dust streaks on the slide; not Blender's particle system | none |
| 11 | Hit stop | yes | Three drawings in the hook, two at the tackle, with flash, shake and punch-in in the composite | none |
| 12 | Bloom | yes | Compositor (compose.py), thresholded on the minimum channel at 0.935 so only the lamp strip, glows and white highlights bloom | composite only |

### Cinematic shots, hook, motion graphics and sound

- **Hook (0-2.33 s):** the film now opens on the tackle: low side-on close-up of boot and ball, fast push-in, slow
  motion easing into a hit stop at 1.92 s on "£5,000", flash, Keane's name tag, then a whip-pan into the walk-up.
- **Named shot and one move each:** hook = close-up, fast push-in; 1a = medium from behind, slow push-in; 1b =
  low-angle hero, orbiting track; 2a = over-the-shoulder with a rack focus from Haaland's back to Keane; 2b = low
  reverse, crash-in; 3 = low-angle hero, slow push-in.
- **Motion graphics:** animated lower-third name tags (wipe in with overshoot, wipe out); caption chips with a scale
  pop; the "£150,000" chip counts up from £5,000 and locks.
- **Sound (all made in code, plus the three unchanged Kokoro voice lines):** 21 events, listed in
  `work/audio3.json`: slide whoosh, riser, impact and sub drop on both hit stops, whip-pan whoosh, ticks for tags and
  the counter, footfalls, a speed-ramp "whoom", whistle, card sting, and a crowd made from filtered noise that swells
  into the tackle and after the card. The music bed builds (drone, heartbeat, plucks from the run, hats under the
  challenge) and cuts out on the hit. It ducks **11 dB** under the voice (bed -26 dBFS while the voice speaks, voice
  -20.7 dBFS). Measured on the final file: **-14.0 LUFS integrated, true peak -1.6 dBTP**.
- Not done from the always-on rules: real club crests and player photos. The brief for this test ruled out crests on
  shirts and set, and no photos were in scope.

### Colour grading

Applied in `compose.py` through `grade.py` as the last picture step, before chips, tags and the label are drawn, so
text is ungraded. Order: white balance and exposure -> gentle S-curve -> split tone -> saturation -> vignette, a
graduated burn on the top of the frame, fine grain. Club red and sky blue are masked out of the desaturation. The
hook and the slide are the same beat and share one grade. Settings (white balance r,g,b / exposure / S / saturation):

| Beat | Look | WB | Exp | S | Sat |
|---|---|---|---|---|---|
| tackle (hook, slide) | warm, hot | 1.015, 1.000, 0.975 | 1.00 | 0.20 | 1.04 |
| walk-up | cool, calm | 0.985, 1.000, 1.020 | 0.97 | 0.12 | 0.92 |
| run | warm tension | 1.010, 1.000, 0.985 | 0.99 | 0.17 | 0.98 |
| over the shoulder | cool blue | 0.990, 1.000, 1.012 | 0.98 | 0.15 | 0.95 |
| red card | cold, drained | 0.985, 1.000, 1.015 | 0.95 | 0.19 | 0.80 |

Split tones are cool shadows throughout, warm highlights on the tackle and run, cool on the card (exact values in
`grade.GRADES` and printed on `grade-before-after-v3.png`). Vignette 0.34 (floor 0.74), sky burn 0.80, grain 1.3/255.
Clipping in the graded picture before overlays: 0.000 % of pixels at 0, 0.023 % at 255.

### Procedural instancing

- One low-poly featureless supporter (a few dozen triangles) instanced on a seeded grid of seat quads
  over both tiers of all four stands: **16,681 instances**, each with its own height, lean, turn and a club-palette
  colour from Object Info > Random; a seeded minority stand. `--people 1` renders them live.
- The final render uses `--people 2` (default): the same instances are rendered once, square-on, into a 42 m tile per
  tier (1,111 instances in the tile, `work/crowd_lo.png`, `work/crowd_up.png`, made by `shots.py --bake-crowd`) and the
  tile repeats along the stands. I did this to protect the render budget. Live instances measured between no
  difference and about +1.3 s per unique frame in noisy A/B runs, so the saving is not proven; the cost of the baked
  version is zero per frame. What is lost: heads no longer break the top edge of a tier, and the tile repeats every
  42 m (not visible through the depth of field on the contact sheet).
- Not instanced: seats, ad-board panels (they are shader colour blocks) and grass tufts near the camera.

### PBR textures and planar reflections

- Principled materials, all procedural, no image textures: pitch (stripe mask, blade-scale and tuft bump, roughness
  lower on the mown stripe), ball (semi-gloss with a Voronoi panel bump), boots (dark glossy leather with a coat layer),
  ad boards (glossy, roughness 0.16, with a little emission so they read as lit boards).
- Left out: stand concrete, roof and seats stay flat emission (they are far, out of focus and unlit by design); the
  goal frame does not exist in the set; **no fabric weave on the kits**. The kits keep the toon shader with the ink
  outline: a weave bump under a toon threshold turns into speckle, and at 720p it is below a pixel.
- Planar reflections: damp patches on the pitch (roughness down by up to 0.42, stronger towards the touchlines) and
  the glossy boards. The effect is subtle in the final frames; the boots show it most.
- Render-time change for PBR: about +0.2 to +1 s per process frame in A/B runs, inside the timing noise.
- Emissive bloom: the lamp strip and floodlight glows bloom; the card does not glow at the hit stop.

### Remaining weak points

- Not watched in motion or listened to (see the scope note). The three flash frames at the tackle plus the flash
  through the cut to the referee may be too much white in a quarter of a second.
- Top-of-frame brightness is 3.3x round 2, above the 2-3x asked for.
- Keane's name tag in the hook sits beside Haaland's legs.
- Captions still paraphrase the voice in places ("was fined £5,000" for "gets fined five grand"), as in round 2.
- Planted-foot slip is not zero: up to 5.3 cm per drawing as Keane breaks into the run, 4.4 cm as he walks off in
  the last shot, 3.5 cm on Haaland at contact; 1.3 cm or less in the walks.
- The crowd is a repeating baked tile; stand structure is flat colour; no goal, dugouts or corner flags.
- The figure turnaround was rendered before the PBR boots were added, so it shows the old flat boots.
- Kits have no cloth motion; shirt collars are slightly ragged.
- `shots.py` has grown to about 1,600 lines with many command-line dials; it wants splitting before a full Reel.
