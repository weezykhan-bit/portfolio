ST-03 3D tackle recreation: style-template stage only (owner approval pending; no animation rendered yet).
Hosted Blender: Higgsfield 3D Jutsu project "ST-03 tackle recreation style templates"
  id 52815b90-7c50-4c3f-bbd8-b8a90e413915  (https://higgsfield.ai/3d-jutsu/52815b90-7c50-4c3f-bbd8-b8a90e413915)
  revision 2 = the posed contact-frame scene (two generic faceless mannequins built from ellipsoid primitives,
  keyframable limb objects parented as a hierarchy K_*/H_*; pitch, touchline, ball, dark backdrop, key sun + rim spot + fill,
  CAM_main 50 mm, ~5.5 m, low three-quarter from the blue player's front-right; EEVEE 540x960, 8 samples).
  Build code: scene_build.py (operations build-scene-01 + fix-shorts-02). Style renders are non-committing queries:
  render-BCE-04 (B clean, C papercraft, E tabletop), render-DE-02 (D toon + Freestyle), render-H-02 (H blueprint).
raw/  = the 540x960 renders pulled from those queries (B.png, C.png, D.png, E.png, H.png; *_v1/B2/C2 = earlier passes).
Framing into the 1080x1920 Reel layout: ../templates/work/compose.py
No names, numbers or likenesses on the 3D models; identification is the 2D overlay (name stickers + crests).

--- D2 revision (improved 3D toon still, owner leaning to D) ---
Revision history in the same Higgsfield project (older revisions stay recoverable there):
  revision 2 = fix-shorts-02  : ORIGINAL mannequin contact scene used for templates B/C/D/E/H (scene_build.py). Unchanged, recoverable.
  revision 3 = build-d2-03    : D2 rebuild (scene_build_d2.py). Wipes and rebuilds: tapered-capsule footballers (no ball
                                joints, short neck, broad shoulders, mitten hands, dark boots with cream sole plate), kit as
                                separate flat colours (red shirt/white shorts/black socks; sky shirt/white shorts/sky socks),
                                blank cream heads; new pose (red low lunge, near lead leg studs-to-knee; blue weight on near
                                right leg, arms flung); stylised stadium (dark stand + dot crowd, 2 floodlights, striped
                                pitch, touchline); skid mark + turf spray; camera from the near side, 34 mm, 0.58 m high,
                                4 deg dutch roll; toon emission shader (2-band ramp + crisp back rim) + Freestyle ink 2.6 px.
  revision 4 = tone-d2-04     : D2 tone pass only (crowd dots dimmed for low contrast); published D2.png from this revision.
  Pose/camera passes were run as non-committing queries first: q-d2-pass1, q-d2-pass2, q-d2-pass3 (= the committed pose).
raw/D2.png = revision 4 render (540x960, EEVEE, 8 samples). raw/D2_p1..p3.png = the three pose passes, D2_rev4.png = copy.
2D layer for D2 (compose.py look_D2): halftone dots in shadows, grain, floodlight bloom, speed lines, cut-paper dust
puffs at the slide, cut-paper star burst at the contact, stickers/labels/caption in the template positions.
Outputs: ../templates/D2-3d-toon.png, ../templates/D-vs-D2.png. No animation rendered; no mp4 touched.
