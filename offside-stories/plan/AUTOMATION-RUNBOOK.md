# Offside Stories: daily automation runbook

> **Strategy changed on 29 Nov 2026** (`plan/CHANNEL-STRATEGY.md`, research in `plan/research/`). The channel now makes one documentary every two weeks about the money, rules and collapses behind football, plus three Shorts cut from each. Where an older section below conflicts with this box, this box wins:
> - **Retired topics, never post:** Vardy, Leicester 5000–1, Istanbul 2005, Greece 2004, Barça 6–1 and other "famous comebacks", and "greatest underdogs" lists.
> - **Shorts come from three sources only:** (a) cut from a published or scripted long-form, (b) the **weekly news Short** (`news-short` rows, every Monday), or (c) the **"Explained" Short** (`explained-short` rows, alternate Wednesdays from 9 Dec): one real search phrase answered in 25 s, 2+ sources read that day, same craft rules as news Shorts. It tells this week's football story through a pillar: money, rules or decisions, never a plain match preview or recap. Data from 27–29 Nov: the two topical Reels (derby 1,385 views, Man United 542) beat every history Reel (131–447). The old match-day slot (§0b) is off except the M-01..M-04 test rows (5–13 Dec, origin/money angle only).
> - **Shorts craft rules (from the 29 Nov audit):** the claim on screen at full size in frame 1, already moving, with no logo and no build-up. A cut every ~1.5 s. **20–25 s for history Shorts**, at most 30 s for news. The Vardy Reel had the best share rate (5.5 per 100 reached) but lost viewers at 4.8 s, so openings are the bottleneck, not ideas.
> - **Carousels earn saves** (0–3 saves per Reel so far). End every carousel with a reason to save it.
> - **Rows with `produce_date` = `owner-session` are never produced or published by the automation.** These are long-forms and teaser Shorts. Three days before their `publish_date`, push a reminder ("LF-01 Bosman due Sunday: script, record, review"). On the date, if it isn't live, report it as missing and post nothing.
> - **Shorts cut from a long-form (R-x1..3) are skipped** if that long-form isn't live yet. Report it.
> - **`review` rows:** pull YouTube Studio numbers for the long-forms (CTR, average view duration, views), write a report and push it. Change nothing.

A scheduled session follows this every day at 15:12 IST. It makes whatever is due and posts it. Nothing else.

## 0. Setup (every run starts on a fresh machine)
1. Repo: `weezykhan-bit/portfolio`, branch `claude/ecstatic-albattani-4t1ykb`. Fetch it and work from `offside-stories/`. Media (mp4, wav) is not in git; rebuild what you need.
2. Voice: `python3 -m venv .venv && .venv/bin/pip install kokoro-onnx soundfile numpy scipy`, then `export HYPERFRAMES_PYTHON=$PWD/.venv/bin/python`. Kokoro downloads its model from GitHub on the first `tts` call. Voice `bm_george`. Respell names in `say` (see existing `vo/script.json` and `lf01/lines.py` for examples).
3. HyperFrames launcher: `node .claude/skills/hyperframes/scripts/plugin-cli.mjs` (from the repo root). Read the `/hyperframes` skill before building.
4. Composio session for app tools. Accounts: Instagram `instagram_relot-ashlar` (IG user 29163511996645815); Facebook `facebook_filago-ens` (Page 1467859606408300); YouTube `offside-stories-channel` (`youtube_gradin-dreamt`). **Never** use the YouTube account aliased `offside-stories` (`youtube_alette-honker`): that is the owner's personal channel. Before any YouTube upload, call YOUTUBE_LIST_CHANNELS mine=true on `offside-stories-channel` and confirm the ID is exactly `UCbvyLTr4LrLwn1Pwufrq0DA`; if not, upload nothing.

