---
name: motion-techniques
description: The twelve motion and look techniques the Offside Stories owner wants in every football video (colour script, parallax, atmospheric perspective, inverse kinematics, squash and stretch, secondary motion, procedural wind, rim lighting, volumetric light, particles, hit stop, bloom). Use before building or reviewing any Reel, 3D (Blender) or 2D (HyperFrames collage, tactical, match explained).
---

# Motion techniques for Offside Stories

Owner instruction, 2 Jan 2027: apply these in all football videos, 3D and 2D, tactical included.
Read this before building. For Blender work also read the sibling skills `blender-animation`,
`blender-lighting`, `blender-rendering`, `blender-cameras` and `animation-quality-gate`.

Two limits that do not move: everything must be deterministic (no Math.random, no Date.now;
use seeded noise) and, in HyperFrames, seek-safe on the GSAP timeline. Render on CPU only, so
prefer the cheap version of each effect and say what it cost.

| # | Technique | 3D (Blender / bpy, Cycles CPU) | 2D (HyperFrames: collage, tactical, match explained) |
|---|---|---|---|
| 1 | Colour script | One palette per story beat, written down before building: calm (cool, low contrast), tension (club colours, harder contrast), impact (red/white flash), aftermath (desaturated). Drive world colour, key-light colour and a final colour-balance node per shot. | Same beats as background field colour plus a full-frame tint layer that changes per scene. Put the beat list in SCRIPT.md next to the script. |
| 2 | Parallax layers | Real depth: foreground element (ad board, corner flag, shoulder) close to lens, subject, far stand. Move the camera sideways a little in every shot. | At least three layers (background field, paper/pitch layer, foreground stickers) translating at different rates under one slow camera drift: 0.3x, 1x, 1.6x. |
| 3 | Atmospheric perspective | Far objects lighter, bluer, lower contrast: mist pass or a depth-based mix to the sky colour in the compositor; stronger depth of field on the far stand. | Back layers lighter, less saturated and slightly blurred (CSS filter on the layer, fixed value, not animated per frame). |
| 4 | Inverse kinematics | IK constraints on both legs (foot targets pinned to the ground while planted, so feet never slide) and on the arm for pointing/holding (referee card). Pole targets for knees and elbows. Check planted-foot slip per frame. | For jointed 2D figures, solve two-bone limbs from the hand/foot target (law of cosines) rather than rotating joints by hand. Not used where there is no figure. |
| 5 | Squash and stretch | Ball squashes on bounce and stretches along its velocity; a small scale stretch on the body along the run direction on launch, squash on landing (keep volume: scale the other axes inversely). Never on the head alone. | Every landing label, crest and number: stretch on the way in, squash on impact, settle (scaleX/scaleY with back or elastic ease). Ball and score digits too. |
| 6 | Secondary motion | Shirt hem, shorts, hair and arms lag the torso by 2-4 frames and overshoot; the head settles after the body stops; net and corner flags react. | Attached pieces lag: tape corners, torn-paper edges, stamps rocking after a slam, shirt sleeves swinging, caption chips trailing the camera move. |
| 7 | Procedural wind | Seeded noise driving corner flags, net, shirt hem, grass tips and crowd banners; same direction for everything in a shot. | Seeded sine/noise on paper edges, flags and confetti: low amplitude, one direction per scene, computed from timeline time only. |
| 8 | Rim lighting | A back/side light per hero (club-colour tint allowed) so the silhouette separates from the stand; check the outline reads at thumbnail size. | Light edge on the hero cut-out: an offset lighter duplicate or drop-shadow with a light colour on the side facing the "floodlight". |
| 9 | Volumetric light | Floodlight cones. Real volume scatter is expensive on CPU: use cone meshes with a gradient emission/transparent shader, or a compositor glare/sun-beams pass. Report the cost. | Soft gradient light shafts from the top corners with low opacity, slowly rotating a few degrees. |
| 10 | Particle system | Grass clods and dust on slides and shots, breath/mist in cold scenes, confetti on wins, rain where the match had it. Seeded, a few dozen particles, short life. | Seeded particle sprites: paper scraps on a slam, chalk dust on tactical arrows, confetti on a result, sparks on a red card. Positions computed from time and index. |
| 11 | Hit stop | At contact (tackle, shot, card): hold 2-4 frames, flash, short camera shake, then resume, ideally into a speed ramp. Audio hit on the same frame. | Same: freeze the scene timeline for 2-4 frames on the key number or result, scale punch, flash, shake, sound hit. At most three per Reel. |
| 12 | Bloom | Compositor glare (bloom/fog glow) on floodlights, the white of kits and the flash frames. Keep it under control: it must not wash out shirt names. | Soft glow on the brightest elements (score, flash, floodlights): a blurred duplicate at low opacity. Never on body text. |

