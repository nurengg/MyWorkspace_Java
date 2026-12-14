#!/usr/bin/env python3
"""render_short.py - turn a Short script (JSON) into a 1080x1920 faceless MP4.

    python3 render_short.py scripts/ready/01-ai-lies.json queue/
    python3 render_short.py scripts/ready/*.json queue/        # several at once

Writes <id>.mp4 and <id>.txt (title, description, hashtags) into the output folder.
Every frame carries the ~NM++ signature in the bottom-right corner.

Needs: Python 3, Pillow, numpy, ffmpeg on PATH.
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (11, 11, 18)
WHITE, YELLOW = (255, 255, 255), (255, 214, 10)
SIGNATURE = "~NM++"
TEXT_MAX_W = 900
TEXT_CENTER_Y = int(H * 0.42)          # above YouTube's bottom UI
POP = 0.18                             # seconds for a beat's pop-in

FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/inter",
             os.path.expanduser("~/Library/Fonts"), "/Library/Fonts", "C:/Windows/Fonts"]

def font(names, size):
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    for n in ["DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf"]:
        try: return ImageFont.truetype(n, size)
        except OSError: pass
    return ImageFont.load_default(size)

F_MAIN = font(["Inter-Black.otf", "Inter-ExtraBold.otf", "Inter-Bold.otf"], 96)
F_SIG = font(["Inter-Bold.otf", "Inter-SemiBold.otf"], 44)

def norm(w): return re.sub(r"[^\w']", "", w).lower()

def highlight_mask(words, hl):
    target = [norm(x) for x in hl.split()]
    n, out = len(target), [False] * len(words)
    for i in range(len(words) - n + 1):
        if [norm(w) for w in words[i:i + n]] == target:
            for j in range(i, i + n): out[j] = True
            break
    return out

def text_layer(text, hl):
    """Render one beat's text, centered, wrapped, keyword highlighted, to an RGBA image."""
    words = text.split()
    mask = highlight_mask(words, hl)
    space = F_MAIN.getlength(" ")
    lines, cur, cur_w = [], [], 0
    for w, m in zip(words, mask):
        ww = F_MAIN.getlength(w)
        if cur and cur_w + space + ww > TEXT_MAX_W:
            lines.append(cur); cur, cur_w = [], 0
        cur_w += (space if cur else 0) + ww
        cur.append((w, m, ww))
    if cur: lines.append(cur)
    asc, desc = F_MAIN.getmetrics()
    lh = int((asc + desc) * 1.12)
    img = Image.new("RGBA", (W, lh * len(lines) + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for li, line in enumerate(lines):
        lw = sum(x[2] for x in line) + space * (len(line) - 1)
        x, y = (W - lw) / 2, 20 + li * lh
        for w, m, ww in line:
            d.text((x, y), w, font=F_MAIN, fill=YELLOW if m else WHITE,
                   stroke_width=3, stroke_fill=(0, 0, 0))
            x += ww + space
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    shadow.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda a: a * 0.6))
    return Image.alpha_composite(shadow, img)

def signature_layer():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    tw = F_SIG.getlength(SIGNATURE)
    asc, desc = F_SIG.getmetrics()
    x, y = W - 40 - tw, H - 40 - (asc + desc)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((x + 2, y + 2), SIGNATURE, font=F_SIG, fill=(0, 0, 0, 200))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(img)
    d.text((x, y), SIGNATURE, font=F_SIG, fill=(255, 255, 255, 180))
    return img

# background: two slow-moving glows, computed small and upscaled
SW, SH = 270, 480
yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)

def background(t):
    out = np.zeros((SH, SW, 3), np.float32) + np.array(BG, np.float32)
    for cx, cy, r, col, sp, ph in [(0.3, 0.3, 0.55, (110, 40, 200), 0.23, 0.0),
                                   (0.7, 0.7, 0.5, (0, 140, 200), 0.17, 2.0)]:
        px = (cx + 0.15 * np.sin(t * sp * 2 * np.pi / 3 + ph)) * SW
        py = (cy + 0.10 * np.cos(t * sp * 2 * np.pi / 4 + ph)) * SH
        dist = np.sqrt((xx - px) ** 2 + (yy - py) ** 2) / (r * SW)
        g = np.clip(1 - dist, 0, 1) ** 2 * 0.55
        out += g[..., None] * np.array(col, np.float32)
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")
    return img.resize((W, H), Image.BILINEAR).convert("RGBA")

def ease_out(x): return 1 - (1 - x) ** 3

def render(script_path, out_dir):
    s = json.load(open(script_path, encoding="utf-8"))
    beats = s["beats"]
    total = sum(b["dur"] for b in beats)
    layers = [text_layer(b["text"], b.get("hl", "")) for b in beats]
    sig = signature_layer()
    os.makedirs(out_dir, exist_ok=True)
    mp4 = os.path.join(out_dir, s["id"] + ".mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    starts, acc = [], 0.0
    for b in beats: starts.append(acc); acc += b["dur"]
    for f in range(int(round(total * FPS))):
        t = f / FPS
        bi = max(i for i, st in enumerate(starts) if st <= t)
        local = t - starts[bi]
        frame = background(t)
        layer = layers[bi]
        k = ease_out(min(local / POP, 1.0))
        scale = 0.86 + 0.14 * k
        lw, lh = int(layer.width * scale), int(layer.height * scale)
        l = layer.resize((lw, lh), Image.BILINEAR)
        if k < 1:
            l.putalpha(l.getchannel("A").point(lambda a, k=k: int(a * k)))
        frame.alpha_composite(l, ((W - lw) // 2, TEXT_CENTER_Y - lh // 2))
        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, W, 8], fill=(40, 40, 52, 255))
        d.rectangle([0, 0, int(W * t / total), 8], fill=YELLOW)
        frame.alpha_composite(sig)
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait() != 0: sys.exit(f"ffmpeg failed on {script_path}")
    with open(os.path.join(out_dir, s["id"] + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(f"TITLE\n{s['title']}\n\nDESCRIPTION\n{s['description']}\n\n{' '.join(s['hashtags'])}\n")
    print(f"{mp4}  {total:.1f}s")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(1)
    for p in a[:-1]: render(p, a[-1])
