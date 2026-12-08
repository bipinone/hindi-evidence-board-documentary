# Hindi Evidence-Board Documentary — AI Video Pipeline (`SKILL.md`)

[![Author](https://img.shields.io/badge/Author-%40bipinone-orange?style=flat-square)](https://github.com/bipinone)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Output](https://img.shields.io/badge/Output-1080p%20H.264%20MP4-red?style=flat-square)](#)
[![Language](https://img.shields.io/badge/Narration-Hindi%20(Devanagari)-yellow?style=flat-square)](#)
[![Audio](https://img.shields.io/badge/Audio--14%20LUFS%20Ducking-green?style=flat-square)](#)

> **Powered By [@bipinone](https://github.com/bipinone)**  
> A complete, code-driven **AI Agent Skill & Python 1080p rendering pipeline** for producing **India-focused Hindi documentary videos** (60 seconds to 20 minutes) featuring a continuous `5000x4100` evidence-board world canvas, pinned clue cards, mathematically anchored red strings & wobble circles, vintage 2D silent-film cutaways, and synthesized `-14 LUFS` sound design.

---

> **Why This Exists (Free Alternative to Paid Workflows):** Creators often spend heavy money on editors or expensive **Claude** subscriptions to produce this exact style of evidence-board documentary videos and Reels. With this open-source skill, you can now generate the same studio-grade 1080p documentaries **for free using Gemini** — from India-focused research and Hindi scriptwriting to final `-14 LUFS` MP4 render.

---

## Core Capabilities

- **Single Continuous Camera (Zero Hard Cuts):** Smoothly glides, pushes, pulls, pans, and tilts across an expansive `5000x4100` world canvas using eased interpolation and log-space zoom—transitioning only via iris wipes into vintage 2D cutaways and a glitch cut into the final title.
- **Exact Geometry & Zero-Drift Markings:** Never guesses coordinates—uses `card_anchor(cd, u, v)`, `make_paper_tracked()`, `text_underline_world()`, and `text_circle_world()` so red strings, underlines, and hand-drawn wobble circles lock onto tilted cards (`±2–8°`) with pixel precision.
- **Devanagari Typography & Complex-Text Shaping:** Supports shaped Hindi (Devanagari) on-screen labels, stamps, thesis cards, and silent-film intertitles via `NotoSansDevanagari-Bold` / `NotoSerifDevanagari-Bold` with `PIL.features.check("raqm")` verification and grapheme-cluster typing animations.
- **Vintage 2D Silent-Film Cutaways:** Renders unphotographed turning points on twos (`12 fps` boiling ink outlines, shifting to `30 fps` on impact flash) with sepia schematic maps, double-bordered intertitles, scratches, gate weave, flicker, and iris wipes.
- **Zero-Download Synthesized Sound Bed:** Generates dark ambient drones, rhythmic pulses, projector clatter, engine putter, whooshes, stamp thuds, and typing SFX directly from `cues.json`, then applies voiceover ducking and `-14 LUFS` broadcast loudness normalization.

---

## 4-Phase Production Pipeline

| Phase | Stage | What Happens |
| :---: | :--- | :--- |
| **1** | **Curated India-Only Story Lineup** | Researches and presents **3 India-focused categories** (5 ideas each): **A.** Breaking & Current Indian Investigations, **B.** Untold Chapters of Indian History, **C.** Indian UFO, UAP & Unexplained Mystery Files. |
| **2** | **Target Episode Length** | Selects any runtime from **60 seconds to 20 minutes** (`60s`, `3 min`, `5 min`, `10 min`, `20 min`, or custom). |
| **3** | **Case Dossier & Hindi Script** | Fact-checks dates, figures, and Indian locations; outputs a **Full Case Dossier** with mapped visual beats + a **clean Devanagari Hindi voiceover script** (~130–140 words/min, zero beat markers) ready for TTS or mic recording. |
| **4** | **1080p Assembly & Visual QC** | Aligns audio via `faster-whisper` (`language="hi"`) or `align_timing.py`, renders contact-sheet stills for visual & Devanagari glyph QC, parallel-renders board frames across CPU cores, splices vintage 2D inserts, and exports `-14 LUFS` MP4. |

---

## Evidence-Board Canvas Themes & Shot Blueprints

### 5 Built-In Canvas Themes (`references/style-guide.md`)

| Theme | Visual Aesthetic | Best Suited For |
| :--- | :--- | :--- |
| **Map Board** | Dark teal base, tinted Indian map, pins & red strings | Multi-location investigations & espionage |
| **Paper Press** | Cream grid paper, highlighter sweeps, news cut-outs | Political & financial news stories |
| **Scrapbook Dossier** | Charcoal base, Polaroids, masking tape, typewriter | Biographical profiles & historical figures |
| **Chalk Case Board** | Green-black top-down view, white tape, chalk notes | Crime, heists & conspiracy cases |
| **Digital Coda** | Deep black canvas, live digital counters, particles | Modern tech, radar & cyber turning points |

### Shot & Beat Blueprints
- `YEAR_CARD` — Dim frame, warm flash, bold year rolling between horizontal rules
- `REVEAL_PHOTO` — Card slides in (`±2–8°` tilt), back-out settle, slow push
- `NAME_TAG` — Black-tape label types on with a red leader line to a pin
- `DOC_FOCUS` — Whip pan to a tracked document, circling/underlining the key phrase
- `CONNECT` — Red string draws cleanly from `card_anchor(A)` to `card_anchor(B)`
- `STAMP` — `TOP SECRET` / `गोपनीय`, `FAILED` / `विफल`, `PROBED` / `जाँच` slams down with overshoot & camera shake
- `HIGHLIGHT_LINE` — Red brush (`#d0312d`) sweeps across key words
- `VINTAGE 2D INSERT` — Sepia silent-film cutaway with iris-in / iris-out transitions
- `NETWORK_REVEAL` — Full board zoom-out revealing every connected card and string
- `THESIS` & `TITLE_GLITCH` — Setup line with red strike-through, bold answer, and glitch end title

---

## Repository Structure & Engine Toolkit

```text
hindi-evidence-board-documentary/
├── SKILL.md                    # Core AI Agent Skill instructions & 4-phase workflow
├── LICENSE                     # MIT License (Copyright 2026 bipinone)
├── README.md                   # Documentation & usage guide
├── references/
│   ├── style-guide.md          # Visual language, 5 canvas themes, palette & Devanagari type rules
│   └── engine-guide.md         # Geometry helpers, keyframe format & render specs
└── scripts/
    ├── board_engine.py         # 5000x4100 evidence-board renderer + precision anchoring helpers
    ├── vintage_engine.py       # Vintage 2D silent-film cutaway renderer (12 fps boil / 30 fps impact)
    ├── align_timing.py         # Hindi (Devanagari) & English syllable/silence timing aligner
    ├── sound_bed.py            # Procedural drone, pulse, projector & SFX synthesizer
    ├── splice.sh               # Frame-accurate vintage 2D insert splicer
    └── mix_and_mux.sh          # Voiceover ducking + -14 LUFS loudnorm + H.264/AAC export
```

### Precision Anchoring Helpers (`scripts/board_engine.py`)
- `card_anchor(cd, u, v)` — Computes exact rotated world `(x, y)` for normalized card coordinates `u, v ∈ [-0.5, +0.5]`.
- `make_paper_tracked(lines, wworld, hworld)` — Renders typed documents/cables and records exact pixel bounding boxes per line.
- `text_underline_world(cd, meta, line_idx, y_pad=6)` — Places underlines flush along the tilted baseline (`y_pad=8..10` for Devanagari lower matras).
- `text_circle_world(cd, meta, line_idx, pad_x=18, pad_y=12)` — Frames target phrases with balanced margin.

---

## How to Use (Step-by-Step)

### 1. Install the Skill in Chat
1. Open a new **Task** and select **Deep Analysis** / **Gemini Neon** (or your preferred AI model).
2. Download or zip this repository folder (`SKILL.md`, `references/`, and `scripts/`) and **upload it into the chat**.
3. Send:
   > *"Install this skill."*

### 2. Tag `@hindi-evidence-board-documentary` & Create Videos
- **Option A — Full Auto (India Topic Research -> Documentary):**
  > *"`@hindi-evidence-board-documentary` Find trending Indian documentary topics and build a 3-minute Hindi documentary."*
- **Option B — From Your Hindi Script:**
  > *"`@hindi-evidence-board-documentary` Here is my Hindi script — build the case dossier, board plan, and render the 1080p video."*
- **Option C — Direct Hindi Voiceover + Reference Photos:**
  1. Upload your **Hindi voiceover audio** (`.mp3` or `.wav`).
  2. *(Optional)* Attach **archival or subject photos** you want pinned to the board.
  3. Tag **`@hindi-evidence-board-documentary`** and say:
     > *"Turn my Hindi voiceover into an evidence-board documentary video."*

> **Customization Tip:** Need a **custom video size / aspect ratio** (`9:16` Shorts/Reels, `16:9` YouTube, `1:1`), or want something applied to **every** video automatically (like your own `yourdomain.com` watermark, custom sound effects, or brand colors)? Just tell Gemini: *"Add a rule to this skill for [your requirement]"* — and it will update your `SKILL.md` permanently.

---

## Requirements & Export Specs

- **Python Packages:** `numpy`, `opencv-python`, `pillow` (with `libraqm` for Devanagari shaping), optional `faster-whisper`
- **System Tools:** `ffmpeg`, `ffprobe`, `bash`
- **Fonts (Hindi):** `NotoSansDevanagari-Bold.ttf`, `NotoSerifDevanagari-Bold.ttf` (or `Lohit-Devanagari.ttf` / `FreeSansBold.ttf`)
- **Export Standard:** Intermediate master at `CRF 18` -> final shareable H.264/AAC MP4 at `CRF 24` (~90 MB per 90s) with `-14 LUFS` audio.

---

## Demo Output (Rendered with This Skill)

A 10-second `16:9` (`1920x1080`, 30 fps) evidence-board + vintage 2D silent-film demo rendered using [`examples/render_demo.py`](examples/render_demo.py) with synthesized `-14 LUFS` sound bed:

- **Video:** [`examples/demo_hindi_documentary.mp4`](examples/demo_hindi_documentary.mp4)
- **Visual QC Contact Sheet:**

![Hindi Evidence-Board Documentary Contact Sheet](examples/contact_sheet.png)

---

## Keywords & Use Cases

`hindi-documentary` · `evidence-board` · `ai-video-generator` · `youtube-documentary` · `python-video-engine` · `ffmpeg` · `pycairo` · `agent-skills` · `claude-skills` · `antigravity-skills`

---

## License

MIT License — Copyright (c) 2026 [bipinone](https://github.com/bipinone)
