# SPDX-FileCopyrightText: 2026 Nilton León
# SPDX-License-Identifier: MIT
# Texto de la licencia: LICENSE-MIT.txt
"""Demo original: dos rebotes en 8 s. Requiere Pillow y FFmpeg."""
import argparse
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 540, 960, 30
BG, INK, MUTED, MINT, GOLD = "#101925", "#f5f8ff", "#9eb2c8", "#72e7cd", "#ffce77"
FONT = {s: ImageFont.load_default(size=s) for s in (16, 20, 24, 27, 36, 54)}
FLOOR, R = 683, 36
FIRST, SECOND = 2.0, 4.5


def ramp(value):
    return max(0.0, min(1.0, value))


def frame(i):
    t = i / FPS
    image = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(image)
    d.rounded_rectangle((36, 226, 504, 798), radius=28, fill="#172638", outline="#32465e", width=2)
    for x in range(70, 471, 40):
        for y in range(263, 770, 40):
            d.ellipse((x, y, x + 2, y + 2), fill="#345069")
    d.text((42, 76), "TU PRIMER REEL  /  DEMO 01", fill=MINT, font=FONT[20])
    d.text((40, 110), "Dos rebotes", fill=INK, font=FONT[54])
    d.text((44, 182), "Python + Pillow + FFmpeg", fill=MUTED, font=FONT[24])
    d.line((68, FLOOR, 471, FLOOR), fill="#7b97ae", width=3)
    if t <= FIRST:
        lift = 225 * (1 - (t / FIRST) ** 2)
    elif t <= SECOND:
        u = (t - FIRST) / (SECOND - FIRST)
        lift = 185 * 4 * u * (1 - u)
    elif t < 5.65:
        u = (t - SECOND) / (5.65 - SECOND)
        lift = 78 * 4 * u * (1 - u)
    else:
        lift = 0
    # El círculo se detiene justo donde señala la flecha.
    x = 134 + 225 * ramp(t / SECOND)
    y = FLOOR - R - lift
    shadow = 42 - 21 * ramp(lift / 240)
    d.ellipse((x - shadow, FLOOR - 5, x + shadow, FLOOR + 8), fill="#0d1621")
    if t >= SECOND:
        d.line((283, 718, 343, 685), fill=GOLD, width=5)
        d.polygon([(347, 682), (330, 682), (338, 697)], fill=GOLD)
        d.text((80, 717), "Segundo contacto", fill=GOLD, font=FONT[20])
    d.ellipse((x - R, y - R, x + R, y + R), fill=MINT, outline="#bafae8", width=2)
    d.ellipse((x - 19, y - 19, x - 7, y - 7), fill="#c6fff3")
    for j, start in enumerate((FIRST, SECOND)):
        bx = 78 + j * 144
        active = t >= start
        d.rounded_rectangle((bx, 267, bx + 133, 304), radius=16, fill=MINT if active else "#304257")
        d.text((bx + 17, 276), f"REBOTE {j + 1}", fill=BG if active else INK, font=FONT[16])
    d.rounded_rectangle((44, 849, 496, 857), radius=4, fill="#304257")
    d.rounded_rectangle((44, 849, 44 + max(1, int(452 * (i + 1) / (8 * FPS))), 857), radius=4, fill=MINT)
    d.text((44, 877), "ANIMACIÓN 2D  /  30 FPS", fill=MUTED, font=FONT[20])
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, default=Path("dos-rebotes.mp4"))
    parser.add_argument("--portada", type=Path)
    args = parser.parse_args()
    ffmpeg = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}",
        "-framerate", str(FPS), "-i", "pipe:0",
        "-vf", "scale=1080:1920:flags=bicubic,setsar=1",
        "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "22",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(args.salida),
    ]
    with subprocess.Popen(ffmpeg, stdin=subprocess.PIPE) as process:
        assert process.stdin is not None
        try:
            for i in range(8 * FPS):
                process.stdin.write(frame(i).tobytes())
        finally:
            process.stdin.close()
        if process.wait():
            raise SystemExit("FFmpeg no pudo crear el MP4.")
    if args.portada:
        frame(6 * FPS).resize((270, 480), Image.Resampling.LANCZOS).save(args.portada, quality=86)


if __name__ == "__main__":
    main()
