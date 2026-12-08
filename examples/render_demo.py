"""1080p Evidence-Board + Vintage 2D Silent-Film demo renderer for hindi-evidence-board-documentary."""

from pathlib import Path
import math
import subprocess
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FPS = 30
DURATION = 10.0
TOTAL_FRAMES = int(FPS * DURATION)

OUT_DIR = Path(__file__).resolve().parent
SILENT_MP4 = OUT_DIR / "_demo_silent.mp4"
SFX_WAV = OUT_DIR / "_demo_soundbed.wav"
FINAL_MP4 = OUT_DIR / "demo_hindi_documentary.mp4"
CONTACT_SHEET = OUT_DIR / "contact_sheet.png"

# Palette from references/style-guide.md
TEAL_BGR = (42, 40, 22)
CREAM_RGB = (234, 227, 210)
RED_RGB = (208, 49, 45)
RED_BGR = (45, 49, 208)
SEPIA_BG_BGR = (172, 208, 226)
INK_BGR = (26, 38, 52)


def load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/courbd.ttf" if bold else "C:/Windows/Fonts/cour.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


FONT_LG = load_font(54, True)
FONT_MD = load_font(34, True)
FONT_SM = load_font(24, False)


def make_card(w: int, h: int, title: str, lines: list[str], badge: str | None = None) -> np.ndarray:
    """Create a cream-bordered dossier card as BGR uint8."""
    img = Image.new("RGB", (w, h), CREAM_RGB)
    draw = ImageDraw.Draw(img)
    draw.rectangle([8, 8, w - 9, h - 9], outline=(60, 55, 48), width=3)
    draw.rectangle([28, 26, w - 28, 92], fill=(32, 30, 28))
    draw.text((44, 42), title, fill=CREAM_RGB, font=FONT_MD)

    y = 122
    for idx, ln in enumerate(lines):
        col = RED_RGB if idx == len(lines) - 1 else (38, 35, 32)
        draw.text((40, y), ln, fill=col, font=FONT_SM)
        y += 42

    if badge:
        bx0, by0, bx1, by1 = w - 265, h - 96, w - 28, h - 28
        draw.rectangle([bx0, by0, bx1, by1], outline=RED_RGB, width=5)
        draw.text((bx0 + 16, by0 + 16), badge, fill=RED_RGB, font=FONT_MD)

    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def paste_rotated_card(canvas: np.ndarray, card: np.ndarray, cx: float, cy: float, angle_deg: float) -> tuple[float, float]:
    """Composite a tilted card with drop shadow onto canvas; return top-pin world coords."""
    h, w = card.shape[:2]
    pad = 80
    box = np.zeros((h + pad * 2, w + pad * 2, 4), dtype=np.uint8)
    box[pad:pad + h, pad:pad + w, :3] = card
    box[pad:pad + h, pad:pad + w, 3] = 255

    center = (w / 2 + pad, h / 2 + pad)
    M = cv2.getRotationMatrix2D(center, angle_deg, 1.0)
    rot = cv2.warpAffine(box, M, (box.shape[1], box.shape[0]), flags=cv2.INTER_LINEAR)

    x0 = int(cx - rot.shape[1] / 2)
    y0 = int(cy - rot.shape[0] / 2)

    # Drop shadow
    sx0, sy0 = x0 + 14, y0 + 18
    for (ox, oy, alpha_scale) in [(sx0, sy0, 0.35), (x0, y0, 1.0)]:
        x1 = max(0, ox)
        y1 = max(0, oy)
        x2 = min(canvas.shape[1], ox + rot.shape[1])
        y2 = min(canvas.shape[0], oy + rot.shape[0])
        if x2 <= x1 or y2 <= y1:
            continue
        rx1, ry1 = x1 - ox, y1 - oy
        rx2, ry2 = rx1 + (x2 - x1), ry1 + (y2 - y1)
        a = (rot[ry1:ry2, rx1:rx2, 3:4].astype(np.float32) / 255.0) * alpha_scale
        if alpha_scale < 1.0:
            canvas[y1:y2, x1:x2] = (canvas[y1:y2, x1:x2] * (1.0 - a)).astype(np.uint8)
        else:
            fg = rot[ry1:ry2, rx1:rx2, :3].astype(np.float32)
            bg = canvas[y1:y2, x1:x2].astype(np.float32)
            canvas[y1:y2, x1:x2] = (fg * a + bg * (1.0 - a)).astype(np.uint8)

    # Top-center pin coordinate
    rad = math.radians(-angle_deg)
    vx, vy = 0.0, -h * 0.44
    px = cx + vx * math.cos(rad) - vy * math.sin(rad)
    py = cy + vx * math.sin(rad) + vy * math.cos(rad)
    return px, py


