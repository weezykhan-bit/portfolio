# AI narration voice research (2026-12-05)

**Limits of this study.** Firecrawl ran out of credits on the first call, and page fetches to elevenlabs.io, nerdynav.com and tubefilter.com were blocked by the session network. Evidence comes from search-engine snippets of the URLs below, not full page reads. I found **no source naming the voice used by any specific football page, Indian or otherwise**, and no ElevenLabs "used by / clone count" figures. Treat usage rankings as weak.

## Ranked shortlist

1. **ElevenLabs "Brian"** (`nPczCjzI2devNBz1zQrb`, deep middle-aged American male) [3][4]
   - **Where it's used:** ElevenLabs lists it among its most popular social voices, without a rank [1].
   - **Cost and licence:** Starter is about $5–6 a month for about 30k credits (about 30 minutes) and includes a commercial licence. The free tier is not licensed for commercial use [5]. API access is available.
   - **Risk:** It is a recognisable stock voice.
2. **ElevenLabs "Adam"** (`pNInz6obpgDQGcFmaJgB`, American male) [3]
   - **Where it's used:** Kapwing reports a roughly 250k-follower Instagram account using Adam [6]. A forum thread calls it ubiquitous in "AI slop" videos [7]. ElevenLabs lists it among its popular voices [1].
   - **Usage rank (unverified):** A third-party directory ranks Adam #350 of about 9.3k by use [8].
   - **Cost and licence:** Same as Brian.
   - **Risk:** Highest "heard-it-before" risk of the five.
3. **ElevenLabs Indian-English / Hindi library voices**
   - **Names found:** Priya (young female, labelled for Shorts), Raghav (Hindi male, Reels/Shorts), Taksh (male, Reels/Shorts, ranked #103 of 1,265 Hindi voices) and Sia (Hinglish female) [9].
   - **Where it's used:** None found. Popularity comes from json2video's ranking, not ElevenLabs.
   - **Cost and licence:** Same plans as above.
   - **Risk:** These are community voices that can be changed or removed [3].
4. **Sarvam Bulbul v3** (Indian model, Hindi plus Indian-accent English, 11 languages)
   - **Cost:** About ₹30 per 10k characters, roughly ₹2–3 a minute [10].
   - **Where it's used:** None found.
   - **Licence:** Commercial terms not checked (**unverified**).
5. **Higgsfield TTS** (MCP `text2speech_v2`, which has an `elevenlabs` variant)
   - **Presets:** More than 100, with names like Marcus, Callum, Brooks and Harrison. No accent labels and no evidence of use on social media.
   - **Cost:** The quote for a 260-character football intro was **0.9 credits**. Nothing was generated.
   - **Licence:** Not checked.

**Not usable:**
- **Instagram built-in TTS** has few voices, all US-accented, and their names are not published [11].
- **CapCut** claims 200+ voices [12]. The names I searched for (Trickster, Narrator, Jessie) are **unverified**.

## What performs, and what the platforms require

- **Data:** There is no controlled data linking voice choice to retention. A single creator anecdote reports Shorts losing reach with an AI voice [13]. Kapwing saw almost no complaints about the voice, but viewers did complain about wrong facts [6].
- **Instagram:** Meta's help page gives "a reel narrated with a realistic AI-generated voiceover" as an example that may need the **AI info** label [14].
- **YouTube disclosure:** TTS narration alone does not need the altered-content disclosure. Cloning a real person's voice is the case that does [15][16].
- **YouTube monetisation:** The July 2026 "inauthentic content" update targets generic, repetitive and templated videos, not AI voice in itself [17][18].
- **Does a stock voice hurt?** A recognisable stock voice is not penalised by policy. It does feed the "templated" signal and viewer fatigue (inferred).

## Voice cloning (owner's own voice only)

| Clone type | Plan | Audio needed | Notes |
|---|---|---|---|
| Professional Voice Cloning (PVC) | Creator, about $22 a month | 30–180 minutes of clean, single-speaker audio | Voice-captcha check; you may only clone your own voice; training takes 3–6 hours [19][5] |
| Instant clone | Starter and up | Less audio (amount not checked) | Lower quality |

## Composio

ElevenLabs is available through Composio (`ELEVENLABS_TEXT_TO_SPEECH`), but there is no active connection. Composio's managed access is limited to 40 curated voice IDs, Multilingual v2 and 5k characters per call. Adam and Brian are in that set. Nothing was connected.

## Recommendation

Use **ElevenLabs Starter with a less common English narrator voice**, chosen by listening rather than defaulting to Adam or Brian. Turn on the Instagram AI info label. Then move to a **PVC of the owner's own voice** (Creator plan, about 30+ minutes recorded) as the brand's signature voice. This avoids stock-voice fatigue and is the strongest originality signal for YouTube. A/B test Indian-English against neutral English once the audience geography is confirmed.

## URLs
1. https://help.elevenlabs.io/hc/en-us/articles/19012226601233-What-voices-are-popular-on-TikTok-YouTube-and-social-media
2. (ElevenLabs faceless blog) https://elevenlabs.io/blog/the-5-best-ai-voices-for-youtube-automation-and-faceless-videos
3. https://elevenlabs.io/docs/voices/default-voices
4. https://wavespeed.ai/docs-api/elevenlabs/elevenlabs-voice-id
5. https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/ ; https://elevenlabs.io/pricing/api
6. https://www.kapwing.com/resources/we-grew-a-faceless-youtube-channel-to-1000-subscribers/
7. https://boards.straightdope.com/t/whats-up-with-this-ubiquitous-ai-voice/1020355
8. https://json2video.com/ai-voices/elevenlabs/male-voices/?page=4
9. https://json2video.com/ai-voices/elevenlabs/languages/hindi/
10. https://sarvam.ai/api-pricing
11. https://later.com/blog/instagram-reels-text-to-speech-feature/ ; https://help.Instagram.com/3544819209117630
12. https://www.capcut.com/tools/text-to-speech
13. https://www.blackhatworld.com/posts/21081211/
14. https://www.meta.com/help/artificial-intelligence/1783222608822690/
15. https://support.google.com/youtube/answer/14328491
16. https://www.nbcnews.com/tech/tech-news/youtube-says-will-require-creators-label-ai-content-rcna143937
17. https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/
18. https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
19. https://elevenlabs.io/docs/product-guides/voices/voice-cloning/professional-voice-cloning
