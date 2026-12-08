# Editorial Paper Shorts — AI Video Director & Code Renderer (`SKILL.md`)

[![Author](https://img.shields.io/badge/Author-%40bipinone-orange?style=flat-square)](https://github.com/bipinone)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Format](https://img.shields.io/badge/Format-9%3A16%20Shorts%20%7C%2016%3A9%20YouTube-red?style=flat-square)](#)
[![Audio](https://img.shields.io/badge/Audio--14%20LUFS%20SFX--Only-green?style=flat-square)](#)

> **Created by [@bipinone](https://github.com/bipinone)**  
> An end-to-end **AI Agent Skill** for directing, scripting, and code-rendering **high-retention YouTube Shorts, Instagram Reels, and 2-minute Hinglish explainers** in a bespoke **editorial paper-cutout** motion style using Python (`pycairo`, `OpenCV`, `NumPy`, `FFmpeg`).

---

> **Why This Exists (Free Alternative to Paid Workflows):** Creators often spend heavy money on paid editing tools or expensive **Claude** subscriptions to produce this exact style of high-retention paper-cutout Shorts & Reels. With this open-source skill, you can now generate the same studio-grade videos **for free using Gemini** — right from topic research to final 1080p MP4 render.

---

## Why Editorial Paper Shorts?

Most AI video generators rely on repetitive static templates that social algorithms penalize. **Editorial Paper Shorts** enforces an **Anti-Template Standard**:

- **Zero Repeated Layouts:** 9 modular visual worlds (Macro Desk & Ruler Hook, Pitch-Black Kinetic Dial, Hero Archival Field-Guide Plate, Magnifying-Glass Portal Dive, Diagonal Torn-Paper Split, Thermal Energy Takeover, Blackout Word-by-Word Kinetic Punch, 35mm Scientific X-Ray Strip, Minimalist Poster Finale).
- **Tactile Stop-Motion Rhythm:** 12 fps ("on twos") handcrafted paper cutout motion + 30 fps smooth portal transitions.
- **Strict 9:16 Social Safe Zones:** Engineered for **YouTube Shorts** and **Instagram Reels** (`1080x1920`, primary content inside `x: 80..920`, `y: 220..1580`) so UI buttons and captions never block visuals.
- **Broadcast-Ready SFX-Only Audio (`-14 LUFS`):** Clean voiceover + procedural tactile SFX (`paper tear`, `card slap`, `stamp thud`, `marker scratch`) with **zero background music** so creators can layer trending Reels/Shorts audio cleanly.

---

## 5-Step Production Workflow

| Step | Stage | What Happens |
| :--- | :--- | :--- |
| **1** | **Skill Activation** | Activates `editorial-paper-shorts` workflow immediately |
| **2** | **Topic & Duration** | Researches 5–6 viral/trending topics with verified sources; selects **1-min Short/Reel (9:16)** or **2-min Explainer (9:16 / 16:9)** |
| **3** | **Storyboard & Script** | Fact-checked shot-by-shot Markdown storyboard + copy-paste Hinglish voiceover script (3-second hook) |
| **4** | **Audio & Asset Prep** | `ffmpeg silencedetect` timestamp mapping + specimen matting / reference Polaroid cards |
| **5** | **Render & Visual QC** | Contact-sheet visual QC -> parallel multi-core `pycairo` + `ffmpeg` render -> `-14 LUFS` SFX mix |

---

## How to Use (Step-by-Step)

### 1. Install the Skill in Chat
1. Open a new **Task** and select **Deep Analysis** / **Gemini Neon** (or your preferred AI model).
2. Download [`SKILL.md`](SKILL.md) from this repo and **upload it into the chat**.
3. Send:
   > *"Install this skill."*

### 2. Tag `@editorial-paper-shorts` & Create Videos
Once installed, tag the skill with **`@editorial-paper-shorts`** in any of these 3 ways:

- **Option A — Full Auto (Topic Research -> Video):**
  > *"`@editorial-paper-shorts` Find trending topics and build a 1-minute Hinglish Short."*
- **Option B — From Your Script or Topic:**
  > *"`@editorial-paper-shorts` Here is my topic / voiceover script — create the storyboard and visual plan."*
- **Option C — Direct Voiceover + Reference Images (Fastest):**
  1. Upload your **voiceover audio** (`.mp3` or `.wav`).
  2. *(Optional)* Attach **real reference photo(s)** of your subject.
  3. Tag **`@editorial-paper-shorts`** and say:
     > *"Create the video from this voiceover and reference image."*

Every rendered video uses strict 9:16 safe zones, `-14 LUFS` broadcast loudness, and SFX-only audio (zero background music) so you can add trending Reels/Shorts music cleanly.

> **Customization Tip:** `9:16` (`1080x1920`) and `16:9` (`1920x1080`) are built in by default. Want a **custom video size / aspect ratio** (like `1:1` or `4:5`), or something applied to **every** video automatically (like your own `yourdomain.com` watermark, custom background sound effects/music, brand colors, or channel sign-off)? Just tell Gemini: *"Add a rule to this skill for [your requirement]"* — and it will update your `SKILL.md` permanently.

---

## Manual Installation (CLI / Local)

Copy [`SKILL.md`](SKILL.md) into your AI coding assistant's skills directory:

- **Antigravity / Gemini CLI:**
  ```text
  ~/.gemini/antigravity-cli/skills/editorial-paper-shorts/SKILL.md
  ```
- **Claude Code:**
  ```text
  ~/.claude/skills/editorial-paper-shorts/SKILL.md
  ```

### Python & System Dependencies

```bash
pip install pycairo opencv-python numpy
```

Ensure `ffmpeg` and `ffprobe` are installed and available in your `PATH`.

---

## Demo Output (Rendered with This Skill)

A 10-second `9:16` (`1080x1920`, 30 fps) editorial paper-cutout demo rendered directly in Python using [`examples/render_demo.py`](examples/render_demo.py) with synced `-14 LUFS` SFX-only audio:

- **Video:** [`examples/demo_editorial_shorts.mp4`](examples/demo_editorial_shorts.mp4)
- **Visual QC Contact Sheet:**

![Editorial Paper Shorts Contact Sheet](examples/contact_sheet.png)

---

## Keywords & Use Cases

`ai-video-generator` · `youtube-shorts-automation` · `instagram-reels-generator` · `hinglish-scripts` · `pycairo` · `ffmpeg` · `stop-motion-animation` · `agent-skill` · `paper-cutout` · `claude-skills` · `antigravity-skills`

---

## License

MIT License — Copyright (c) 2026 [bipinone](https://github.com/bipinone)
