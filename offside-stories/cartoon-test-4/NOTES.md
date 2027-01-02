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
