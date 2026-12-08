# Editorial Paper Shorts (`SKILL.md`)

> **By [@bipinone](https://github.com/bipinone)**

An end-to-end AI Agent Skill for directing and code-rendering **high-retention 9:16 (YouTube Shorts / Instagram Reels)** and **16:9 (Explainer)** Hinglish documentary videos in an **editorial paper-cutout** aesthetic using Python (`pycairo`, `OpenCV`, `NumPy`, `FFmpeg`).

---

## Highlights

- **Zero-Template Visual Worlds:** 9 modular scene styles (Macro Desk Hook, Pitch-Black Kinetic Dial, Hero Archival Field-Guide Plate, Magnifying-Glass Portal, Diagonal Torn-Paper Split, Thermal Takeover, Blackout Kinetic Punch, 35mm Scientific X-Ray, Minimalist Poster Finale).
- **Tactile Stop-Motion Rhythm:** 12 fps ("on twos") paper cutout motion + 30 fps smooth portal transitions.
- **Strict 9:16 Safe Zones:** Designed for YouTube Shorts & Instagram Reels (`1080x1920`, safe area `x: 80..920`, `y: 220..1580`).
- **SFX-Only Broadcast Audio (`-14 LUFS`):** Clean voiceover + procedural tactile SFX with zero background music so creators can layer any trending audio track.
- **5-Step Agent Workflow:** Topic research -> Fact-checked storyboard & Hinglish script -> `silencedetect` audio mapping -> Contact-sheet visual QC -> Parallel MP4 render.

---

## Installation

Copy [`SKILL.md`](SKILL.md) into your AI coding assistant's skills directory:

- **Antigravity / Gemini CLI:**
  ```text
  ~/.gemini/antigravity-cli/skills/editorial-paper-shorts/SKILL.md
  ```
- **Claude Code:**
  ```text
  ~/.claude/skills/editorial-paper-shorts/SKILL.md
  ```

### System & Python Dependencies

```bash
pip install pycairo opencv-python numpy
```

Make sure `ffmpeg` and `ffprobe` are installed and available on your `PATH`.

---

## Usage

Once installed, simply prompt your AI assistant:

> *"Use the `editorial-paper-shorts` skill to find trending topics and create a 1-minute Hinglish Short."*

---

## License

MIT License - Copyright (c) 2026 [bipinone](https://github.com/bipinone)
