"""Procedural 9:16 editorial paper-cutout demo renderer for editorial-paper-shorts."""

from pathlib import Path
import math
import subprocess
import wave

import cairo
import cv2
import numpy as np

W, H = 1080, 1920
FPS = 30
DURATION = 10.0
TOTAL_FRAMES = int(FPS * DURATION)

OUT_DIR = Path(__file__).resolve().parent
SILENT_MP4 = OUT_DIR / "_demo_silent.mp4"
SFX_WAV = OUT_DIR / "_demo_sfx.wav"
FINAL_MP4 = OUT_DIR / "demo_editorial_shorts.mp4"
CONTACT_SHEET = OUT_DIR / "contact_sheet.png"


def make_paper_texture(seed: int, base_rgb: tuple[int, int, int], grain: int = 10) -> np.ndarray:
    """Pre-bake a warm textured paper surface as BGR uint8."""
    rng = np.random.default_rng(seed)
    noise = rng.integers(-grain, grain + 1, size=(H, W, 1), dtype=np.int16)
    base = np.zeros((H, W, 3), dtype=np.int16)
    base[:, :, 0] = base_rgb[2]
    base[:, :, 1] = base_rgb[1]
    base[:, :, 2] = base_rgb[0]
    tex = np.clip(base + noise, 0, 255).astype(np.uint8)
    return tex


def bgr_to_cairo_surface(bgr: np.ndarray) -> cairo.ImageSurface:
    """Convert BGR uint8 image to a Cairo ARGB32 surface."""
    bgra = cv2.cvtColor(bgr, cv2.COLOR_BGR2BGRA)
    return cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, bgr.shape[1], bgr.shape[0])


def draw_centered_text(ctx: cairo.Context, text: str, cx: float, cy: float, size: float,
                       color: tuple[float, float, float], bold: bool = True,
                       font: str = "Arial") -> None:
    """Draw centered text on a Cairo context."""
    ctx.select_font_face(
        font,
        cairo.FONT_SLANT_NORMAL,
        cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL,
    )
    ctx.set_font_size(size)
    ext = ctx.text_extents(text)
    ctx.set_source_rgb(*color)
    ctx.move_to(cx - ext.width / 2 - ext.x_bearing, cy - ext.height / 2 - ext.y_bearing)
    ctx.show_text(text)


def draw_polaroid(ctx: cairo.Context, cx: float, cy: float, w: float, h: float,
                  angle_deg: float, accent: tuple[float, float, float],
                  label: str, sub: str, scale: float) -> None:
    """Draw a tilted cream-bordered Polaroid swatch card."""
    s = max(0.05, scale)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(math.radians(angle_deg))
    ctx.scale(s, s)

    # Drop shadow
    ctx.set_source_rgba(0.08, 0.07, 0.06, 0.22)
    ctx.rectangle(-w / 2 + 10, -h / 2 + 14, w, h)
    ctx.fill()

    # Cream card
    ctx.set_source_rgb(0.97, 0.95, 0.90)
    ctx.rectangle(-w / 2, -h / 2, w, h)
    ctx.fill()

    # Ink border
    ctx.set_source_rgb(0.15, 0.14, 0.12)
    ctx.set_line_width(3)
    ctx.rectangle(-w / 2, -h / 2, w, h)
    ctx.stroke()

    # Swatch window
    pad = 18
    sw_h = h - 85
    ctx.set_source_rgb(*accent)
    ctx.rectangle(-w / 2 + pad, -h / 2 + pad, w - 2 * pad, sw_h)
    ctx.fill()

    # Labels
    draw_centered_text(ctx, label, 0, h / 2 - 42, 26, (0.12, 0.11, 0.10), bold=True)
    draw_centered_text(ctx, sub, 0, h / 2 - 16, 18, (0.45, 0.42, 0.38), bold=False)
    ctx.restore()