## Tactical and match-explained videos

These are diagrams, so figures are dots, arrows and zones, but the list still applies:
colour script by phase (build-up, press, break, goal), parallax between pitch, markers and labels,
squash and stretch on player markers when they start and stop, secondary motion on arrow heads and
trails, chalk-dust particles as arrows draw, hit stop and bloom on the decisive pass or shot,
atmospheric fade on the half of the pitch not in play.

## Review checklist (before rendering, and again on the contact sheet)

- Is the colour script written down, and does each beat look different on the contact sheet?
- Can you name the three depth layers in every shot?
- Do planted feet stay planted (3D)? Is anything sliding?
- Does every landing element overshoot and settle? Does anything start or stop linearly?
- Is there one clear hit stop on the main moment, with sound on the same frame?
- Is the hero separated from the background by a rim light or light edge?
- Is text still readable where bloom, haze or particles are near it?
- List which of the twelve were used and which were left out, with the reason and the render cost.

## Cinematic shots, visual hooks, motion graphics and sound (owner, 2 Jan 2027)

The owner wants every video to look premium. On top of the twelve techniques:

**Shot language.** Plan a shot list before building, with a size and a move for each line of script:
establishing wide, hero low angle, over-the-shoulder, close-up on the detail (boot, ball, card, number),
top-down for tactics. Use one deliberate camera move per shot: push-in, pull-back reveal, orbit, crane up,
whip-pan, rack focus. Never a locked-off frame; never two moves fighting each other. Shallow depth of field
on close shots. Letterbox bars are allowed for the hook shot only.

**Visual hook shot (first 1.5 s).** Open on the most dramatic image of the story, not the start of it:
the ball already in flight, the card already up, the score already flipping. Fast push-in or snap zoom,
a hit stop on the claim word, crests and the player's name on screen in the first frame.

**Motion graphics.** Kinetic type on the key words, animated lower-third name tags, crest stingers,
score bugs that flip, stat counters that race and lock, map/timeline wipes for dates, line-draw arrows
for movement, match-cut transitions on shape or colour. One graphic idea per line, not three.

**Sound.** Every visual event has a sound on the same frame: whoosh on whip-pans and wipes, impact on
landings and hit stops, riser into the twist, sub drop on the payoff, crowd swell under the stadium
shots, paper and stamp foley for collage. Music bed (BGM) follows the colour script: sparse under the
set-up, building into the twist, out or down for the last line. Duck the bed about 10-12 dB under the
voice; target about -14 LUFS integrated, true peak under -1 dBTP.
Music and effects must be original (code-made) or CC0 / public domain with the source recorded. No
commercial tracks, no broadcast or crowd recordings from real matches.

## Colour grading (owner, 2 Jan 2027)

Every video gets a final grade as the last picture step, after compositing and before captions and
labels are added (text, crests and the "Illustration" label are never graded: club colours must stay true).

- Order: balance (white point, exposure) -> contrast curve (gentle S, keep shadow detail) -> look
  (split tone: cool shadows, warm highlights for floodlit scenes; follow the colour script per beat) ->
  saturation (club reds and sky blues stay clean, everything else slightly muted) -> vignette and fine grain.
- One grade per beat, matched across cuts inside a beat so shots do not jump.
- 3D: do it in the Blender compositor (Color Balance, RGB Curves, Hue/Saturation, Glare, Lens
  Distortion off) or in compose.py; render with the Standard or AgX view transform and grade from there.
