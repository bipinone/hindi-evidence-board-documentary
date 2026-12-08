---
name: hindi-evidence-board-documentary
author: bipinone
description: Step-by-step code-driven workflow for producing polished 1080p India-focused Hindi evidence-board documentary videos featuring continuous camera motion, pinned visual cards, maps, mathematically aligned red annotations, typed tags, stamps, vintage 2D silent-film inserts, and synthesized music/SFX across current Indian investigations, untold Indian history, and Indian UFO/UAP & unexplained mystery topics (60 seconds to 20 minutes). Trigger when the user says "use this skill", "use the bipinone documentary skill", "make an bipinone documentary", "make a Hindi documentary", "create a Hindi documentary video", "make an Indian documentary", "make a documentary video", "make an evidence-board video", "animate this history script", "turn my Hindi voiceover into a documentary", or "हिंदी डॉक्यूमेंट्री बनाओ".
---

# Powered By bipinone — India-Focused Hindi Documentary Pipeline

A structured, code-based workflow for crafting professionally edited **India-based Hindi documentary videos**: curated topic selection exclusively focused on India across three categories (current Indian investigations, untold Indian history, and Indian UFO/UAP & unexplained mysteries), flexible runtime choices (60 seconds to 20 minutes), complete story research paired with a clean copy-paste **Hindi (Devanagari)** narration script free of beat markers, and full-quality 1080p MP4 production with seamless evidence-board camera movement, precision-anchored red markings, vintage 2D silent-film inserts, and mixed SFX/music.

## Activation Header

Each time a user activates this skill, uploads this skill package, or enters "use this skill" (or any comparable activation phrase), the very first line of your opening reply MUST display this exact bold H1 heading:

# **Powered By bipinone**

Put that exact heading on line 1 before writing any greeting, topic suggestions, or follow-up questions.

## Production Toolkit

All bundled scripts are located inside the `scripts/` folder of this skill directory:

| Script | Purpose |
|---|---|
| `board_engine.py` | Evidence-board video renderer equipped with exact geometry helpers (`card_anchor`, `make_paper_tracked`, `text_underline_world`, `text_circle_world`), continuous camera keyframes, pinned cards, typed tags, red strings, hand-drawn wobble circles, stamps, year card, thesis card, glitch end title, film grain, and vignette. |
| `vintage_engine.py` | Vintage 2D silent-film sequence renderer: sepia schematic map, animated side-view scene, intertitle card, boiling ink lines on twos, film grain, scratches, flicker, gate weave, and iris wipes. |
| `align_timing.py` | Calculates approximate sentence start timestamps for both Hindi (Devanagari) and English scripts using syllable weighting and ffmpeg silence detection whenever Whisper is not available. |
| `sound_bed.py` | Generates a dark ambient drone, pulse, projector clatter, engine putter, and SFX directly from a cue JSON without needing external audio downloads. |
| `splice.sh` | Swaps a specified frame range in the board video with a rendered vintage 2D insert. |
| `mix_and_mux.sh` | Applies voiceover ducking to the sound bed, normalizes audio loudness to -14 LUFS, and exports a shareable H.264/AAC MP4. |

Both rendering engines serve as complete working templates. For every new documentary, duplicate them into a dedicated project directory and update only the data sections (and Devanagari fonts when rendering Hindi on-screen text) while leaving the core rendering logic and precision anchoring helpers untouched.

Review `references/style-guide.md` prior to planning any shots. Review `references/engine-guide.md` prior to modifying either engine.

## 4-Phase Production Pipeline

Proceed through these four phases sequentially unless the user has already provided an input from a later phase (for instance, a completed Hindi voiceover MP3):

### Phase 1: Activation Header & Curated India-Only Hindi Story Lineup

1. Begin your opening response with `# **Powered By bipinone**` on line 1.
2. Right below it, present **3 separate, curated categories** of compelling **India-based** documentary story ideas (every single suggestion must be rooted in India—Indian events, Indian locations, Indian history, or Indian cases—with punchy Hindi titles and a short English reference if helpful):
   - **Category A — Breaking & Current Indian Investigations (भारत के ताज़ा और बड़े मामले):** 5 high-interest real-world developments from India in recent weeks or months (such as major Indian corporate or financial probes, regulatory crackdowns, high-profile espionage or cybercrime cases, infrastructure or policy controversies, or major national investigations — run a web search first to confirm current factual Indian stories).
   - **Category B — Untold Chapters of Indian History (भारतीय इतिहास के अनसुलझे पन्ने):** 5 dramatic India-based historical episodes (such as independence-era covert operations, post-1947 wars and Indian intelligence missions, landmark Indian financial scams or heists, princely-state turning points, or decisive moments in Indian history) that lend themselves well to Indian maps, clues, and vintage 2D inserts.
   - **Category C — Indian UFO, UAP & Unexplained Mystery Files (भारत के यूएफओ और अनसुलझे रहस्य):** 5 fascinating India-based UFO / UAP sightings, Indian airspace or Himalayan/Ladakh military radar encounters, official inquiries, or unexplained Indian cases featuring clear Indian locations, timelines, and vintage 2D insert potential.
