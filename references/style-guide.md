# Powered By bipinone — Hindi Documentary Style Guide

Built around four core visual templates: a map evidence-board piece, a news-on-paper layout, a scrapbook dossier, and a crime-scene board, with a vintage 2D silent-film layer integrated alongside them—adapted for Hindi documentary storytelling.

## 1. Core Visual Language
- **Single continuous camera** gliding across one expansive world canvas. Use pushes, pulls, pans, and subtle tilts with no hard cuts.
- **Shallow 3D cards:** angled ±2–8°, paired with a soft drop shadow and cream paper border.
- **Single accent color (red #d0312d).** Reserve it strictly for circles, underlines, strings, pins, stamps, and key labels—nothing else.
- **Voiceover-synced markings:** each circle or underline animates onto the spoken Hindi cue across 8–15 frames with an organic hand-drawn wobble.
- **Two font roles:** a clean typewriter/sans-serif label font for tags and the "old idea," paired with a bold serif/headline font for years, names, and the central thesis (using Devanagari-capable fonts whenever rendering Hindi text).
- **Surface texture:** subtle film grain, vignette, and light flicker.

## 2. Shot & Beat Blueprints
REVEAL_PHOTO (slide in, back-out settle, slow push) · DOC_FOCUS (whip pan to a document, circle the key phrase) · YEAR_CARD (dim frame, warm flash, bold year rolls between horizontal rules) · NAME_TAG (black-tape label types on with a red leader line to a pin) · CONNECT (red string draws from A→B) · STAMP (`FAILED`/`विफल`, `DENIED`/`ख़ारिज`, `TOP SECRET`/`गोपनीय` slams down with overshoot, camera shake, and RGB split; limit to one or two per video) · HIGHLIGHT_LINE (red brush sweeps across words) · THESIS (setup line, red strike-through, bold answer, red period/`।`) · NETWORK_REVEAL (zoom out to reveal every connected item) · COUNTER · TITLE_GLITCH (red bold title, glitch slices, fade to black).

Pacing: hold shots for 3–5 seconds in the opening stretch, accelerating toward the climax. Tags fade roughly 7 seconds after appearing, then reappear together during the network reveal.

## 3. Canvas Themes
| Surface | Visual Look | Best For |
|---|---|---|
| Map Board | Dark teal base, tinted map, pins and strings | Multi-location events |
| Paper Press | Cream grid paper, highlighter marks, cut-outs | News and political stories |
| Scrapbook Dossier | Charcoal base, polaroids, masking tape, typewriter | Biographical profiles |
| Chalk Case Board | Green-black top-down view, white tape, chalk notes | Crime and conspiracy cases |
| Digital Coda | Black canvas, digital counters, particles | Modern or tech turning points |

## 4. Silent-Era 2D Cutaways
Reserve for the story's dramatic action moment (an attack, chase, or decisive turning point) where no real photograph exists.
- **Color palette:** sepia paper (226,208,172) and dark ink (52,38,26); limit red strictly to the route, target circles, subject label, and intertitle corner accents.
- **Animation cadence:** animate on twos (12 fps steps) with boiling ink outlines (re-jittering strokes each step). Switch to full 30 fps solely for the impact beat.
- **Film finish:** sepia color grade, grain σ≈13, flicker ±7%, 0–2 vertical scratches, dust specks, gate-weave jitter, and a heavy vignette.
- **Sequence flow:** iris in → schematic map displaying the red dashed route and circled event → iris → side-view scene featuring flat silhouettes, the subject emerging from the crowd, a white flash with a frame jump at impact, followed by smoke → **intertitle card** (black background, double border, red corner dots, bold Hindi Devanagari or matching archival text) → iris out back to the board.
- **Audio layer:** 24/s projector clatter, tape hiss, engine putter, with standard board SFX reduced by half.
- Keep all depictions strictly non-graphic.

## 5. Palette & Devanagari Type System
- **Colors:** Teal background BGR (42,40,22); map tint ranging from dark (40,38,20) to light (150,150,112) in BGR; cream (234,227,210); red (208,49,45) RGB.
- **Latin Typefaces:** FreeMono Bold for monospace and Caladea Bold for serif (verify glyph coverage; GFS Baskerville lacks Latin capitals).
- **Hindi (Devanagari) Typefaces:** Use `NotoSansDevanagari-Bold.ttf` (for tags, labels, and typed notes) and `NotoSerifDevanagari-Bold.ttf` (for headlines, stamps, thesis cards, and intertitles), with `Lohit-Devanagari.ttf` or `FreeSansBold.ttf` as fallbacks. Always confirm complex-text shaping (`PIL.features.check("raqm")`) and inspect contact-sheet stills so matras (ि, ी, ु, ू, े, ै) and conjuncts render cleanly with zero broken glyphs.
- **Typing Effect for Hindi:** When animating typed Devanagari tags, reveal text by grapheme/akshar clusters (or word-by-word) rather than splitting mid-matra so half-formed Unicode combining marks never flicker on screen.