def build_world() -> tuple[np.ndarray, tuple[float, float], tuple[float, float]]:
    """Build a 2800x1600 Map Board world canvas with 2 pinned dossier cards."""
    ww, wh = 2800, 1600
    rng = np.random.default_rng(42)
    world = np.full((wh, ww, 3), TEAL_BGR, dtype=np.uint8)

    # Subtle grid lines
    for x in range(0, ww, 100):
        cv2.line(world, (x, 0), (x, wh), (56, 54, 32), 1)
    for y in range(0, wh, 100):
        cv2.line(world, (0, y), (ww, y), (56, 54, 32), 1)

    # Stylized map coastline/contour lines
    pts = np.array([[620, 1180], [740, 860], [680, 560], [920, 340], [1260, 420],
                    [1540, 620], [1360, 880], [1080, 1120], [880, 1340]], np.int32)
    cv2.polylines(world, [pts], True, (85, 85, 58), 4, cv2.LINE_AA)
    cv2.fillPoly(world, [pts], (52, 52, 32))

    # Grain
    noise = rng.integers(-6, 7, size=(wh, ww, 1), dtype=np.int16)
    world = np.clip(world.astype(np.int16) + noise, 0, 255).astype(np.uint8)

    card1 = make_card(540, 360, "CASE FILE: 1971", [
        "LOCATION: ARABIAN SEA / MUMBAI",
        "UNIT: INDIAN NAVY MISSILE SQN",
        "STATUS: DECLASSIFIED DOSSIER",
    ], badge="VERIFIED")
    card2 = make_card(620, 400, "ENCRYPTED CABLE #04", [
        "TARGET: KARACHI HARBOUR DEPOT",
        "TIME: 23:40 HRS IST",
        "EXECUTE OPERATION TRIDENT",
    ], badge="TOP SECRET")

    p1 = paste_rotated_card(world, card1, 920, 740, 4.5)
    p2 = paste_rotated_card(world, card2, 1880, 840, -3.5)
    return world, p1, p2


