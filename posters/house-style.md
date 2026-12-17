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

## Limit

Text prompts alone cannot keep the same face across images. Every new poster recasts the leads.
For consistent faces, lock one face sheet per lead and feed it in as an image reference.
That needs a tool that takes reference images, such as Higgsfield or the Gemini API with a key.
Figma's generator does not take them.
