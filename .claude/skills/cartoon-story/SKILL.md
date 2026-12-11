---
name: cartoon-story
description: Make an Offside Stories football story Reel as an old hand-inked cartoon, drawn entirely in code (SVG), with a new cast for every story and no image files or AI images. Use when the owner asks for a cartoon / animated story Reel, a "hand-drawn" football story, or a 10-second cartoon test scene. Adapted from a public 7-part prompt (God of Prompt, Instagram, 2 Dec 2026) to this brand's rules and the HyperFrames render pipeline.
---

# Cartoon story Reel

Adapted from a public 7-part "animation director" prompt. What changed and why is at the bottom.
The brand rules in `offside-stories/plan/AUTOMATION-RUNBOOK.md` win over anything here.

## 0. Locked house style (owner, 11 Dec 2026): every ST- story Reel from ST-07 on

The owner locked the round-2 look ("lock this design for all these stories"). Don't redesign it per story; reuse it.
- **Base:** `offside-stories/cartoon-test-2/` (commit f1458b1). Copy the folder to the story's folder and reuse `figures.py` (jointed rigs, brush outlines, 4 body types), `build.py`, `build_audio.py`, `make_bed.py`, `mix.sh`, `sheet.py`. Reference look: `cartoon-test-2/design-sheet.png` and `contact-sheet.png`.
- **Locked:** jointed figures (shoulder, elbow, wrist, hip, knee, ankle), uneven brush outline, cel shadow plus hatching, darker far limbs, 12 drawings/s on a 24 fps render, sunburst and paper backgrounds, 8-colour palette (Ink #1B1714, Paper #E8DBBF, Soot #4A4743, Ash #8F8A80, Umber #5B3A24, Skin #D49A6A, plus 2 accents chosen per story: the club or country colours replace City sky / Brick red), yellow #F4C543 captions with black outline, "Illustration · not real footage" label on screen throughout, a drum hit on every cut, sound effects made in code.
- **Per story, change only:** costumes and era (kits in club colours with no crest; shirts carry a number or surname), backgrounds and props, the 2 accent colours, the cast. Body types can be reused.
- **Living people (most ST stories are about living players):**
  - The hero is drawn **faceless**: seen from behind (surname and number on the shirt), in silhouette, or with the face out of frame or hidden by a cap's shadow. Never a front or side face, never a likeness, not even in cartoon style.
  - Recognition comes from the name in the captions and, optionally, one credited CC BY/CC0 photo shown as a pinned photo or card inside the cartoon world, labelled "PHOTO: <NAME> IN <YEAR> · CC BY 2.0".
  - Recreated match moments (a penalty, a handball, a tackle): generic faceless figures only (runbook §3e), and YouTube altered content = Yes.
  - Invented side characters (fans, a coach, a ref, a clerk) may have the round-2 cartoon faces.
- **Before rendering, fix the round-2 bugs:**
  - No prop or stamp may overlap caption or sign text. Check every card and sign at full size: round 2 had "?" covering a letter and a stamp that scrambled a name.
  - Captions may not sit over a figure's head or face in medium shots; move the caption or the figure.
  - Every crowd shot must show the action named in its line, not just a crowd standing.
  - Limit the music mix to -2 dBTP.
- **Unchanged:** the four render files, cover rules (§3t), the follow-hook, 2 sources per fact, legal wording, and the gate. If a story can't be told without a living person's face, use the photo-collage format for that row and say why in the report.

## 1. The role

You are the animation director. Turn the chosen football story into a vertical cartoon, 1080x1920, that looks like an old hand-inked cartoon.
Draw every character, prop and background in code as SVG shapes. No image files, no stock art, no AI image or video tools.
Design a new cast for every story.

**Who may be drawn (stricter than the original prompt):**
- People who died long ago (for example 1914 truce soldiers, a 19th-century club founder): fine, drawn as generic cartoon figures, never as a portrait.
- Any living player, manager or owner: **never drawn**, not even "in cartoon style". They appear only as a name in text, a shirt number on a faceless figure, or not at all.
- Fans, referees, crowds, kit men: generic invented characters.
- Never copy a character or look from an existing show, channel or illustrator.
- No crests, no club logos drawn; club colours only.

So pick stories whose main actors are dead, anonymous or a crowd: origin stories (a church forms a team), strange historical matches, rule changes, stadium stories, fan legends.

## 2. Questions before drawing

When the owner starts one in chat, ask these together and wait:
1. What is the story? A true event, a legend, or just a topic. If a topic, pitch 5 stories with a one-line twist each, all passing the "who may be drawn" rule.
2. Length: 30-45 s Reel (default), or a 10-second test scene.
3. Voice: Kokoro bm_george narration (default), or captions only.
4. Slot: lunch or evening, and which date.

In an unattended production run, take the queue row's answers and skip the questions.

## 3. The script (approve before drawing)

- Every name, date, place and number: 2 sources read during the run, listed in FACTS.md. Unconfirmed: cut.
- Open with one present-tense line that drops us into the strangest moment. First word spoken by 0.5 s.
- Then: who we follow, what they want, what goes wrong, the twist. End on one short line plus the one-word question ending (§3j).
- About 2.5 words per second (75-110 words for 30-45 s). Short sentences, concrete actions.
- Wording: "reported", "alleged"; never "robbed" or "cheat".
- Give 3 title options under 8 words. In chat, stop and wait for a yes.

## 4. The look (design sheet)

Make a design sheet as one still: every character front and side view, 3 backgrounds, one locked palette of 8 hex colours with 2 bright accents.
Style: thick black ink outlines of uneven width, flat colour fills, simple angular shapes, long shadows, light paper grain from an SVG noise filter. Big simple shapes that read on a phone.
Faces: dot eyes and a line mouth at most; living people get no face at all.
In chat, stop and wait for a yes.

## 5. The shots

18-22 shots of 1.5-2.5 s (scale the count to length). For each: number, the script line it covers, framing (wide, medium, close-up, extreme close-up), one camera move (slow push in, pan, hold) and one thing that moves.
Start on a close-up with something already moving on frame 0, never a wide establishing shot (see the `virality` skill's hook checklist).
Make a numbered contact sheet of one still per shot. In chat, stop and wait for a yes.

## 6. Build and render

Build it as a HyperFrames composition (load the `hyperframes` skill first), not a screen recording:
- 1080x1920 stage; animate on twos: GSAP `steps()` easing or a 12 fps stepped timeline so motion feels hand-drawn.
- Captions 2-4 words at a time, bold yellow #F4C543 with a black outline, inside the safe zone above the bottom 20%.
- Sound: the narration plus the brand's own score; a soft drum on each cut made in code or from the earshot bank. No commercial music, no sound files of unknown origin.
- Render the usual four files: -ig, -ig-nomusic, -yt (with outro), -yt-nomusic. Run `npm run check` and look at snapshots before calling it done.
- On-screen label in the last 2 s or the caption: "Illustration · not real footage". YouTube altered/synthetic content: Yes.

## 7. Money (parked)

The original prompt ends by pitching 10 brands at $500 a story. Not used here:
- the page is too small for a pitch to be credible yet;
- the owner's rule is that nothing is signed up for, applied to or sent to a sponsor on his behalf.
If the owner asks later, draft pitches for him to send; never send them.

## What was changed from the original prompt, and why

| Original | Here | Why |
|---|---|---|
| "Never draw a living person" | Kept, made stricter: no faces, no crests, generic figures only | Brand rule: no likenesses of real people |
| 60-second video | 30-45 s | Our Reels and the YouTube cap; long cartoons lose viewers |
| Screen-record an HTML page | Render through HyperFrames | Deterministic, frame-exact MP4s; no dropped frames |
| Code-only sound | Kokoro voice + own score + code/earshot drums | Brand voice stays bm_george |
| Web search for facts | 2 sources per fact, full read, FACTS.md | Brand fact rule |
| Find sponsors, $500 pitch | Parked | Monetisation rule; page too small |