- 2D (HyperFrames): one full-frame grade layer per scene above the artwork and below the captions
  (blend-mode tint plus a fixed CSS filter on the scene container; never animate the filter per frame).
  For real footage or photos, use the canonical treatments in the `media-use` skill's
  references/media-treatments.md rather than improvising filters.
- Check: skin and kit colours look right, blacks are not crushed, whites are not clipped (no large
  areas at 0 or 255), captions still pass contrast, and the cover matches the graded video.
- Show a before/after frame pair for each beat in the report.

## Procedural instancing (owner, 2 Jan 2027)

Build repeated things once and scatter instances, with seeded variation, instead of modelling or
placing each copy.

- 3D: crowd (a few low-poly seated/standing figures instanced over the stand tiers with Geometry Nodes
  or collection instances; seeded variation in colour within the club palette, height, rotation, and a
  small offset bounce for celebration), seats, grass tufts near the camera, floodlight banks, ad-board
  panels, confetti. Instances share mesh data, so memory and render cost stay low; keep far instances
  very simple and let depth of field do the rest. No real faces, no real sponsor names.
- 2D (HyperFrames): one component (a crowd dot, a paper scrap, a pitch marker, a stat tile) repeated
  from a seeded layout function, with per-instance delay, scale and hue offsets computed from the index.
  Use it for crowds, confetti, formation markers in tactical videos, and stat grids.
- Always seeded and deterministic; report instance counts and the render cost.

## PBR textures (owner, 2 Jan 2027)

Give surfaces physically based materials (base colour, roughness, normal/bump, and metallic where it
applies) so they catch light like the real thing.

- 3D: Principled BSDF on the set and props first: grass (stripe mask + blade-scale normal + roughness
  variation), ball (panel normal map, semi-gloss), kit fabric (fine weave normal, high roughness, slight
  sheen), boots (leather, lower roughness), goal frame and ad boards (painted metal/plastic), stand
  concrete and seats. Prefer procedural textures made in the shader (seeded noise, Voronoi, brick/wave)
  so nothing needs downloading; if image textures are used they must be CC0 (for example ambientCG or
  Poly Haven) with the source recorded. Texture resolution 1K-2K is enough at Reel size.
- Keep the chosen look coherent: for the figure test, "stylised PBR" means Principled materials with
  the ink outline kept and faces still featureless. Do not mix flat toon figures with a photoreal set.
- 2D (HyperFrames): the equivalent is material texture on the layers: paper fibre, print halftone,
  fabric weave on shirts, chalk on tactical boards, with a soft light-direction shading that matches
  the scene's rim light. Fixed textures, not animated noise.
- Report the render-time change: PBR with bump and extra bounces costs more on CPU.

## Planar reflections (owner, 2 Jan 2027)

Reflections on flat surfaces: a rain-wet pitch or touchline, glossy ad boards, a trophy plinth, a
dressing-room floor.

- 3D: we render with Cycles, which ray-traces reflections, so no reflection-plane probe is needed
  (that is an EEVEE feature). Lower the roughness of the flat surface where the story calls for it
  (wet-pitch mask with puddle noise, glossy boards) and keep a bright source in the reflected direction
  (floodlights, kit colours). Use it with intent: rain scenes, night games, hero low angles. Costs a
  little more noise; report it.
- 2D (HyperFrames): a flipped, faded, slightly blurred copy of the hero element under a "floor" line,
  with a gradient mask, for covers, score reveals and trophy shots. Static transform, not per-frame.
- Do not put reflections under body text.

## Emissive bloom (owner, 2 Jan 2027)

An extension of bloom (#12): the glow comes from surfaces that emit light, not from a blanket filter.
Give floodlight banks, the scoreboard, LED ad boards, the referee's card at the hit stop and the key
number or score an emission strength above 1 (3D: Emission on the Principled BSDF, then the compositor
Glare node with a threshold so only emitters bloom; 2D: a bright element plus a blurred, additive
duplicate). Threshold it so kits, skin and text do not glow. One or two emitters per shot.
