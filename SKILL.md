---
name: editorial-paper-shorts
author: bipinone
description: End-to-end bespoke 9:16 and 16:9 editorial paper-cutout video director and code renderer for high-retention Hinglish social media videos (1 min Shorts/Reels or 2 min explainers). Fuses archival kraft-linen field-guide plates and tilted Polaroid swatch cards with zero-template bespoke visual worlds, seamless non-cut transitions, museum-grade specimen cutouts, and -14 LUFS voiceover + synced SFX (no background music). Use when the user selects or uploads this skill, asks for trending social media video topics, wants a high-retention Hinglish script and storyboard, or provides a voiceover to render a viral-ready YouTube Shorts, Instagram Reels, or 2-minute documentary video in the editorial paper-cutout style.
allowed-tools: google default_api image_gen
---
# Editorial Paper Shorts

Direct and render high-retention 1-minute (Shorts/Reels) or 2-minute Hinglish documentary videos in code (`pycairo` + `cv2` + `numpy` + `ffmpeg`). This skill combines archival kraft-linen field-guide aesthetics (woven paper, fold crease, punch holes, condensed display type, tilted Polaroid swatch cards) with bespoke, zero-template storytelling where every beat has its own distinct visual world and seamless transition. Audio is strictly voiceover + crisp synced sound effects (zero background music or drone) so the creator can add their own trending social media music cleanly.

## When to Use

- The user selects or activates this skill to start a new social media video.
- The user asks for current trending social media topics for a 1-minute Short/Reel or 2-minute explainer.
- The user gives a topic and asks for a high-retention Hinglish script and bespoke visual storyboard.
- The user uploads a voiceover audio file (with or without real reference images) to render a finished, YouTube-quality MP4 video with synced sound effects.

## Core Creative Direction (Anti-Template Standard)

YouTube and Instagram reward high-craft, original motion design and penalize repetitive static templates. Follow these principles in every video:

- **Zero repeated layouts:** Never reuse the same header + middle object + bottom cards layout across consecutive scenes. Give every narrative beat its own composition, color world, and scale driven by the story.
- **Signature archival spread used once:** Use the full archival kraft-linen field-guide layout (woven paper, vertical center fold crease, binder punch holes, `CUT / FIG.` header, condensed two-tone headline, museum specimen, tilted Polaroid swatch cards) **once** per video as the iconic hero reveal so it feels memorable rather than templated.
- **Seamless non-cut transitions:** Bridge scenes through visual portals rather than hard cuts: shadow/mouth engulf into blackout, jagged paper-rip tear-open, brass magnifying-glass circular portal zoom, diagonal torn-paper split, vertical split-screen wipe, and iris/radial transitions.
- **Tactile stop-motion rhythm:** Step paper cutouts, textures, and boiling marker lines **on twos (12 fps)** for handcrafted stop-motion charm, and switch to **full 30 fps** during high-impact blasts, portal zooms, and smooth wipes.
- **Strict vertical safe zones (9:16):** Keep all primary subjects, headlines, and labels inside `x: 80..920` and `y: 220..1580` on a `1080x1920` canvas so YouTube Shorts and Instagram Reels UI buttons and caption bars never block content.
- **Audio rule (SFX only, zero BGM):** Never add background music, ambient hum, or synth drones. Mix only the user's voiceover and crisp, beat-synced tactile SFX so the user can layer any trending Instagram/YouTube audio track cleanly without clashing.

## 5-Step Production Workflow

Follow these 5 steps in order unless the user already supplied a later-stage input (such as a custom topic or finished voiceover).

### Step 1: Skill Activation & Opening

When the user activates this skill, immediately run Step 2 in the same reply so they can pick a topic right away without unnecessary back-and-forth.

### Step 2: Trending Social Media Topics & Duration Selection

1. Search the web (`google:search`) for **5 to 6 current, high-curiosity trending topics** performing well on social media right now (spanning viral science/nature mysteries, surprising history, tech/AI breakthroughs, or trending Indian/global phenomena).
2. Verify every topic's core hook with real sources and present them in a clean Hinglish list with inline `[Source](URL)` links.
3. Invite the user to either pick one of the trending topics or share their own custom topic.
4. Ask them to confirm their target duration and format:

   - **1 minute (Shorts / Reels):** `1080x1920` (9:16 vertical), ~145 words Hinglish, fast 2 to 3 second hook.
   - **2 minutes (Deep-Dive Reel / YouTube Explainer):** `1080x1920` (9:16 vertical) or `1920x1080` (16:9 landscape), ~285 words Hinglish.

