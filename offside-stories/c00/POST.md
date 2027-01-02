# C-00 post pack: Tottenham said no to Man City's reported £100m for Harry Kane

**Status:** made 2 Jan 2027 for review. Nothing has been posted, scheduled, committed or pushed. The queue CSV and the Google Sheet were not edited.
**Slot:** Sunday 3 January 2027, 13:12 IST (07:42 GMT), before Man City v Tottenham (16:30 GMT). Post before kick-off or not at all: the closing card names Sunday's fixture.
**Look:** lf20 kit in 9:16 (club-colour paper fields, real crests, drawn shirts with names, flipping fee boards, big captions). **Voice:** Kokoro `bm_george`, speed 1.14.

**Files** (in `offside-stories/c00/`; media is not in git except the cover, contact sheet and hook strip):
- `c00-ig.mp4`: FULL mix (voice, SFX, original code-made bed), no outro. 35.8 s, 1080x1920, 30 fps, 36.9 MB, -13.6 LUFS, true peak -2.7 dBTP. Instagram and Facebook.
- `c00-nomusic.mp4`: voice + SFX only, no outro, for an in-app sound (keep it about 10% under the voice). 35.8 s, 36.9 MB, -13.6 LUFS, -2.7 dBTP.
- `c00-yt.mp4`: FULL mix + `brand-kit/outro_s2.mp4`. 38.3 s, 28.3 MB, -13.7 LUFS, -2.5 dBTP. YouTube Shorts.
- `c00-cover.jpg`: £100m · NO · HARRY KANE · 2 YEARS LATER: SOLD, both crests, all inside the 4:5 centre crop.
- `c00-contact-sheet.png` (12 frames), `c00-hook-strip.png` (0, 0.5, 1.0, 1.5, 2.0, 3.0 s).
- `SCRIPT.md` (hooks, script, audit, colour script, shot list, timings), `FACTS.md` (sources, screen check, cuts, photo record).

## Instagram caption
Tottenham said no to Man City's reported £100m for Harry Kane. Two years later they sold him anyway.

Summer 2021: England's captain has told Spurs he wants to leave.
City's offer is reported at £100m. Reports say chairman Daniel Levy won't negotiate.
That August, City pay a reported £100m for Jack Grealish instead, a British record.
25 August 2021, Kane: "I will be staying at Tottenham this summer."

12 August 2023: Kane joins Bayern Munich for a reported initial €100m (about £86m) plus add-ons.
He leaves as Tottenham's record scorer, with 280 goals.

Right call in 2021, or the wrong one? Tell me below.
Send this to a Spurs fan.

Sources: BBC Sport, The Guardian, Sky Sports. All fees are as reported.
Not affiliated with Tottenham Hotspur, Manchester City, Bayern Munich or the Premier League. Crests shown for identification only. No match footage, no photos.
Narration uses a synthetic voice. Graphics and music are original.

#Tottenham #Spurs #ManCity #MCFC #HarryKane #FootballStories
·
harry kane man city 100m · tottenham reject man city kane bid · daniel levy harry kane · kane bayern munich transfer fee · jack grealish 100m · man city v tottenham

## First comment (Instagram and Facebook)
Spurs fans: would you have taken the reported £100m in 2021? Yes or no.

## Facebook caption
Tottenham said no to Man City's reported £100m for Harry Kane. Two years later they sold him anyway.

Summer 2021: Kane has told Spurs he wants to leave. City's offer is reported at £100m. Reports say Daniel Levy won't negotiate. City pay a reported £100m for Jack Grealish instead, and on 25 August Kane says: "I will be staying at Tottenham this summer."

August 2023: Kane joins Bayern Munich for a reported initial €100m (about £86m) plus add-ons, as Tottenham's record scorer with 280 goals.

Right call in 2021, or the wrong one?

Sources: BBC Sport, The Guardian, Sky Sports. All fees are as reported. Not affiliated with Tottenham Hotspur, Manchester City, Bayern Munich or the Premier League. Crests shown for identification only. Narration uses a synthetic voice.

## YouTube
- **Title (61 chars):** Tottenham said no to Man City's reported £100m for Harry Kane
- **Description:**
  Summer 2021: Man City's offer for Harry Kane is reported at £100m. Tottenham say no. Two years later he joins Bayern Munich for a reported initial €100m plus add-ons, as Tottenham's record scorer with 280 goals.

  Sources: BBC Sport, The Guardian, Sky Sports. All fees are as reported.
  Not affiliated with Tottenham Hotspur, Manchester City, Bayern Munich or the Premier League. Crests shown for identification only. No match footage, no photos.
  Narration uses a synthetic voice. Graphics and music are original.
  #Shorts #Tottenham #ManCity #HarryKane
- **Tags:** harry kane, tottenham, spurs, man city, manchester city, harry kane transfer, daniel levy, bayern munich, jack grealish, premier league, football stories, offside stories
- **Category:** 17 (Sports)
- **Altered or synthetic content:** Yes (synthetic narration voice)
- **Made for kids:** No

## Final script (as captioned; 93 spoken words, 35.8 s)

| # | Line | Starts (s) |
|---|---|---|
| 1 | Tottenham said no to Man City's reported £100m for Harry Kane. | 0.00 |
| 2 | Summer 2021. England's captain has told Spurs he wants to leave. | 5.22 |
| 3 | Reports say chairman Daniel Levy won't even negotiate. | 9.85 |
| 4 | That August, City pay a reported £100m for Jack Grealish. | 13.49 |
| 5 | And Kane says: "I will be staying at Tottenham this summer." | 17.46 |
| 6 | Here's the twist. | 20.63 |
| 7 | Two years later, Spurs sell him anyway. | 21.83 |
| 8 | To Bayern Munich. For a reported €100m up front. | 24.45 |
| 9 | He leaves as Tottenham's record scorer. 280 goals. | 28.81 |
| 10 | Send this to a Spurs fan. | 33.13 |

## Notes for whoever posts

1. **Listen once before posting.** No speech-to-text or playback was available here, so the voice was checked by phonemes only.
   Three names are respelled for the voice: Levy as "Leevy", Bayern as "Byern", Grealish as "Greelish". If one sounds wrong,
   change the spoken column in `lines.py` and rerun `gen_vo.py`, `build.py`, the render, `mix.py`, `mix.sh`.
2. **Re-check the fixture on the day** (date and that it is still on). The video states only "MAN CITY v TOTTENHAM · SUNDAY 3 JAN 2027".
3. **No photo.** A CC BY 2.0 Kane photo passed the licence check but could not be downloaded from this machine (FACTS.md section 5).
   The video uses a drawn KANE shirt and says NO PHOTOS. If the photo is added later, add "Photo: Brad Tutterow, CC BY 2.0, cropped"
   to each caption and remove "no photos".
4. **File size.** The two Instagram files are 36.9 MB, under the 40 MB limit but close to it.
5. Rebuild order: `gen_vo.py` (venv) → `gen_assets.py` → `build.py` (venv) → `hyperframes render --output body.mp4 --fps 30 --crf 20` → `mix.py` (venv) → `mix.sh` → `make_cover.py`.