def draw_specimen(ctx: cairo.Context, cx: float, cy: float, step_t: float) -> None:
    """Draw a procedural vintage camera/eye specimen cutout."""
    ctx.save()
    ctx.translate(cx, cy + math.sin(step_t * 2.5) * 6)

    # Outer cutout backing
    ctx.set_source_rgba(0.08, 0.07, 0.06, 0.20)
    ctx.arc(10, 14, 155, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(0.98, 0.96, 0.91)
    ctx.arc(0, 0, 155, 0, 2 * math.pi)
    ctx.fill()

    # Brass outer ring
    ctx.set_source_rgb(0.76, 0.57, 0.24)
    ctx.set_line_width(14)
    ctx.arc(0, 0, 130, 0, 2 * math.pi)
    ctx.stroke()

    # Deep ink iris
    ctx.set_source_rgb(0.11, 0.10, 0.09)
    ctx.arc(0, 0, 102, 0, 2 * math.pi)
    ctx.fill()

    # Vermilion aperture blades
    ctx.set_source_rgb(0.81, 0.22, 0.13)
    ctx.set_line_width(6)
    for i in range(8):
        a = i * (math.pi / 4) + step_t * 0.4
        ctx.move_to(math.cos(a) * 34, math.sin(a) * 34)
        ctx.line_to(math.cos(a + 0.5) * 92, math.sin(a + 0.5) * 92)
        ctx.stroke()

    # Specular dot
    ctx.set_source_rgb(0.98, 0.96, 0.91)
    ctx.arc(-28, -28, 16, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def render_frame(frame_idx: int, kraft_bg: np.ndarray, cream_bg: np.ndarray) -> np.ndarray:
    """Render one 1080x1920 BGR frame."""
    t = frame_idx / FPS
    step_t = (frame_idx // 2) * (2 / FPS)  # 12-15 fps stop-motion boil

    if t < 2.5:
        # Beat 1: Macro Desk & Kinetic Dial Hook + Paper Rip Portal
        bg = kraft_bg.copy()
        surf = bgr_to_cairo_surface(bg)
        ctx = cairo.Context(surf)

        # Millimeter ruler along safe-zone top
        ctx.set_source_rgb(0.16, 0.14, 0.12)
        ctx.set_line_width(2)
        ctx.move_to(90, 250)
        ctx.line_to(990, 250)
        ctx.stroke()
        for x in range(100, 990, 20):
            tick = 24 if (x - 100) % 100 == 0 else 12
            ctx.move_to(x, 250)
            ctx.line_to(x, 250 + tick)
            ctx.stroke()

        # Kinetic Signal Orange Dial
        prog = min(1.0, t / 2.0)
        ctx.set_source_rgba(0.91, 0.35, 0.11, 0.20)
        ctx.arc(540, 880, 230 + math.sin(step_t * 8) * 8, 0, 2 * math.pi)
        ctx.fill()

        ctx.set_source_rgb(0.91, 0.35, 0.11)
        ctx.set_line_width(18)
        ctx.arc(540, 880, 190, -math.pi / 2, -math.pi / 2 + prog * 2 * math.pi)
        ctx.stroke()

        val = max(0.0, 3.0 - t * 1.2)
        draw_centered_text(ctx, f"{val:0.1f}s", 540, 875, 110, (0.11, 0.10, 0.09), bold=True)
        draw_centered_text(ctx, "STOP USING TEMPLATES", 540, 1180, 52, (0.81, 0.22, 0.13), bold=True)
        draw_centered_text(ctx, "EDITORIAL PAPER ENGINE", 540, 1255, 30, (0.35, 0.32, 0.28), bold=False)

        # Paper-rip portal transition into Beat 2
        if t > 2.05:
            rip = (t - 2.05) / 0.45
            radius = max(0.05, rip * 1250)
            ctx.set_source_rgb(0.97, 0.94, 0.88)
            ctx.begin_path() if hasattr(ctx, "begin_path") else None
            pts = 18
            for i in range(pts + 1):
                ang = (i / pts) * 2 * math.pi
                jag = 1.0 + 0.12 * math.sin(i * 5.7)
                px = 540 + math.cos(ang) * radius * jag
                py = 960 + math.sin(ang) * radius * jag
                if i == 0:
                    ctx.move_to(px, py)
                else:
                    ctx.line_to(px, py)
            ctx.close_path()
            ctx.fill()

    elif t < 5.2:
        # Beat 2: Hero Archival Field-Guide Plate (Used Once)
        lt = t - 2.5
        bg = cream_bg.copy()
        surf = bgr_to_cairo_surface(bg)
        ctx = cairo.Context(surf)

        # Vertical center fold crease
        ctx.set_source_rgba(0.45, 0.40, 0.33, 0.18)
        ctx.set_line_width(4)
        ctx.move_to(540, 0)
        ctx.line_to(540, H)
        ctx.stroke()

        # Binder punch holes (left safe margin)
        for py in (420, 960, 1500):
            ctx.set_source_rgb(0.22, 0.20, 0.18)
            ctx.arc(105, py, 16, 0, 2 * math.pi)
            ctx.fill()

        # Header & Two-tone condensed headline
        draw_centered_text(ctx, "CUT / FIG. 01  —  ARCHIVAL PLATE", 540, 285, 24, (0.42, 0.38, 0.33), bold=False)
        draw_centered_text(ctx, "WHY 90% SHORTS", 540, 385, 76, (0.11, 0.10, 0.09), bold=True)
        draw_centered_text(ctx, "FAIL IN 3 SEC", 540, 470, 76, (0.81, 0.22, 0.13), bold=True)

        # Specimen cutout on left
        draw_specimen(ctx, 320, 880, step_t)

        # Tilted Polaroid swatch cards on right
        p1_s = min(1.0, lt / 0.35)
        p2_s = min(1.0, max(0.0, lt - 0.25) / 0.35)
        draw_polaroid(ctx, 730, 770, 300, 330, -5.5, (0.91, 0.35, 0.11), "HOOK: 3.0s", "STOP-MOTION", p1_s)
        draw_polaroid(ctx, 710, 1180, 300, 330, 4.5, (0.13, 0.27, 0.44), "SFX ONLY", "-14 LUFS", p2_s)

    elif t < 7.8:
        # Beat 3: Blackout Word-by-Word Kinetic Punch
        lt = t - 5.2
        bg = np.full((H, W, 3), (18, 19, 20), dtype=np.uint8)
        surf = bgr_to_cairo_surface(bg)
        ctx = cairo.Context(surf)

        # Radiating fracture lines
        ctx.set_source_rgba(0.95, 0.92, 0.86, 0.16)
        ctx.set_line_width(2)
        for i in range(16):
            ang = i * (2 * math.pi / 16) + 0.1 * math.sin(step_t * 6 + i)
            ctx.move_to(540 + math.cos(ang) * 180, 960 + math.sin(ang) * 180)
            ctx.line_to(540 + math.cos(ang) * 780, 960 + math.sin(ang) * 780)
            ctx.stroke()

        words = [
            (0.0, "ZERO", (0.97, 0.95, 0.90)),
            (0.55, "TEMPLATES.", (0.91, 0.35, 0.11)),
            (1.25, "PURE", (0.97, 0.95, 0.90)),
            (1.80, "CRAFT.", (0.81, 0.22, 0.13)),
        ]
        active_word, active_col = words[0][1], words[0][2]
        for start, w, col in words:
            if lt >= start:
                active_word, active_col = w, col

        draw_centered_text(ctx, active_word, 540, 940, 118, active_col, bold=True)
        draw_centered_text(ctx, "BESPOKE CODE RENDER", 540, 1100, 28, (0.65, 0.62, 0.58), bold=False)

    else:
        # Beat 4: Minimalist Poster Finale
        lt = t - 7.8
        bg = cream_bg.copy()
        surf = bgr_to_cairo_surface(bg)
        ctx = cairo.Context(surf)

        # Rotating radial Signal Orange burst inside ink ring
        ctx.save()
        ctx.translate(540, 740)
        ctx.rotate(lt * 0.7)
        ctx.set_source_rgb(0.91, 0.35, 0.11)
        for i in range(12):
            a = i * (2 * math.pi / 12)
            ctx.move_to(0, 0)
            ctx.arc(0, 0, 210, a, a + 0.16)
            ctx.close_path()
            ctx.fill()
        ctx.restore()

        ctx.set_source_rgb(0.11, 0.10, 0.09)
        ctx.set_line_width(8)
        ctx.arc(540, 740, 225, 0, 2 * math.pi)
        ctx.stroke()

        draw_specimen(ctx, 540, 740, step_t)
        draw_centered_text(ctx, "EDITORIAL PAPER SHORTS", 540, 1120, 58, (0.11, 0.10, 0.09), bold=True)
        draw_centered_text(ctx, "SKILL BY @BIPINONE", 540, 1195, 36, (0.81, 0.22, 0.13), bold=True)

        # Smooth fade-out on final 0.5s
        if lt > 1.7:
            alpha = min(1.0, (lt - 1.7) / 0.5)
            ctx.set_source_rgba(0.97, 0.94, 0.88, alpha)
            ctx.rectangle(0, 0, W, H)
            ctx.fill()

    buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape((H, W, 4))
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)


def synthesize_sfx(path: Path) -> None:
    """Synthesize clean tactile SFX track with complete silence between cues."""
    sr = 44100
    n = int(sr * DURATION)
    audio = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(7)

    def add_pop(t_sec: float, freq: float, dur: float, amp: float) -> None:
        i0 = int(t_sec * sr)
        m = int(dur * sr)
        if i0 + m >= n:
            return
        tt = np.linspace(0, dur, m, endpoint=False)
        env = np.exp(-tt * 28.0)
        audio[i0:i0 + m] += (np.sin(2 * math.pi * freq * np.exp(-tt * 8) * tt) * env * amp).astype(np.float32)

    def add_rip(t_sec: float, dur: float, amp: float) -> None:
        i0 = int(t_sec * sr)
        m = int(dur * sr)
        if i0 + m >= n:
            return
        tt = np.linspace(0, dur, m, endpoint=False)
        env = np.sin(math.pi * tt / dur) ** 0.8
        noise = rng.uniform(-1.0, 1.0, m)
        audio[i0:i0 + m] += (noise * env * amp).astype(np.float32)

    add_pop(0.05, 220, 0.14, 0.45)
    add_rip(2.05, 0.42, 0.35)
    add_pop(2.55, 160, 0.16, 0.55)
    add_pop(2.85, 260, 0.12, 0.45)
    add_pop(5.20, 110, 0.22, 0.65)
    add_pop(5.75, 130, 0.20, 0.60)
    add_pop(6.45, 145, 0.20, 0.60)
    add_pop(7.00, 120, 0.24, 0.65)
    add_rip(7.80, 0.25, 0.25)
    add_pop(7.90, 320, 0.18, 0.50)

    pcm = np.clip(audio * 32767, -32767, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def main() -> None:
    kraft_bg = make_paper_texture(1, (242, 234, 220), grain=9)
    cream_bg = make_paper_texture(2, (247, 241, 227), grain=7)

    cmd_vid = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "bgr24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-pix_fmt", "yuv420p", str(SILENT_MP4),
    ]
    proc = subprocess.Popen(cmd_vid, stdin=subprocess.PIPE)

    qc_indices = [15, 65, 95, 130, 165, 200, 250, 285]
    qc_frames = []

    for i in range(TOTAL_FRAMES):
        frame = render_frame(i, kraft_bg, cream_bg)
        proc.stdin.write(frame.tobytes())
        if i in qc_indices:
            qc_frames.append(cv2.resize(frame, (270, 480)))

    proc.stdin.close()
    proc.wait()

    # Save 4x2 contact sheet for visual QC
    row1 = np.hstack(qc_frames[:4])
    row2 = np.hstack(qc_frames[4:])
    cv2.imwrite(str(CONTACT_SHEET), np.vstack([row1, row2]))

    # Synthesize SFX and mux with -14 LUFS loudnorm
    synthesize_sfx(SFX_WAV)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(SILENT_MP4), "-i", str(SFX_WAV),
        "-filter_complex", "[1:a]volume=0.85,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
        "-map", "0:v:0", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        str(FINAL_MP4),
    ], check=True)

    SILENT_MP4.unlink(missing_ok=True)
    SFX_WAV.unlink(missing_ok=True)
    print(f"Rendered: {FINAL_MP4} ({FINAL_MP4.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