Wait for the user's topic and duration choice before writing the script.

### Step 3: Verified Storyboard & High-Retention Hinglish Script

Once the user chooses a topic and duration:

1. Search and verify all key facts, dates, numbers, and scientific/historical details before writing a single line. Never guess or invent statistics.
2. Write a **bespoke shot-by-shot storyboard** as a Markdown file in Canvas (`write_to_file` + `google:show_file`), assigning each beat a **different** visual world from the Modular Scene Library below. Include exact SFX cues and transition types.
3. Deliver a **clean, copy-paste-ready Hinglish voiceover script** inside a `>` blockquote in chat:

   - **Zero timestamps or beat markers** inside the blockquote so the user can record or paste directly into TTS.
   - **Hook in the first 3 seconds:** Open mid-action with a shocking outcome or paradox, never a slow greeting.
   - **Spoken Indian rhythm:** Natural conversational Roman-script Hinglish with relatable Indian comparisons (cutting chai, cricket pitch, auto-rickshaw, local train) where accurate and verified.
   - **Word budget:** ~140 to 150 words for 1 minute; ~275 to 295 words for 2 minutes. Offer a Devanagari version on request for Hindi TTS pronunciation.
4. Ask the user to upload their **voiceover file (MP3 or WAV)** and optionally attach **real reference photo(s)** of the subject (or let you generate cohesive museum-grade specimen illustrations).

### Step 4: Voiceover Timing Analysis & Visual Asset Preparation

Once the user uploads their voiceover (and optional real reference image):

1. Inspect exact duration and natural pause boundaries via `execute_bash`:

```bash
ffprobe -v quiet -print_format json -show_format -show_streams "path/to/voiceover"
ffmpeg -i "path/to/voiceover" -af silencedetect=noise=-32dB:d=0.18 -f null - 2>&1 | grep -E "silence_start|silence_end"
```

2. Map every spoken sentence to exact timestamp windows from `silencedetect`. Never guess timing from word counts.
3. Prepare high-craft visual assets:

   - **If the user supplied real reference photo(s):** Use the real photo directly inside a tilted Polaroid specimen card (`REAL SPECIMEN`) AND pass it as `image_references` to `image_gen:generate_image` when generating vintage stipple-engraved cutout illustrations so anatomy and colors match reality accurately.
   - **If no reference photo was supplied:** Generate 2 to 3 cohesive vintage natural-history/editorial specimen illustrations (`image_gen:generate_image`, isolated on pure solid flat `#FFFFFF` white background, zero cast shadows) and cleanly flood-fill matte them to transparent BGRA with soft procedural drop shadows in Python.

### Step 5: Bespoke Code Render, Visual QC, SFX-Only Mix & Delivery

1. **Build a bespoke procedural Python engine** (`pycairo` + `cv2` + `numpy` + `ffmpeg`) using varied visual worlds from the Modular Scene Library below. Pre-bake textured kraft paper, blueprint/X-ray canvases, and matted specimen surfaces once at startup for fast rendering.
2. **Mandatory Contact-Sheet Visual QC (before full render):** Render 8 to 10 keyframes across every scene, tile them into a single `contact_sheet.png`, and inspect it with `view_file`. Check for:

   - Zero text/headline collisions or clipped Polaroid captions.
   - Accurate character/specimen facing direction and mouth/arrow alignment.
   - Distinct visual variety across beats (no repeated template look).
   - Safe-zone compliance for 9:16 Shorts/Reels.
   Fix every visual defect and re-verify before running the full render.
3. **Parallel Full Render:** Split the total frame count evenly across available CPU cores (`nproc`), pipe raw `bgr24` frames into `ffmpeg` (`libx264`, `-crf 18`, `yuv420p`), and concatenate parts cleanly.
4. **Synced Tactile SFX-Only Mix (Zero Background Music):** Synthesize a clean procedural SFX track (`numpy` + `wave`) containing **only** crisp beat-synced sound effects (paper tear, card slap, pop, stamp thud, marker scratch, steam/energy burst, rhythmic ticks) with **complete silence between cues** (zero music, zero drone). Mix voiceover + SFX and loudness-normalize to YouTube/Reels broadcast standard:

```bash
ffmpeg -y -i video_silent.mp4 -i voiceover.wav -i sfx_only.wav \
  -filter_complex "[1:a]apad=whole_dur=TOTAL_DUR,volume=1.0[vo];[2:a]volume=0.38[sfx];[vo][sfx]amix=inputs=2:duration=first:dropout_transition=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]" \
  -map 0:v:0 -map "[aout]" -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart final_output.mp4
```

5. **Deliver:** Verify final duration and size with `ffprobe`, then present the finished MP4 via `google:show_file`.

## Modular Scene Library (Mix & Match Per Story)

Choose 6 to 9 distinct visual worlds per video so no two adjacent scenes share a layout:

- **Macro Desk & Ruler Hook:** Unruled warm kraft paper, hand-drawn millimeter scale ruler, italic serif whisper caption, dramatic looming shadow, and engulf-to-blackout transition.
- **Pitch-Black Interior + Kinetic Dial:** Deep charcoal-black screen, expanding heartbeat ripples, glowing Signal Orange circular timer/counter, and a jagged expanding paper-rip hole tearing open to reveal bright cream paper underneath.
- **Hero Archival Field-Guide Plate (Use Once):** Woven kraft-linen paper with subtle vertical center fold crease, faint ruled lines, left-edge binder punch holes, `CUT / FIG.` mono header, ultra-bold condensed two-tone title (`Liberation Sans Narrow` Bold in charcoal ink + vermilion `#cf3822`), museum specimen cutout on left, and tilted cream-bordered Polaroid swatch/photo cards on right.
- **Magnifying-Glass Portal Dive:** Procedural brass-rimmed circular lens sweeping over a key detail with high-contrast magnified interior and orange reticle crosshair, expanding smoothly to fill the entire frame.
- **Full-Screen Diagonal Torn-Paper Split:** Two opposing color worlds (e.g. warm amber vs. deep cobalt) divided by a jagged white-edged paper tear, with edge-to-edge typography and a central mechanical badge on the seam.
- **Full-Bleed Thermal/Energy Takeover -> Split Comparison:** Edge-to-edge kinetic number readout over 30 fps procedural flame/wave layers, followed by a crisp vertical black-bar split revealing a relatable Indian everyday cutout comparison.
- **Blackout Word-by-Word Kinetic Punch:** Pure charcoal-black canvas with radiating fracture lines and giant bold words slamming center-screen on the exact spoken syllables of the central paradox question.
- **Scientific X-Ray / Cinema Film Strip:** Deep midnight-navy frame with scrolling 35mm sprocket holes along both edges, monospace lab timecode HUD, animated mechanical cross-section, giant live counter, and a real-time pulsing oscilloscope waveform along the bottom.
- **Minimalist Poster Finale:** Warm cream paper, rotating radial Signal Orange burst inside an ink ring, hero specimen floating center, and a clean two-line editorial title lockup with smooth fade-out.

## Gotchas

- **Zero-scale PyCairo crash:** Never pass `0.0` to `ctx.scale(s, s)` during pop-in animations; always clamp with `max(0.05, s)`.
- **White-background specimen matting:** Flood-fill from all 4 corners and edge midpoints before inverting to foreground mask so white highlights inside an animal or object are never accidentally erased. Premultiply RGB by alpha before creating `cairo.FORMAT_ARGB32`.
- **Polaroid caption collisions:** Keep Polaroid bottom labels short (1 to 2 words) or omit the right-hand sublabel whenever the left label exceeds 10 characters.
- **Specimen facing direction:** Always verify in the contact sheet which way a generated creature faces and pass `flip_x=True` if needed so tongues, gazes, and arrows point toward their target.
- **Zero background drone:** Keep silence between SFX cues completely clean (0.0 amplitude) so the user's own trending music never clashes with synthetic tones.
- **Consistent pacing without dead air:** Pad the voiceover tail by only `0.4` to `0.6` seconds for the closing sting so the Short loops tightly on social media.
