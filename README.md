# Hindi Evidence-Board Documentary — AI Video Pipeline (`SKILL.md`)

[![Author](https://img.shields.io/badge/Author-%40bipinone-orange?style=flat-square)](https://github.com/bipinone)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Resolution](https://img.shields.io/badge/Output-1080p%20H.264%20MP4-red?style=flat-square)](#)
[![Audio](https://img.shields.io/badge/Audio--14%20LUFS%20Ducking-green?style=flat-square)](#)

> **Powered By [@bipinone](https://github.com/bipinone)**  
> A complete, code-driven **AI Agent Skill** & Python rendering pipeline for producing **1080p India-focused Hindi (Devanagari) evidence-board documentary videos** (60 seconds to 20 minutes) with continuous camera motion, pinned clue cards, red strings, hand-drawn wobble circles, vintage 2D silent-film inserts, and synthesized ambient sound beds.

---

## Key Features

- **Evidence-Board Motion Engine (`scripts/board_engine.py`):** Continuous camera keyframes, pinned visual cards, typed tags, red strings, mathematically aligned red annotations (`card_anchor`, `text_underline_world`, `text_circle_world`), stamps, glitch end titles, film grain, and vignette.
- **Vintage 2D Silent-Film Inserts (`scripts/vintage_engine.py`):** Sepia schematic maps, boiling ink lines on twos, film scratches, gate weave, flicker, and iris wipes.
- **Hindi & English Timing Alignment (`scripts/align_timing.py`):** Syllable-weighted sentence timestamp alignment with `ffmpeg` silence detection.
- **Procedural Sound Bed (`scripts/sound_bed.py`):** Synthesized dark ambient drone, pulse, projector clatter, and SFX from a cue JSON (zero external audio downloads needed).
- **Broadcast Audio & Splicing (`scripts/mix_and_mux.sh`, `scripts/splice.sh`):** Voiceover ducking, `-14 LUFS` loudness normalization, and H.264/AAC MP4 export.

---

## Repository Structure

```text
hindi-evidence-board-documentary/
├── SKILL.md                    # Core AI Agent Skill instructions
├── references/
│   ├── style-guide.md          # Visual & storytelling guidelines
│   └── engine-guide.md         # Python engine modification guide
└── scripts/
    ├── board_engine.py         # Evidence-board 1080p renderer
    ├── vintage_engine.py       # Vintage 2D silent-film renderer
    ├── align_timing.py         # Hindi/English timing aligner
    ├── sound_bed.py            # Procedural drone & SFX synthesizer
    ├── splice.sh               # Vintage insert frame splicer
    └── mix_and_mux.sh          # -14 LUFS ducking & MP4 muxer
```

---

## How to Use (Step-by-Step)

### 1. Install in Chat
1. Open a new **Task** and select **Deep Analysis** / **Gemini Neon** (or your preferred AI model).
2. Download or zip this skill folder (containing `SKILL.md`, `references/`, and `scripts/`) and **upload it into the chat**.
3. Send:
   > *"Install this skill."*

### 2. Tag `@hindi-evidence-board-documentary` & Create Videos
- **Full Auto (India Topic Research -> Documentary):**
  > *"`@hindi-evidence-board-documentary` Find trending Indian documentary topics and build a 2-minute Hindi documentary."*
- **From Your Hindi Script or Voiceover:**
  1. Upload your **Hindi voiceover audio** (`.mp3` or `.wav`) and optional reference images.
  2. Tag **`@hindi-evidence-board-documentary`** and say:
     > *"Turn my Hindi voiceover into an evidence-board documentary video."*

> **Customization Tip:** Want a **custom video size / aspect ratio** (`9:16`, `16:9`, `1:1`), or something applied to **every** video automatically (like your own `yourdomain.com` watermark, custom sound effects, or brand colors)? Just tell Gemini: *"Add a rule to this skill for [your requirement]"* — and it will update your `SKILL.md` permanently.

---

## Keywords & Use Cases

`hindi-documentary` · `evidence-board` · `ai-video-generator` · `youtube-documentary` · `python-video-engine` · `ffmpeg` · `pycairo` · `agent-skills` · `claude-skills` · `antigravity-skills`

---

## License

MIT License — Copyright (c) 2026 [bipinone](https://github.com/bipinone)