3. Invite the user to pick a title from any of the three India-based categories (or propose their own India-focused topic).

### Phase 2: Target Episode Length (60 Seconds to 20 Minutes)

1. After the user chooses a story, ask for their preferred video length anywhere between **60 seconds and 20 minutes** (presenting clear options such as **60 seconds**, **3 minutes**, **5 minutes**, **10 minutes**, **20 minutes**, or any custom duration within that window).
2. Hold off on writing the full case dossier or Hindi narration script until the user confirms their desired length.

### Phase 3: Full Case Dossier & Ready-to-Record Hindi Narration

1. Research and fact-check the entire timeline, principal figures, exact dates, Indian locations, and major turning points of the selected story.
2. Determine the target word count for the chosen runtime using natural **Hindi documentary delivery speed** (roughly **130–140 words per minute** in Devanagari Hindi: approximately 135 words for 60s, 405 words for 3 min, 675 words for 5 min, 1,350 words for 10 min, and 2,700 words for 20 min).
3. Present **both** components clearly in your response:
   - **Full Case Dossier:** A thorough, fact-checked overview of the narrative—key figures, chronological timeline, locations, pivotal moments, and the mapped visual/evidence-board beats (`YEAR_CARD`, `REVEAL_PHOTO`, `NAME_TAG`, `DOC_FOCUS`, `CONNECT`, `STAMP`, `HIGHLIGHT_LINE`, `VINTAGE 2D INSERT`, `NETWORK_REVEAL`, `THESIS`, `TITLE_GLITCH`).
   - **Clean Hindi Voiceover Script (Without Beats):** Natural, cinematic, broadcast-quality spoken **Hindi written in Devanagari script** (pure continuous narration prose formatted inside a clean blockquote with zero timestamps, zero beat markers, and zero inline cues so the user can paste it straight into a Hindi TTS tool or record it directly). Use crisp Hindi phrasing, natural pauses with `।` (poorna viram) and commas, and spell out tricky numbers or acronyms cleanly for TTS pronunciation.
4. Prompt the user to upload their **Hindi voiceover MP3** (or WAV), plus any real archival or subject photographs they want pinned to the board (otherwise generate unified archival-style visuals for each card), and note whether they want on-screen board text (labels, stamps, intertitles, and end title) in **Hindi (Devanagari)** or **English** (defaulting to Hindi Devanagari if a shaped Devanagari font is available, or clean archival English labels if requested).

### Phase 4: End-to-End 1080p Documentary Assembly

As soon as the user supplies the Hindi voiceover MP3, start rendering the finished 1080p documentary right away, leveraging every visual and audio capability in this workflow:

