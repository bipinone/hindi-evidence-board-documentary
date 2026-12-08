# Powered By bipinone — Hindi Documentary Engine Guide

## Evidence-Board Renderer (`board_engine.py`)
- **Coordinate system:** the world canvas spans `WWxWH` (5000x4100). The virtual camera transforms world coordinates to screen space via `world_M` (center, zoom, rotation). Cards are stored at `R=2` pixels per world unit.
- **Hindi (Devanagari) Text Rendering:**
  - Replace `MONO` and `SERIF` font paths with installed Devanagari fonts whenever rendering Hindi text on cards, tags, stamps, thesis cards, or end titles (e.g., `/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf` and `/usr/share/fonts/truetype/noto/NotoSerifDevanagari-Bold.ttf`, or locate installed fonts with `fc-list :lang=hi`).
  - Verify `PIL.features.check("raqm")` is `True` so HarfBuzz shapes Devanagari matras and conjuncts properly. If `raqm` is unavailable, render Hindi text plates via Pango/Cairo (`pango-view` / `pycairo`) into transparent PNGs and composite them, or use clean archival English board labels alongside the Hindi voiceover.
  - For Devanagari `TAGS` typing animations, step across complete akshar/grapheme clusters (avoiding mid-combining-mark slicing) and add a little extra vertical padding (`y_pad=8` to `10` in `text_underline_world`) to clear lower matras (`ु`, `ू`, `ृ`).
- **Data sections to customize for each video:**
  - `IMG`: file paths to visual assets.
  - `build_bg()`: canvas background color and optional map placement (`MAP(x,y)` translates map-image pixel coordinates into world coordinates; overlay a numbered grid onto each new map first and tune scale/offset accordingly).
  - `K`: camera keyframes formatted as `(t, cx, cy, zoom, rot)`. Structure them in pairs: a quick transition key followed by a long gentle drift key. Motion uses eased interpolation, with zoom interpolated in log space.
  - `TAGS`: `(world anchor, text, t0, screen offset)`. Labels type on at ~22 chars/s (or ~10–12 akshars/s in Hindi), fade out at t0+7, and return together during the finale.
  - `LINES`: red connecting strings `(A, B, t0, dur, "string")`.
  - `ELLS`: hand-drawn wobble circles `(centre, rx, ry, t0, dur)`.
  - `ROUTE`: dashed movement path.
  - `screen_overlays()`: timing windows for the year card, thesis card, and closing title.
  - `build()`: `add(make_card(path, width_world), cx, cy, rot, appear_t)`, `make_paper_tracked(lines, w, h)` for typed documents with logged line bounds, and `make_stamp(text)`.
  - Camera shakes and flashes: the `for st in (...)` blocks inside `render`.
- **Precision Anchoring & Zero-Drift Markings (Mandatory):**
  - `card_anchor(cd, u, v)`: returns the exact rotated world position `(x, y)` on card `cd`, where `u, v` are normalized coordinates in `[-0.5, +0.5]` across the visible paper area (ignoring shadow padding). Use `u=0, v=-0.46` for a top-center pin, `u=0.47, v=0` for a right-edge pin, etc., ensuring strings attach neatly to card borders without crossing faces or text.
  - `make_paper_tracked(lines, wworld, hworld)`: returns `(bgra_img, meta)` where `meta["lines"][idx]` holds the exact pixel bounding box `(x0, y0, x1, y1)` for each rendered text line.
  - `text_underline_world(cd, meta, line_idx, y_pad=6)`: computes the exact rotated world start and end coordinates `(A, B)` aligned directly under the baseline of line `line_idx` on card `cd` (increase `y_pad` to `8–10` for Devanagari lines with lower matras).
  - `text_circle_world(cd, meta, line_idx, pad_x=18, pad_y=12)`: computes the exact world center and radii `(cx, cy, rx, ry)` to frame line `line_idx` cleanly without manual estimation.
- **Execution modes:** `stills t1,t2,...` outputs `stills.mp4` (one still frame per listed timestamp); `full START END out.mp4` renders the specified frame span.
- Rendered frames use **BGR** channel order—always define background colors in BGR.

## Silent-Film Insert Renderer (`vintage_engine.py`)
- `T0, T1`: start and end times of the insert in seconds (aligned to frame boundaries). `S2`: start time of the side-view action scene.
- `map_scene(t)`: schematic sepia map. Customize coastlines/roads, text labels, route path, reveal callouts, and the red target circle.
- `street(t)` / side-view action scene: rendered on twos (12 fps) with boiling ink outlines; switches to 30 fps for the impact flash.
- `intertitle(t)`: double-bordered sepia-on-black silent-film text card with red corner dots (use a shaped Devanagari serif/sans font for Hindi intertitles).
- `frame(fi)`: selects the active scene, applies on-twos stepping, `film()`, impact flash, and iris wipes.
- Run `python3 vintage_engine.py stills t1,t2,...` to verify framing and Hindi glyph shaping, then `python3 vintage_engine.py full`.

## Voiceover Alignment Utility (`align_timing.py`)
- Supports both Devanagari Hindi scripts (counting Hindi akshars/vowels and Devanagari/ASCII digits) and English/Hinglish scripts.
- When `faster-whisper` is installed, prefer `model.transcribe("vo.mp3", language="hi", word_timestamps=True)` for exact Hindi word-level cue alignment.

## Render Speed & Export Specs
1080p board frames render in roughly 0.15–0.3 s each on a single CPU core—distribute frame ranges across cores. Encode the intermediate master at CRF 18, then export the final shareable video at CRF 24 (roughly 90 MB per 90 seconds).