## 0b. Match-day slot (TEST ON for rows M-01..M-04, 5–13 Dec; otherwise OFF)
**Test rule (1 Dec IG research):** the Reel must tell an origin, money or rules story about the two clubs (the derby Reel's "Liverpool only exists because of Everton" angle), not a plain preview. Same craft rules as news Shorts: claim in frame 1, ≤30 s, captions burned in, caption ends "Send this to a [club] fan".
Rows with format `match-day` have no fixed topic. On that date: find the biggest Premier League / Champions League fixture of the day (or the most talked-about result of the last 24 h) with firecrawl search (2+ sources), then make a 25–35 s Reel: a **preview** if kick-off is still ≥2 h away (stay neutral on who wins; head-to-head, form, one origin/history fact), otherwise a **reaction** with the key numbers. Never post a preview after kick-off. No betting odds.

## 1. Decide what is due
Read `plan/content-queue.csv` (today = IST date).
- **Publish** rows where `publish_date` is today, or up to 2 days overdue **and not already live**.
- **Produce** long-forms where `produce_date` is today (render the day before; see §3).
- "Already live" is decided from the platforms, not from git: list the latest IG media (INSTAGRAM_GET_IG_USER_MEDIA), latest YouTube uploads, and latest Facebook Page posts, and match on topic/title. If it is already live, skip it. This prevents duplicates.
- Nothing due → stop and report "nothing due".

## 2. Facts (the hard rule)
- Every claim needs a source you actually read in this run (Wikipedia match/season pages, club sites, UEFA/FIFA/Premier League, major outlets). Write them into `<project>/FACTS.md`.
- Transfer fees say "reported". Quotes only if you find the exact wording in a reliable source; otherwise paraphrase without quote marks.
- If a fact cannot be confirmed, cut it. A shorter video is fine; an invented fact is not.
- Sensitive topics (Escobar, Karius, Eriksen, Vichai): no jokes, no polls, no sound-effect hits on death or injury, muted music.

## 3. Formats
**Long-form (YouTube, 8–10 min from 1 Dec (8 min allows mid-roll ads) until average watched passes 35%; was 15–30 min; 1920×1080; produced only in an owner session, see the top box)**: state the stakes and the stance in the first 60 s; three acts (rise, the decision that broke it, the cost and aftermath) with a cliffhanger before each; title in the "How X did Y" pattern, under 60 characters, with a number where possible; thumbnail with one crest or face, one number and at most three words; pinned comment asking which club to cover next. **Demand test before scripting:** search YouTube for the topic sorted by views. Note the top 3 videos and the best version from the last 12 months in `<project>/DEMAND.md`. If a definitive version above 300K exists from the last 12 months, change the angle or the topic. Older notes for the 8–10 min format: copy the `lf01/` pipeline: `lines.py` → `gen_vo.py` → `build.py` (scene per beat; chapter cards; cold open; brand sign-off) → `check` → snapshot review of ~12 moments → render → `mix.py` (underscore + SFX) → mux → `ffmpeg` small copy (crf 23) for hosting. Also make SRT, chapters, a 1280×720 thumbnail and a 1080×1920 cover.
- Produce on `produce_date`: upload to YouTube as **private** with title/description/tags/category 17, upload the SRT if a captions tool exists, and schedule the Facebook native upload with FACEBOOK_CREATE_VIDEO_POST (`published=false`, `scheduled_publish_time` = publish_date 18:00 IST).
- On `publish_date`: switch the YouTube video to **public**. Confirm the Facebook post went live.
**Reel / Short (9:16, 40–60 s)**: cut from that long-form's script and graphics: re-lay the scenes to 1080×1920 (see ep003 for the vertical system), with its own 6–8 shots, its own hook line in the first 2 s, and burned-in captions. Post as an Instagram Reel (share_to_feed=true, cover_url), as a YouTube Short (same file, title ends "#Shorts") and **directly to the Facebook Page** with FACEBOOK_CREATE_VIDEO_POST (file_url = the GitHub raw link, title + caption; Facebook version of the caption says "Follow Offside Stories for the next story." instead of the @handle). Instagram auto-share to Facebook should be OFF; the owner shared Ep005 from Instagram on 29 Nov, so always run the Facebook duplicate check before posting.
**Instagram carousel (1080×1350, 6–8 slides)**: render slides as HyperFrames snapshots; host on GitHub raw; INSTAGRAM_CREATE_CAROUSEL_CONTAINER with `child_image_urls`; publish. Last slide: "Full stories on YouTube, link in bio". Then post the same slides to the Facebook Page directly as a multi-photo post (find the Facebook photo/multi-photo post tool with COMPOSIO_SEARCH_TOOLS; host images on GitHub raw), with the Facebook version of the caption.

Brand: black #0A0A0A, off-white #F5F5F0, yellow #FFE600, red #E10600; League Gothic + Inter; sign-off "OFFSIDE STORIES · Beyond the 90 minutes." No match footage, no broadcast audio, no AI-generated faces of real people. Photos: only CC BY / CC0 / public domain from Wikimedia Commons (never CC BY-SA), credited; if Commons rate-limits this machine, use graphic panels instead.

## 3b. Brand kit (same on every video — mandatory)
Files in `offside-stories/brand-kit/` (pre-rendered MP4s with sound; source HTML alongside):
- **Shorts / Reels (from 29 Nov, based on our Instagram data: viewers leave at ~12 s):** total length **25–35 s** including outro. Structure: payoff/shock number on screen within the first 3 s; new visual every 1.5–2 s; 3 story beats max; final line = one-word question. NO logo intro. End with **`outro_s2.mp4`** (2.5 s: logo + FOLLOW + "Follow Offside Stories"). `outro_short.mp4` (5.6 s) is retired for Shorts. Cut the episode at the start of its brand scene, re-encode both to 1080×1920 30 fps AAC 48 kHz stereo, concat.
- **Long-form:** cold open first, then **`intro_long.mp4`** (2.6 s logo sting) before Chapter 1; end with **`outro_long.mp4`** (10 s; leaves space on the right for YouTube end-screen elements — set the end screen to cover its last 8 s).
- **Music bed** on every video: original procedural score (see `md01/music.py` for Shorts, `lf01/mix.py` for long-form), ducked ~11 dB under the voice, dropping out for 1 s before the final question. Never commercial music.
- **Hooks:** pick the opening line from `plan/HOOKS.md` and pass its **triple hook** check (context in the first three words, lean, a TRUE snapback); the first frame must already show the hook text. Where a queue row has a `HOOK (triple)` draft, use it only if every fact in it is verified that day; otherwise rewrite.

## 3c. Audio and trending sounds (from 29 Nov)
The APIs cannot attach Instagram/YouTube library or trending music, and baking a commercial song into the file triggers muting/Content ID claims. So every Short/Reel is delivered in **two versions**:
- **FULL** = voice + SFX + our original procedural score (ducked ~11 dB under the voice). Post this to **Facebook immediately** (FACEBOOK_CREATE_VIDEO_POST).
- **NOMUSIC** = voice + SFX only (same picture, same outro). Do **not** post it yourself to Instagram or YouTube. Instead, in the session report: send the NOMUSIC file to the owner with SendUserFile (status "proactive", display "attach"), plus a push notification, the ready-to-paste Instagram caption and YouTube title/description, and **3 trending-sound suggestions**: search the web (firecrawl) for this week's published "trending Instagram Reels audio" / "trending YouTube Shorts sounds" lists, prefer instrumental or chant-style tracks that suit football, and list title + artist + source link. Tell the owner: set the track to about 10% so the voice stays clear, turn on the AI label, and post.
- **Fallback:** a second scheduled run at 19:23 IST checks Instagram and YouTube for today's due items. If either is still missing, it posts the **FULL** version there (Instagram with `audio_name` = "Offside Stories – Original Score"; YouTube Short as usual), once, after re-checking that nothing was posted in the meantime.
- Long-form: the FULL version only (YouTube + Facebook); no trending audio on long-form.
- Never download, rip or bake in commercial music. Never use a track the owner didn't pick inside the app.

## 3d. Visual template v2 (from 29 Nov, Ep005): a baseline, not a copy
YouTube does not monetise "templated or repetitive" channels, so **vary each video's layout, palette accent and scene order**, and give every long-form its own visual motif (e.g. contract paper for Bosman, ledger and debt figures for Napoli). The building blocks come from `ep005/build.py`, which uses HyperFrames registry items (install with `hyperframes add <name>`), restyled to the brand:
- **Captions: `caption-highlight` style.** One to three words per group, uppercase Inter 900, 64 px, at top 1180 px (inside the Instagram safe zone). The spoken word gets a yellow pill; on yellow scenes, invert it to a black pill with yellow text.
- **Big numbers: `number-wheel`.** Rolling digits that land on the voice cue (150–1, scores, league positions). Remove its `translateY(0em)` CSS, or GSAP will conflict.
- **Name cards: `lt-kicker-name`.** A yellow kicker tag drops in, the League Gothic name slams up, and a baseline draws. Hide the kicker with `yPercent: -120`, not a pixel offset, or its edge shows.
- **Key moment: `editorial-flash-overlay`.** Use it once per video on the goal or peak (hit at 58% of the mount duration). Raise its GSAP to 3.15.0.
- **Texture: `grain-overlay`.** One per video on the root, opacity 0.07.
- **No plain black scenes.** Use `backdrop()` (moving pitch lines, floodlight glow, team-colour haze at the bottom) on every dark scene.
- **Before rendering, send a sample board** (6 snapshot frames: `snapshot` then a labelled grid via SendUserFile) when the owner is in the loop. The owner asked to see the look before a render.

## 3e. 3D recreations (Higgsfield 3D Jutsu, free)
Use one 3D shot per video, only for the single key moment (the goal, the save). Rules:
- **Figures:** generic faceless figures only, with no names, numbers or likenesses. Show on screen "Recreation · generic figures · positions approximate", and set the YouTube altered-content flag to Yes.
- **Camera:** about 6 m high, 15–18 m from the box, lens 32. Wider than that and the players read as dots on a phone.
- **Rendering:** EEVEE at 540×960, 8 samples. Render frames 1–56 in query chunks of at most 14 frames. Queue one or two chunks at a time: a queued job expires after ~6.5 min (QUEUE_DEADLINE_EXCEEDED), so don't stack four.
- **Assembly:** use `ep005/3d/assemble.sh`, which slows the clip so the contact frame lands on the voice cue. Use `minterpolate=mi_mode=blend`. Never use `mci`, which shreds the ball and thin lines.
- **Budget:** about 25 min of rendering. The automation skips 3D if the run is short on time; graphics alone are acceptable.

## 3f. Owner-in-the-loop Reels (from 29 Nov)
When the owner is in the session, the order is:
1. Draft (both versions) → send to the owner. Do **not** post.
2. The owner posts to Instagram themselves with trending audio. They may also share it to Facebook from the Instagram post.
3. The owner says "post <episode>". Check all three platforms. Upload FULL to YouTube Shorts. Post to Facebook **only if** it isn't already on the Page (an Instagram share appears within seconds with the same caption).

## 4. Hosting media for Instagram/Facebook
Copy files to `social/` in the repo, commit, push to the branch you are allowed to push to, then use `https://raw.githubusercontent.com/weezykhan-bit/portfolio/<that-branch>/social/<file>`. Verify md5 of the hosted file before creating a container. Keep files under 95 MB (use the crf 23 copy).

## 5. Posting rules
- Captions: hook line, 2–4 short lines of story, "Offside Stories. Beyond the 90 minutes.", one question, 4–5 specific hashtags. Instagram: "link in bio" (links are not clickable). YouTube: chapters in the description for long-forms; credits for any photo used.
- After publishing on Instagram, post the question as the first comment.
- Facebook: before posting, list the Page's latest posts AND videos (FACEBOOK_GET_PAGE_POSTS, FACEBOOK_GET_PAGE_VIDEOS; a new video can take minutes to appear in the feed) and skip if the same topic is already there. Emoji like ⚽ 👇 are fine; avoid ▶ and other symbols, which Facebook corrupts.
- Instagram publish calls can time out while still succeeding: **check the profile before any retry.** Never publish the same container twice.
- YouTube quota errors: leave the item for the next run (it is picked up as overdue) and say so in the report.

## 6. Report
End the run with a short report: what was posted (links), what was skipped and why, and any fact that was cut. Commit the new project folder (code, lines, FACTS.md, captions; no mp4/wav) to your branch.

## 3g. Locked templates (owner approved 1 Dec 2026)
House style stays court-file paper + black chapter cards (gallery: `templates/animation-styles-16x9.jpg`, `-9x16.jpg`). Five additions are locked; reference build in `templates/napoli-sample/` (`napoli_sample.py`):
- **L · Headline slam**: default FIRST FRAME of every Reel/Short (the claim, ≤4 words, on black). Not for film openings.
- **K · Decline chart**: a club's fall over time (tier, debt, points). Dots must appear as the line reaches them.
- **J · Before / after split**: two dated states of one club or player. Every label sourced.
- **A · Bar-chart race**: money comparisons over years. ONLY with sourced figures for every club and year shown (club accounts, Deloitte Money League); never placeholder data in a published video. If the numbers can't be sourced, use the static data chart (style 05) instead.
- **Tactics board**: to explain a rule or a system (offside, a selling model, a transfer loophole). Not for a single scoreline. Player positions are illustrative unless the line-up is sourced; say "illustrative" on screen when it isn't.
Pacing rule (retention research, 1 Dec): change the visual, not just the text, every 10–15 s: a new layout, chart, stamp or scene.

## 3h. Metadata, keywords and audio (1 Dec cross-platform strategy; full text in CROSS-PLATFORM-STRATEGY.md §5–6)
- **YouTube Short:** title = search phrase or claim, under 60 chars, club/player name first, then `#Shorts`. Description line 1 repeats the key phrase; line 2 links the related film; 3 hashtags. 8–12 tags incl. club, person, the phrase, "explained", "football finance", "Offside Stories".
- **YouTube film:** "How/Why + search phrase" under 60 chars, optional hook after `|`; chapters; sources; 12–15 tags.
- **Instagram:** first caption line = the claim with the club/player name; 3–5 hashtags (1 club, 1 player/topic, 1–2 niche; never bare #football); last line "Send this to a [club] fan"; first comment = a two-sided question.
- **Facebook:** same file and text as Instagram, direct YouTube link, club/player in the title.
- **Audio:** §3c stands, and from 3 Dec it covers **every** Reel/Short (see §3l), not only match-day and news.
- **Length:** every Reel/Short 20–25 s (hard cap 30); second visual by second 2; no carousels.
- **Keyword line (from 2 Dec, owner asked for it):** every Instagram and Facebook caption ends with one keyword line, after the hashtags and a line containing only "·". It sits below the "more" fold, so viewers don't see it unless they expand the caption. 6–8 phrases, lower case, separated by " · ": 3–4 from the core bank + 3–4 specific to the post (club, player, competition, the search phrase). Real phrases people search for, relevant to that Reel only; never unrelated trending terms. Core bank: football finance explained · football business · how football transfers work · football transfers explained · football agents · premier league money · football history · football documentary · football explained · soccer business. On YouTube the same phrases go in the tags, not the description.
- **No invisible text inside the video.** Keywords in the picture are the visible ones: the kicker line, the headline and the burned-in captions, and they are spoken in the voice-over.
- **YouTube API quota** runs out after about 2 uploads + edits in a day and resets at 08:00 UTC: do uploads first, metadata edits last.

- **Run times (from 2 Dec):** daily run 17:17 IST, evening check 21:23 IST (older text in this file that says 15:12 and 19:23 means these).

## 3j. 2 Dec audit rules (override anything above that conflicts)
Source: `analytics/2026-12-02-audit.md`. Apply to every Short/Reel from 3 Dec.
- **Line 1 is the claim.** A named club or player plus a money, rule or origin fact, spoken by 0.5 s, the whole claim on screen by 1.5 s. No set-up, no tease ("same reason…", "from a factory floor…"). Our best: derby origin (43% skip), Man Utd sackings (49%), Bosman "his club still owned him" (1,225 YouTube views).
- **Contrast or stake in line 1 (owner 7 Dec, from the 7 Dec report):** line 1 must contain a contrast number ("Chelsea conceded 15 goals in a whole season") or a live-match stake (derby day, last night's result). A plain fact is not a hook. All 6 breakouts of 30 Nov-7 Dec (855-1,284 reach) had one; the Reels stuck at ~120 reach opened on a plain fact.
- **Length 20–32 s of content.** Our 60–101 s Shorts underperform (except Istanbul).
- **A visual change at least every 2 s**, including 0–3 s.
- **Instagram and Facebook: no brand outro.** End on the question card so the Reel loops to its first frame. YouTube keeps `outro_s2.mp4`.
- **Every ending:** a one-word or score question on screen and spoken; caption adds "Send this to a [club] fan 👀"; the same question as the first comment.
- **Series:** "Sold Too Soon #N" (a player a club sold cheaply who became a star) is the identity series; put the series name in the caption and the YouTube title.
- **One Reel per day at most.** Posting-time test until the 14 Dec review: alternate 12:30–13:30 IST and 19:30–21:00 IST, log which slot each post used.
- **No carousels** until Instagram passes 500 followers (they reached 12–13 people).
- **Long-form:** payoff in the first 10 s, no logo sting before 1:00, 8 minutes max until average viewed passes 30%.
- **Crests:** current club crests allowed, small, for identification, with "Not affiliated with [club]" in the caption (owner decision 2 Dec).

## 3k. YouTube playlists (created 2 Dec 2026, owner request)
| Playlist | ID |
|---|---|
| Football Documentaries \| Offside Stories | PLdsgx_hzluuc |
| The Bosman Ruling: How the Free Transfer Was Born | PLRkYLj2YkQ00 |
| Football Money Explained | PLfBYyG4GxvGU |
| Why Your Club Exists: Football Club Origins | PLAQOgKY7NhUs |
| Football's Greatest Underdogs and Comebacks | PLe5z_BuEldt0 |
| Football News Explained: Money, Rules and Decisions | PLDXAn6wv0U2g |
| Sold Too Soon: Players Clubs Sold Cheap Who Became Stars | PLMhkiX27dLD0 |
| Football Tactics Explained: The Systems That Won Titles | PLe9PGyEglnt0 |
| Women's Football: The Money and the Stories | PLIto3hxZB7r8 |
| Head to Head: Football's Biggest Rivalries in Numbers (H2H-) | PLTyTrJiTH9Ho |
| Match Explained: How It Happened, VAR and the Numbers (PM-) | PLIpWkVnS6i2g |

Channel home has a "Start here" section with the documentaries, money and club-origins playlists.
**Rule:** every new YouTube upload goes into its matching playlist right after upload (YOUTUBE_ADD_VIDEO_TO_PLAYLIST):
match-day origin Reels → Why Your Club Exists; Explained / money Shorts → Football Money Explained; films → Football
Documentaries; underdog stories → Underdogs and Comebacks; news Shorts (N-) → Football News Explained; Sold Too Soon (S-) →
Sold Too Soon; Tactics (T-) → Football Tactics Explained (an underdog title team such as Leicester also goes in Underdogs);
match-day MONEY Reels (e.g. M-01b squad cost) → Football Money Explained. Playlist IDs above checked 4 Dec 2026.
Facebook has no playlist API: the owner manages Facebook playlists in the app.
Added 4 Dec: **Women's Football** PLIto3hxZB7r8. Every WF- Short goes in TWO playlists: Women's Football AND the existing
playlist named in its row's notes (money → Football Money Explained, origins/history → Why Your Club Exists, comebacks →
Underdogs and Comebacks). WF- rows are Shorts/Reels only, never long-form (owner decision 4 Dec). Evening WF rows are exempt
from a REVIEW-0 evening drop. REVIEW-1 (31 Jan) judges WF on views per post against the same-week men's Reels.
Added 3 Dec: **Sold Too Soon** PLMhkiX27dLD0 (every Sold Too Soon episode) and **Football News Explained** PLDXAn6wv0U2g
(news Shorts, sackings, takeovers, spending rules). Player career stories (e.g. Kane) → Underdogs and Comebacks.

## 3l. Trending audio on every Reel/Short (owner request 2 Dec; overrides §3h "post the FULL version directly")
The owner adds a trending track inside the Instagram and YouTube apps, at about 10% under the voice. The APIs cannot do this.
- Every Reel/Short due: render FULL and NOMUSIC (voice + SFX). NOMUSIC comes in two cuts: `-ig-nomusic.mp4` (no outro, §3j) and
  `-yt-nomusic.mp4` (with `outro_s2.mp4`).
- Post FULL to Facebook straight away. Do **not** post to Instagram or YouTube. Send the owner both NOMUSIC files, the cover,
  the caption, first comment, YouTube title/description/tags, the playlist it belongs in (§3k) and 3 trending-sound suggestions (§3c).
- The 21:23 IST check posts FULL to whichever of Instagram / YouTube is still missing, then adds the first comment and playlist.
  If the owner posted, the check still adds the first comment (Instagram) and the playlist (YouTube) if they are missing.
- Log in the queue notes whether each post went out with trending audio or the original score; compare the two at the 14 Dec review.
- Never mix a commercial track into a file. Long-form stays FULL only.

## 3m. Post inside the peak slot (owner request 2 Dec; overrides the run times in §3c, §3h and §3l)
Posting-time test until the 14 Dec review: each queue row's notes start with `SLOT: LUNCH` (12:30–13:30 IST) or
`SLOT: EVENING` (19:30–21:00 IST). Nothing is posted outside its slot.
- **17:17 IST run = production only, one day ahead.** It makes TOMORROW's row (produce_date = the day before publish_date),
  sends the owner the NOMUSIC files + post pack + 3 trending sounds + the slot, and posts nothing.
- **Owner:** posts with trending audio at the start of the slot (by 13:00 or by 20:00 IST).
- **Slot run, 13:12 and 20:12 IST:** if today's row is in this slot, post FULL to every platform still missing it
  (Facebook included), add first comment / playlist where missing, log trending vs original score. Otherwise stop.
- After 14 Dec: keep the slot with the better median reach and 3-second hold, and post every day in it.

## 3n. 3 Dec research decisions (overrides §3j length; full text analytics/2026-12-03-format-topic-research.md)
- Reels only. No carousels or static image posts on any platform. Stories: re-share each new Reel only.
- Length 25-45 s; origin/story Reels may run to 60 s.
- Ending built for sends: "Send this to a [club] fan" on screen or in the caption. Weekly report tracks shares ÷ reach.
- Facebook: native upload, no watermark, AI voice labelled.
- YouTube: Partner Program entry rises to 8,000 watch hours or 20M Shorts views on 1 Feb 2027; don't promise ad revenue.

## 3o. Club crests on every Reel (owner rule 3 Dec 2026: "always remember this"; overrides "small" in §3j)
Every Reel/Short shows the crest of each club in the story, as a die-cut paper sticker (white border) in the collage,
slapped on the beat when the club is named, and again whenever the story returns to that club. Make it big enough to recognise
(about 300-500 px wide on the 1080 frame), never covering a caption, the claim or a number.
- Crest files live in `offside-stories/crests/` (SVG). Rasterise with Playwright/Chromium to a transparent PNG, then use the
  `crest()` helper in `offside-stories/s01/gen_assets.py`. Fetch a missing crest from upload.wikimedia.org (the file page
  names the licence); use the club's current crest. Never use a crest image that is CC BY-SA.
- Caption keeps "Not affiliated with [club]". No crests on the brand outro, the cover title text or the channel art.
- Reference build: S-01 Pogba (`offside-stories/s01/`); mix with `mix.sh <id>`.

## 3p. Player photos, frame-0 hero and word-by-word captions (owner request 3 Dec 2026; full text analytics/2026-12-03-creative-seo-audit.md)
- **Player photo on every player Reel, as the frame-0 hero.** A die-cut photo cut-out of the player, about 55-62% of frame height, slapped in at 0.0 s with the club crest arriving by 0.1 s. It replaces drawn shirts as the hero.
- **Licence: CC BY or CC0/public domain only.** Check `LicenseShortName` through the Commons API before downloading. Never CC BY-SA (§2 rule), never Getty/agency/club photos, never AI faces. Good sources: Flickr-to-Commons CC BY 2.0 uploads, kremlin.ru (CC BY 4.0, World Cup 2018). Commons rate-limits hard: download from upload.wikimedia.org at a standard thumb width (1280px works; 1920/2560 often 429), one file at a time, 5-10 s apart.
- **Credit in every caption and description**: `Photo: <author>, "<file title>", Wikimedia Commons, CC BY x.x (licence URL), cut out with halftone added.` YouTube descriptions say "Other graphics are original", never "All graphics are original".
- **Pipeline**: rembg `isnet-general-use` on a crop of the player (upscaled 3x) → `offside-stories/players/prep.py in.png out.png` (keeps the largest shape so other players' limbs drop out, adds contrast + newsprint halftone) → `crest('p_<name>', '../players/<name>.png', 1180, border=14)` in gen_assets.py.
- **No licence-clean photo?** Fall back to the drawn shirt (`shirt()`); never an AI likeness. Editorial use only: never in an ad, sponsor frame or anything that implies endorsement.
- **Claim at 1.2-1.6 s.** The claim sticker (e.g. FREE stamp) lands at ~1.35 s whatever the VO pace, on a light or dark area, never red-on-red.
- **Captions (cs01 kit)** are now 64 px, word-by-word (each word lands across the first 80% of the caption), with numbers, £/$/% and FREE/AGAIN highlighted yellow automatically. Keep any sticker clear of y 1390-1600 (caption band).
- **Camera**: punch in to ~1.08 over the first 1.6 s, then ease back, so frames 0.5 s and 2 s never look the same.
- **Covers are caption-free.** With word-by-word captions a mid-caption frame shows half a sentence. Make the cover by snapshotting with `#root .cap{display:none!important}` added to compositions/collage.html (restore the file after), at the moment the hero, the claim sticker and the year are all on screen (S-01: 4.2 s). Example: social/s01/s01-cover-clean.jpg.

## 3q. Two Reels a day (owner request 4 Dec 2026; overrides "one row per day" anywhere above)
- From 5 Dec every day has two rows: one `SLOT: LUNCH` (12:30-13:30 IST) and one `SLOT: EVENING` (19:30-21:00 IST). The 13:12 run posts only the LUNCH row, the 20:12 run only the EVENING row. A row with no SLOT note counts as LUNCH.
- Mix: one timely or series Reel (match-day, news, Sold Too Soon, Napoli week) and one evergreen pillar Reel (T Tactics, O Why Your Club Exists, E Money explained, D Rules, H History).
- The 17:17 production run makes both rows for tomorrow. Facts rule unchanged: if a row can't be sourced twice, cut it and say so. Never pad it. One good Reel beats two weak ones.
- Never post both Reels in the same slot. Never post the same topic twice in one day.
- REVIEW-0 (14 Dec) also judges the second slot: if the second-slot Reels average under half the first-slot reach, go back to one a day.

## 3r. Google Sheet tracker (owner request 4 Dec 2026: "keep updating it once you post it")
Sheet: "Offside Stories – Content Calendar", spreadsheet ID `184p3OZzddMR-U6XeNKgRGhPschfLo7AJapqVTvoZh4c`, tab `Calendar`
(https://docs.google.com/spreadsheets/d/184p3OZzddMR-U6XeNKgRGhPschfLo7AJapqVTvoZh4c/edit). Write with the Google Sheets connector.
Columns: A Publish date · B Day · C Slot (IST) · D ID · E Series · F Topic · G Status · H Produce date · I Instagram · J YouTube · K Facebook · L YT playlist · M Notes · N Posted at (IST).
Status values: Planned, Ready, Posted, Partly posted, Owner session, Skipped.
- Find the row by ID **and** publish date (IDs should be unique, but check the date anyway; the January E-03 was renamed E-11 on 4 Dec). Read it first; never overwrite a link that is already there.
- **Production run (17:17):** after rendering, set G = Ready, H = today, M = "Files: social/<id>/ (<length> s)".
- **Slot run (13:12 / 20:12):** after the posts, put each URL in I/J/K (Facebook: post URL or "FB post <id>"), N = actual post time (IST, `YYYY-MM-DD HH:MM`). G = Posted when all three platforms have it, otherwise Partly posted with the missing platform in M. Owner-posted items count: record their links too and add "(owner)" in M.
- Skipped or moved rows: G = Skipped, reason in M; a moved row gets its new date in A.
- New queue rows (topic picked on the day, new IDs): append a row in the same format.
- The CSV queue stays the source of truth for the automation; the sheet mirrors it. If a sheet write fails, say so in the report; do not retry more than once.

## 3s. Weekly long-form every Sunday (owner request 4 Dec 2026; overrides the fortnightly LF cadence)
From 13 Dec there is one long-form (`LF-`) row every Sunday. They stay `owner-session`: the automation never renders or publishes them.
- **Wednesday before (17:17 run):** in addition to the day's Reels, send the owner (SendUserFile, proactive) a script draft for Sunday's LF: 8 min max, payoff in the first 10 s, every number with 2 sources listed under it, unsourced claims cut. Commit it to `offside-stories/<lf id>/script.md`. This counts as the §top-box reminder.
- **Friday:** if the owner has not recorded/approved, report "LF-xx at risk". If nothing by Saturday, mark the row Skipped in the queue and the sheet (§3r). Never fill the slot with a Reel.
- **No extra cut-down Shorts beyond the 4 Instagram/Facebook parts below.** Existing Reels on the same subject act as teasers (noted in each row). Cut-downs replace an Evening Reel only if the owner asks.
- The long-form does not use a Reel slot; Lunch and Evening Reels still run on Sunday.

- **Instagram/Facebook part cuts (from LF-07, 5 Dec):** each long-form is also cut into 4 vertical parts (one per act) with `VERT=1` in its build (see `lf-07-pl-money/build/vert_run.sh`): parts 2–4 open on a new triple-hook line instead of the chapter card, parts 1–3 end on a "PART N NEXT" banner. Captions in `<lf>/PARTS.md`. The owner posts them on Instagram and Facebook only; YouTube gets the long-form only, and there is no separate Facebook long-form upload. Add one queue row per part (`<LF>-P1..P4`, format `lf-part`) and record the links like any post. Parts are owner-session: the slot runs never post them.

## 3t. Story slot every evening (owner request 5 Dec 2026; overrides §3q's "Mix" line; reasoning in analytics/2026-12-05-strategy-reset.md)
- From 7 Dec to 5 Jan the EVENING row is always a `ST-` story Reel (format `story`): a named player or club, one true turn (rejection, comeback, betrayal, hidden truth, rivalry), 30-45 s. The LUNCH row keeps the pillar series (news, match-day, Sold Too Soon, origins, tactics, money). Displaced rows have `publish_date = parked`; never post a parked row.
- **Look (owner, 11 Dec 2026): locked cartoon house style from ST-07 on.** Build every ST- Reel with the `cartoon-story` skill §0, reusing `offside-stories/cartoon-test-2/` (jointed figures, brush outline, palette, captions, sound effects made in code). Living players are drawn faceless only (from behind with name and number, in silhouette, or with the face out of frame), with an optional credited CC BY photo card. ST-06 was already rendered in the photo-collage style and posts as it is. Fall back to the collage style only when a story can't be told without a face, and say why in the report.
- **Cover:** number + name + stakes in 3 short lines (e.g. "15 · HEART · RONALDO"), same bold style as the derby and Leicester winners.
- **Follow-hook:** the last 2 s say and show "Tomorrow: <next ST row's topic>". Only tease a row that is really in the queue for tomorrow and has passed its fact check. If tomorrow's row is cut, end on the question instead. Never promise a "Part 2" that doesn't exist.
- **Facts:** every `VERIFY:` item needs 2 reliable sources on the production day or the line is cut; if the core premise fails, cut the row and say so in the report. Never invent a match, result, quote or score. Known false premises (do not use): "Ronaldo rejected by Sporting for being too skinny", "Haaland gained 30M followers in a month", any "Derby 250" before it has been played.
- **Angles:** controversy as a question ("Was he robbed?"), never as an accusation; legal wording unchanged. No betting, no AI faces, CC BY/CC0 photos credited.
- **Spacing:** never post two of our Reels less than 3 hours apart on one platform (the four LF-07 parts went out within 15 minutes; don't repeat that).
- **No batching (owner 7 Dec):** the 3-hour rule above applies to **owner-posted batches and series parts too**: one Reel per 3 hours per platform, so a 4-part series takes at least 9 hours. Reason: on 4 Dec (4 Reels in 14 min) and 6 Dec (6 in 36 min) only 1-2 per batch broke out. Re-check at the next weekly report.
- **Follower target:** see GROWTH-TARGET.md (checkpoints 12 Dec, 21 Dec, 4 Jan, 3 Feb). Every Monday report adds the leading indicators table from that file.
- **REVIEW-ST (21 Dec, new):** compare ST Reels (7-20 Dec) with LUNCH Reels on reach, shares per 1k views, profile visits and follows. If stories win on follows, keep the slot to 5 Jan and plan the next 30 the same way; if they lose, un-park rows in date order.

## 3u. Head-to-head before, Match Explained after (owner request 5 Dec 2026; replaces the M-02..M-04 test rows in §0b)
- **H2H- rows (pre-match, LUNCH 13:12 IST, or by 2 h before kick-off when the match is that afternoon):** the day's biggest fixture in any top league (Premier League, Champions League, LaLiga, Serie A, Bundesliga), chosen from 2+ fixture sources. 25–35 s, animated numbers only: counters racing to the all-time wins/draws, a Champions League/European strip, the cup finals between them, the last 5 meetings, a trophy cabinet. Frame 0 already moving; the biggest number by 1.5 s.
  - **Numbers:** all competitions, penalty shoot-outs counted as draws (say so on screen). Every number from 2 sources read that run (the Wikipedia rivalry page + 11v11.com team-v-team page, or the club's honours page). Sources disagree → reconcile or cut. Trophy counts dated "as of <month year>".
  - **Never after kick-off. Neutral. No odds.** CTA: "Who wins today? Comment <CLUB A> or <CLUB B>".
  - **YouTube playlist: Head to Head (PLTyTrJiTH9Ho)**, created 5 Dec.
- **PM- rows (post-match, LUNCH 13:12 IST the day after):** "Match Explained": result, how it happened drawn on a tactics board (no footage, no broadcast stills, no broadcast audio), the 2–3 numbers that decided it, and any VAR call explained with the IFAB Law and the official explanation (Premier League Match Centre / PGMOL). Legal wording: "VAR ruled", "the referee awarded"; never "robbed", "cheated", "bottled". Controversy only as a question.
  - **YouTube playlist: Match Explained: How It Happened, VAR and the Numbers (PLIpWkVnS6i2g)**, created 5 Dec 14:02 IST. Every PM- Short goes in it right after upload.
- **No live posting and no instant full-time result cards.** Our scheduled runs can't be inside the 15-minute window that the big accounts own, and we use no footage. Our edge is the checked numbers and the explanation, so post-match goes out the next morning.
- **Spacing still applies** (§3t): never two of our Reels within 3 h on one platform.
- **Judged at REVIEW-ST (21 Dec)** with the same metrics as the story slot. H2H/PM stay only if their median follows per 1k views beats the lunch median.

## 3v. Owner's avatar in every explainer (owner request 5 Dec 2026: "use my avatars whenever you make explainable videos")
- **Applies to:** every video that explains something: Tactics (T-), Match Explained (PM-), rules/money explained Shorts (D-, E-, R-, W-, and any parked explained row when it is un-parked), news explained (N-). **Not** H2H- stat boards (the numbers fill the frame; the owner can opt in per row), not WHY YOUR CLUB EXISTS story Reels (O-), and not the Sunday long-form (owner-session; ask the owner).
- **The avatar:** `offside-stories/avatar/avatar.svg` (v4, owner-approved 3 Dec) with the rig in `offside-stories/t03/rig.py` (jointed arms, 6 poses, head nod, blink, mouth flap on VO peaks). Copy the T-04 build (`offside-stories/t04/build.py`) as the starting point. Never redraw, restyle or AI-generate a new likeness; the PNGs avatar_v2..v4 are earlier drafts, not alternatives.
- **Placement:** bottom right, about 35–40% of frame height, inside the 20% bottom margin rule only for the body; the board/numbers keep the top 60%. On frame 0 the avatar is already moving (wave or point) next to the hook.
- **Voice:** bm_george with mouth flap, as T-03/T-04 shipped. If the owner records or approves a clone of their own voice, switch to it; never clone any other person.
- **Captions:** say "Narration uses a synthetic voice" as before; the avatar is the owner's own likeness, so no "AI face of a real person" rule is broken, and no other real person is ever drawn as an avatar.
- **Why:** on 5 Dec (Instagram lifetime) the two avatar Reels were T-03 Leicester 854 reach and T-04 Mourinho 328 reach with 35 shares (the most shares of any post), against a median of about 170 for the other Shorts. Two posts, and both are also tactics boards, so the avatar and the board can't be separated yet: REVIEW-0 (14 Dec) compares avatar vs non-avatar explainers on reach, shares per 1k views and follows.


## 3w. After the Whistle (WN-, added 6 Dec, owner idea)
Where a 2010s/2020s star is now, told through the money/business/second-career angle. Public roles only (club jobs, ownership, companies, media deals, political office); never health, family, divorce or personal finances. Every fact 2 sources or cut. Format: frame 0 'then' (trophy year + crest + big number, moving), 'now' claim at 1.2-1.6 s, one money/business fact, end 'Better career: on the pitch or after? 👇'. 25-30 s.
Slot: SLOT: AFTERNOON 16:42 IST, Wednesdays only (third weekly post). The 13:12 and 20:12 runs must NOT post AFTERNOON rows. Posting needs a Wednesday 16:42 IST run (not yet set up: creating that scheduled task needs owner approval); until then the owner posts it or asks the main session to.
YouTube playlist: After the Whistle (new; owner approved 6 Dec). Create it on the brand channel at the first WN- post if missing and record its ID here.

## 3x. Question-first and myth-first content (owner tip, 6 Dec 2026)
Source: a creator tip (make content from your audience's questions and misconceptions; mine Google/Reddit questions; bust myths you disagree with). The tip's own Reel had 1.5k views and 0 shares, so treat it as a hypothesis to test, not proof.
- **Search hook:** every LUNCH Reel opens on the question fans actually type ("Why are Arsenal called the Gunners?"), used as frame-0 text, first spoken line, caption line 1 and YouTube title. On production day confirm the question exists (Google autocomplete / People Also Ask, a Reddit thread, or comments on our own or big football channels' posts) and note where in FACTS.md. If you can't find it, keep the old hook. Story (ST-) rows keep the §3t cover/hook rules.
- **Audience questions:** each Monday report lists questions from our own comments/DMs (few so far at our size) and 5 from r/soccer, r/PremierLeague and YouTube comments; good ones become queue rows.
- **Myth-busters (MY-):** test one per week in the LUNCH slot from 15 Dec. Frame 0 shows the myth, then a big red X. Debunking still needs 2 reliable sources saying the myth is false, and never call a named person a liar or cheat (legal wording unchanged). Backlog to fact-check: Pelé's goal count (1,000+ vs official tally), "you can't be offside from a throw-in" (true; use as a "did you know"), the 1966 final goal (contested, frame as a question only), "Premier League clubs always profit from TV money".
- **Format (owner 6 Dec):** every search-hook and MY- row is a Short/Reel only, 20-30 s: no long-form, no multi-part cuts. Club-identity questions ("Why are Arsenal called the Gunners?") run as the series **Know Your Club**, YouTube playlist "Know Your Club: The Questions Fans Ask" (PLAvZNywC66nY, created 6 Dec): O-01, O-02, O-04, O-06 and later club questions go there, not Why Your Club Exists.
- **Judge it at REVIEW-ST (21 Dec):** compare search-hook and MY- Reels against the 7-13 Dec LUNCH baseline on shares per 1k views, saves, profile visits and follows. Keep what wins.

## 3y. Player Wages Explained (PW-, owner request 6 Dec 2026)
- Weekly Short (20-30 s) in the Monday LUNCH slot from 21 Dec (PW-01..PW-05); takes the generic Monday news rows N-04..N-08, which are parked. Revives the parked wage rows E-06, E-08, E-10.
- Each opens on a question fans search (§3x). YouTube playlist: Football Money Explained (series label in title/description); a separate playlist only if the owner asks.
- **Wages are estimates.** Clubs don't publish individual pay, so every figure says "reported" on screen and in the caption, needs 2 sources (Capology, Spotrac, The Athletic, BBC, club accounts) and is cut if they disagree without being shown as a range. Never state a reported wage as fact. No betting.

## 3z. Monetisation (owner request 6 Dec 2026; full plan in MONETISATION-PLAN.md)
- Priority: YouTube Partner Program via long-form watch hours, then Facebook payouts, then brand deals and affiliates. X/LinkedIn are reach only.
- **CMP- compilations** (monthly, Wednesday): built from posted Shorts with a new avatar cold open, bridges, chapters and a 16:9 layout; original score only; CC credits kept. Owner-session: the slot runs never render or publish them. Playlist: the series' own playlist (stories → Football Documentaries; Know Your Club → PLAvZNywC66nY).
- **MON- rows** are report-only checks, except MON-01, which only the owner can do (needs their own account and tax details). Never sign up for, connect or apply to any monetisation programme on the owner's behalf.
- **Never:** betting or real-money fantasy sponsors, replica-kit affiliate links, or undisclosed paid posts.