def draw_vintage_insert(t_local: float, frame_idx: int) -> np.ndarray:
    """Render a 12-fps boiling sepia 2D silent-film cutaway + intertitle."""
    step_f = frame_idx // 2
    rng = np.random.default_rng(step_f + 100)
    frame = np.full((H, W, 3), SEPIA_BG_BGR, dtype=np.uint8)

    if t_local < 1.2:
        # Sepia schematic map + boiling red dashed route
        pts = [(360, 780), (680, 620), (1020, 540), (1460, 380)]
        for i in range(len(pts) - 1):
            ax, ay = pts[i]
            bx, by = pts[i + 1]
            jx, jy = int(rng.integers(-3, 4)), int(rng.integers(-3, 4))
            cv2.line(frame, (ax + jx, ay + jy), (bx + jx, by + jy), RED_BGR, 6, cv2.LINE_AA)

        # Target circle
        cv2.circle(frame, (1460, 380), 68 + int(rng.integers(-3, 4)), RED_BGR, 5, cv2.LINE_AA)
        pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        d = ImageDraw.Draw(pil)
        d.text((340, 830), "MUMBAI ROUTE", fill=(52, 38, 26), font=FONT_MD)
        d.text((1320, 270), "TARGET ZONE", fill=RED_RGB, font=FONT_MD)
        frame = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    else:
        # Silent-film double-bordered intertitle card
        frame[:] = (18, 18, 20)
        pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        d = ImageDraw.Draw(pil)
        d.rectangle([140, 120, W - 140, H - 120], outline=CREAM_RGB, width=5)
        d.rectangle([162, 142, W - 162, H - 142], outline=CREAM_RGB, width=2)
        for cx, cy in [(185, 165), (W - 185, 165), (185, H - 165), (W - 185, H - 165)]:
            d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED_RGB)
        d.text((470, 440), "DECEMBER 4, 1971", fill=RED_RGB, font=FONT_LG)
        d.text((400, 535), "THE NIGHT THAT CHANGED HISTORY", fill=CREAM_RGB, font=FONT_MD)
        frame = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)

    # Film grain & vertical scratch
    noise = rng.integers(-12, 13, size=(H, W, 1), dtype=np.int16)
    frame = np.clip(frame.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    sx = int(rng.integers(200, W - 200))
    cv2.line(frame, (sx, 0), (sx, H), (220, 220, 210), 1)
    return frame


def ease_in_out(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return u * u * (3.0 - 2.0 * u)


def render_frame(fi: int, world: np.ndarray, p1: tuple[float, float], p2: tuple[float, float]) -> np.ndarray:
    t = fi / FPS

    if 5.2 <= t < 7.4:
        frame = draw_vintage_insert(t - 5.2, fi)
        # Iris-in / iris-out
        lt = t - 5.2
        if lt < 0.35:
            r = max(10, int((lt / 0.35) * 1200))
            mask = np.zeros((H, W), dtype=np.uint8)
            cv2.circle(mask, (W // 2, H // 2), r, 255, -1)
            frame = cv2.bitwise_and(frame, frame, mask=mask)
        elif lt > 1.85:
            r = max(10, int(((2.2 - lt) / 0.35) * 1200))
            mask = np.zeros((H, W), dtype=np.uint8)
            cv2.circle(mask, (W // 2, H // 2), r, 255, -1)
            frame = cv2.bitwise_and(frame, frame, mask=mask)
        return frame

    # Continuous camera on evidence board
    board = world.copy()

    # Draw red connecting string from p1 to p2 (animated between 2.2s and 3.6s)
    if t >= 2.2:
        prog = min(1.0, (t - 2.2) / 1.1)
        ex = int(p1[0] + (p2[0] - p1[0]) * prog)
        ey = int(p1[1] + (p2[1] - p1[1]) * prog)
        cv2.line(board, (int(p1[0]), int(p1[1])), (ex, ey), RED_BGR, 6, cv2.LINE_AA)
        cv2.circle(board, (int(p1[0]), int(p1[1])), 12, RED_BGR, -1)
        if prog > 0.98:
            cv2.circle(board, (int(p2[0]), int(p2[1])), 12, RED_BGR, -1)

    # Hand-drawn wobble circle around target line on Card 2 (3.6s+)
    if t >= 3.6:
        cprog = min(1.0, (t - 3.6) / 0.6)
        ang_end = int(360 * cprog)
        cv2.ellipse(board, (1815, 855), (225, 34), -3.5, 0, ang_end, RED_BGR, 5, cv2.LINE_AA)

    # Camera keyframes (cx, cy, zoom)
    if t < 2.5:
        u = ease_in_out(t / 2.5)
        cx = 920 + 60 * u
        cy = 740
        zoom = 1.45 - 0.15 * u
    elif t < 5.2:
        u = ease_in_out((t - 2.5) / 2.2)
        cx = 980 + (1880 - 980) * u
        cy = 740 + (840 - 740) * u
        zoom = 1.30 + 0.15 * math.sin(u * math.pi)
    else:
        u = ease_in_out((t - 7.4) / 1.4)
        cx = 1880 + (1400 - 1880) * u
        cy = 840 + (800 - 840) * u
        zoom = 1.30 - 0.55 * u

    vw = W / zoom
    vh = H / zoom
    x1 = max(0, min(board.shape[1] - vw, cx - vw / 2))
    y1 = max(0, min(board.shape[0] - vh, cy - vh / 2))
    crop = board[int(y1):int(y1 + vh), int(x1):int(x1 + vw)]
    frame = cv2.resize(crop, (W, H), interpolation=cv2.INTER_LINEAR)

    # End title glitch (8.7s - 10.0s)
    if t >= 8.7:
        pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        d = ImageDraw.Draw(pil)
        d.rectangle([0, 0, W, H], fill=(14, 14, 16))
        d.text((510, 470), "POWERED BY BIPINONE", fill=RED_RGB, font=FONT_LG)
        d.text((545, 550), "HINDI EVIDENCE-BOARD ENGINE", fill=CREAM_RGB, font=FONT_MD)
        frame = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
        if t < 8.95:
            frame = np.roll(frame, int((fi % 3 - 1) * 18), axis=1)

    return frame


def synthesize_sound_bed(path: Path) -> None:
    """Synthesize dark ambient drone + pulse + projector clatter + SFX."""
    sr = 44100
    n = int(sr * DURATION)
    tt = np.linspace(0, DURATION, n, endpoint=False)
    rng = np.random.default_rng(11)

    # Dark ambient drone (55 Hz + 82.4 Hz)
    audio = (0.14 * np.sin(2 * math.pi * 55 * tt) + 0.08 * np.sin(2 * math.pi * 82.4 * tt)).astype(np.float32)

    # Subtle rhythmic pulse every 0.6s
    for k in range(int(DURATION / 0.6)):
        i0 = int(k * 0.6 * sr)
        m = int(0.18 * sr)
        if i0 + m < n:
            pt = np.linspace(0, 0.18, m, endpoint=False)
            audio[i0:i0 + m] += (0.22 * np.sin(2 * math.pi * 65 * pt) * np.exp(-pt * 18)).astype(np.float32)

    # Projector clatter during vintage insert (5.2s - 7.4s)
    for ct in np.arange(5.2, 7.4, 1.0 / 24.0):
        i0 = int(ct * sr)
        m = int(0.015 * sr)
        if i0 + m < n:
            audio[i0:i0 + m] += (rng.uniform(-0.18, 0.18, m)).astype(np.float32)

    # Transition whoosh / stamp hit at 8.7s
    i0 = int(8.7 * sr)
    m = int(0.25 * sr)
    pt = np.linspace(0, 0.25, m, endpoint=False)
    audio[i0:i0 + m] += (0.55 * np.sin(2 * math.pi * 95 * pt) * np.exp(-pt * 14)).astype(np.float32)

    pcm = np.clip(audio * 32767, -32767, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def main() -> None:
    world, p1, p2 = build_world()
    cmd_vid = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "bgr24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "22",
        "-pix_fmt", "yuv420p", str(SILENT_MP4),
    ]
    proc = subprocess.Popen(cmd_vid, stdin=subprocess.PIPE)

    qc_indices = [15, 65, 95, 130, 165, 200, 240, 280]
    qc_frames = []

    for fi in range(TOTAL_FRAMES):
        frame = render_frame(fi, world, p1, p2)
        proc.stdin.write(frame.tobytes())
        if fi in qc_indices:
            qc_frames.append(cv2.resize(frame, (480, 270)))

    proc.stdin.close()
    proc.wait()

    row1 = np.hstack(qc_frames[:4])
    row2 = np.hstack(qc_frames[4:])
    cv2.imwrite(str(CONTACT_SHEET), np.vstack([row1, row2]))

    synthesize_sound_bed(SFX_WAV)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(SILENT_MP4), "-i", str(SFX_WAV),
        "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
        "-map", "0:v:0", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        str(FINAL_MP4),
    ], check=True)

    SILENT_MP4.unlink(missing_ok=True)
    SFX_WAV.unlink(missing_ok=True)
    print(f"Rendered: {FINAL_MP4} ({FINAL_MP4.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
