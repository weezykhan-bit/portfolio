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