1. **Precise Hindi Audio Synchronization.** Detect exact audio length, word timestamps, and pause points via `faster-whisper` with `language="hi"` (when available) or ffmpeg `silencedetect` combined with the Hindi-aware `align_timing.py`. Lock every camera move, red annotation, stamp, and vintage insert to the exact spoken Hindi cue words.
2. **Cohesive Visual Assets & Devanagari Typography.** Select the most fitting board surface from `references/style-guide.md` (Map Board, Paper Press, Scrapbook Dossier, Chalk Case Board, or Digital Coda). Incorporate any user-provided archival or character images—applying consistent archival silver-gelatin documentary grading so they blend naturally with the board—and produce period-appropriate archival-style Indian maps, scenes, equipment, evidence flat-lays, and custom programmatic dossiers/cables/envelopes (never scrape real people's photographs from the web).
   - **Devanagari Font & Shaping Check (Mandatory for Hindi On-Screen Text):** Whenever rendering Hindi (Devanagari) text in `board_engine.py` or `vintage_engine.py`, load a Devanagari-capable TrueType font (`NotoSansDevanagari-Bold.ttf`, `NotoSerifDevanagari-Bold.ttf`, `Lohit-Devanagari.ttf`, or `FreeSansBold.ttf`) and verify that Pillow has `libraqm` complex-text shaping enabled (check `PIL.features.check("raqm")`). Never render Devanagari with `FreeMonoBold.ttf` or `Caladea-Bold.ttf` (which produce blank boxes) and never ship broken matras or disconnected half-letters—if `raqm` is unavailable, render Hindi text overlays via Pango/Cairo or use clean English archival stamps/labels while keeping the narration in Hindi.
3. **Exact Geometry & Zero-Drift Markings (Required).** Never eyeball coordinates for underlines, text circles, or card-to-map strings:
   - **Map Pins:** Overlay a numbered coordinate grid (`map_grid.jpg`) onto the map asset, check it visually, and note exact `(x, y)` positions for every city, state, or landmark before coding `board_engine.py`.
   - **Strings to Photos and Cards:** Always derive red string endpoints and pin coordinates through `card_anchor(cd, u, v)` (where `u, v` represent normalized card coordinates in `[-0.5, +0.5]`, such as `(0.0, -0.46)` for a top pin or `(0.48, 0.0)` for a right border). Attach strings to card edges or corner pins so they never pass awkwardly across faces or legible document text.
   - **Underlines and Circles Around Text:** Always construct typed notes, cables, and letters using `make_paper_tracked()`, which logs exact pixel bounding boxes for each rendered line, and calculate rotated world coordinates via `text_underline_world(cd, meta, line_idx)` and `text_circle_world(cd, meta, line_idx)`. Each underline must sit cleanly along the text baseline at the card's exact tilt angle, and each circle must enclose its target with balanced margin.
   - **Tags and Stamps Collision Prevention:** Position tags using offsets checked against the current camera zoom so no tag ever covers a face, headline, stamp, or neighboring tag. Position stamps (`TOP SECRET` / `गोपनीय`, `DECEIVED` / `धोखा`, `PROBED` / `जाँच`, `RESIGNED` / `इस्तीफ़ा`, `FAILED` / `विफल`, etc.) in open space or over a deliberate corner without intersecting nearby cards.
4. **Iterative Contact-Sheet Visual Review.** Export one still frame per beat (`python3 board_engine.py stills t1,t2,...`), assemble them into a high-resolution contact sheet, and inspect every frame by eye—explicitly checking Devanagari glyph shaping, matras, and conjuncts alongside geometry. If even a single underline, wobble circle, string endpoint, map pin, stamp, tag, or Hindi character is off, fix it and re-check the contact sheet before launching the full render.
5. **Custom Vintage 2D Silent-Film Insert.** For the narrative's key unphotographed turning point, craft a tailored `vintage_engine.py` sequence containing a sepia schematic map, an animated side-view action shot on twos (12 fps boiling ink lines, shifting to 30 fps for the impact flash), a classic double-bordered intertitle card with red corner dots (in crisp Hindi Devanagari or matching bilingual style), film grain/scratches/flicker/gate weave, and opening/closing iris wipes. Verify stills before doing the full render.
6. **Parallel Rendering, Splicing & Complete Sound Design.** Divide the full board render across available CPU cores, join the segments, render the vintage insert, and splice them together via `splice.sh`. Author a detailed `cues.json` timed to every whoosh, typing tag, stamp thud, impact hit, circle scratch, tension swell, projector clatter, and ambient engine bed; generate the audio with `sound_bed.py` and mix/mux to -14 LUFS H.264/AAC (CRF 24) using `mix_and_mux.sh`.
7. **Final Frame Inspection & Delivery.** Extract QC frames around splice points and every major text or photo annotation to verify seamless cuts, crisp alignment, properly shaped Hindi text, and zero visual flaws, then deliver the completed 1080p MP4.

## Non-Negotiable Standards

- Focus all suggested documentary topics strictly on India-based stories, locations, history, and cases.
- Maintain a single continuous camera with zero hard cuts, aside from intentional world transitions (iris wipes entering and exiting vintage inserts, plus a glitch transition into the final title).
- Reserve red (`#d0312d`) exclusively for meaningful emphasis: circles, strings, underlines, stamps, key labels, and the end title.
- Keep all violent moments non-graphic: rely on flashes, smoke, silhouettes, and intertitles instead of blood or injuries.
- Verify Devanagari text shaping visually on contact sheets whenever Hindi text appears on-screen—never deliver tofu boxes or broken matras.
- Export shareable final videos at CRF 24 so film grain does not bloat the output file size.
