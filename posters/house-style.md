# Slate 01: house look for posters and cast images

Paste the style block at the top of every image prompt in the catalog. Then add the show block.

## Style block (use unchanged)

A real photographic streaming-series poster, NOT an illustration, NOT a painting, NOT a 3D render. Shot on ARRI Alexa with an 85mm lens, shallow depth of field, natural skin texture with visible pores, realistic Indian skin tones. Cast are strikingly attractive Indian actors with sharp defined jawlines and cheekbones, intelligent expressive eyes and confident poise; men well-groomed with light stubble or a trimmed beard, women with defined features and natural glam makeup. The only text on the poster is the title, the tagline and the name labels: no platform logo, no credits block, no release date, no other words. Adults only, fully clothed, no nudity.

## Show block (fill in per title)

- Title and genre
- Top two-thirds: setting, light, time of day; the lead pair with age, skin tone, costume, pose and what is between them
- Title text and tagline
- Bottom third: four photographic chest-up portrait cards with name labels, each with age and one costume note
- Colour grade

## Model

Figma `generate_image`, model `gpt-image-2.5-sunburst`, 1024 x 1820 (comes back as 864 x 1536).
The Gemini model in Figma (`gemini-3.1-flash-image`) drifted into an illustrated look; don't use it for posters.

## Heat

Heat comes from light, wet skin, closeness, eye contact and a slipping dupatta or pallu. No exposure.
Ad platforms reject exposed skin, and the shows would look like the apps the I&B ministry blocked.

## Look reference: Blackwood University sample (Indian version)

Target look for cast images and episode frames, taken from `BLACKWOOD UNIVERSITY_SAMPLE_170826.mp4`
(149 s, 9:16, 720 x 1280, 24 fps, about 75 shots at about 2 s each).
Keep the craft, recast it Indian. Paste after the style block for any frame or cast image:

> A frame grab from a prestige Indian streaming drama, vertical 9:16, photographed on a cinema camera
> with a 35-50mm lens and shallow depth of field. Motivated, natural light: real daylight outside,
> window light and warm practical lamps inside, low-key and moody at night. Natural, slightly muted
> grade with olive, slate and warm tungsten tones, deep soft shadows, fine grain. Real skin with pores,
> faint marks and flyaway hairs; minimal, believable makeup; emotion carried in the eyes.
> Unposed, mid-action, like a still from a Netflix series.

What makes the sample work, and what to copy:

- **One signature costume per character, never changed within an episode.** The heroine is always
  olive utility jacket, cream cable-knit, jeans, cross pendant; the rival always cropped cardigan and
  mini skirt; the male lead always a long black coat over a white collar. Give each Indian lead the
  same: one silhouette, one colour, one accessory.
- **Coverage, not posing.** Close-ups and extreme close-ups on faces, inserts on hands and props,
  over-the-shoulder dialogue, low angles on the antagonist, wide crowd shots for confrontations.
- **Story props carry the text.** Text appears only on in-world props (a sealed envelope, a letter,
  a gate sign), never as captions in the frame.
- **Faces are attractive but real.** Freckles, uneven skin, natural brows. Avoid glossy, airbrushed,
  "AI-perfect" faces.

Raakh (Mumbai docks, customs vs. a freight syndicate), Indian translation:

- **World:** Mumbai port at dawn and monsoon dusk, container stacks, gantry cranes, wet concrete,
  sodium lamps at night, customs office with tube lights and files.
- **Ira Sawant, signature look:** fitted plain khaki customs uniform shirt with plain epaulettes
  (no stars, no lettering), top button open, sleeves rolled, black belt, thin silver bangle,
  low bun loosening in the sea breeze.
- **Kabir Rane, signature look:** worn black leather jacket, fitted charcoal henley open at the throat,
  thin silver chain, messy short black hair, light stubble.

Tested 17 Dec 2026: Figma `gpt-image-2.5-sunburst` returns an illustrated look for these Indian
characters even as a single film still, so it cannot hit this reference. Use Higgsfield
(Seedream 5.5 for stills, Seedance 2.5 720p for video) or the Gemini API instead.

## Look and feel references, by show

Mood board only: borrow light, grade, framing and wardrobe. Never put an actor's name in a prompt
and never upload these frames as image references; the models copy faces, and every face on the
slate must be original. Pull 6-10 stills per reference from ShotDeck (paid) or FilmGrab (free).

| Show | References | Borrow |
| --- | --- | --- |
| Raakh | Sacred Games, Paatal Lok, Delhi Crime, Kohrra, Farzi | Mumbai grit and sodium-lit nights (Sacred Games); real uniforms and a muted grade (Paatal Lok); tube-lit offices, handheld (Delhi Crime); worn, attractive faces in desaturated fog (Kohrra); warm practical light for heat between the leads (Farzi) |
| Mafia Ki Bahu | Made in Heaven, Bombay Begums, Sacred Games | Red bridal fabric in warm tungsten interiors; intense close-ups on women; crime-family menace |
| Teen Raatein | Farzi, Kohrra, Made in Heaven | Night driving in practical light; tired faces; the red lehenga against a dark, wet road |
| Nagpur Express | Delhi Crime, Paatal Lok, Farzi | Train interiors in cold tube light; a contract killer played straight, no glamour lighting; slick tension in close-ups |
| Badle Ki Dulhan | Heeramandi, Made in Heaven, Bombay Begums | Candle-lit opulence and fabric for heat without exposure; maroon bridal saree in warm interiors; revenge played through the eyes |
| Punarjanam | Kohrra, Paatal Lok, Made in Heaven | Soft daylight in a conservation studio; muted, slightly haunted grade; a grounded cop in a leather jacket |
| Campus or young-adult titles | Class, Elite, Mismatched | The Indian version of the Blackwood sample: rich-vs-poor school coverage, uniforms, group confrontations (Class, Elite); natural daylight and Indian skin tones (Mismatched) |

## Limit

Text prompts alone cannot keep the same face across images. Every new poster recasts the leads.
For consistent faces, lock one face sheet per lead and feed it in as an image reference.
That needs a tool that takes reference images, such as Higgsfield or the Gemini API with a key.
Figma's generator does not take them.
