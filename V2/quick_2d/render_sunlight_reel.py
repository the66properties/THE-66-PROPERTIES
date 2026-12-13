#!/usr/bin/env python3
"""Render a simple original 2D vertical explainer reel with Pillow + FFmpeg."""
from __future__ import annotations
import math
import os
import subprocess
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DURATION = 720, 1280, 30, 30
OUT = Path('V2/quick_2d/sunlight_is_old_reel.mp4')
VOICE = Path('V2/quick_2d/narration.mp3')

NAVY = (9, 18, 43)
INK = (20, 31, 55)
CREAM = (255, 248, 224)
YELLOW = (255, 194, 66)
CORAL = (255, 117, 93)
BLUE = (87, 177, 255)
MINT = (117, 231, 196)


def font(size: int, bold: bool = False):
    candidates = [
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        '/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf',
    ]
    for p in candidates:
        if Path(p).is_file():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

FONTS = {k: font(v, k in ('title', 'bold')) for k, v in {
    'title': 62, 'bold': 43, 'body': 33, 'small': 24, 'number': 92
}.items()}


def ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def center_text(d, text, y, f, fill, spacing=10):
    box = d.multiline_textbbox((0, 0), text, font=f, align='center', spacing=spacing, stroke_width=0)
    x = (W - (box[2] - box[0])) / 2
    d.multiline_text((x, y), text, font=f, fill=fill, align='center', spacing=spacing)


def rounded(d, box, radius, fill, outline=None, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def base_frame(t):
    # Clean deep-space gradient with restrained twinkling points.
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top = np.array([9, 18, 43], dtype=np.float32)[None, None, :]
    bottom = np.array([25, 46, 78], dtype=np.float32)[None, None, :]
    row = top * (1 - y) + bottom * y
    arr = np.repeat(row, W, axis=1).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB')
    d = ImageDraw.Draw(im, 'RGBA')
    for i in range(28):
        x = (i * 173 + 37) % W
        sy = (i * 239 + 81) % H
        pulse = 90 + int(80 * (0.5 + 0.5 * math.sin(t * 2 + i)))
        r = 1 + (i % 3 == 0)
        d.ellipse((x-r, sy-r, x+r, sy+r), fill=(218, 231, 255, pulse))
    return im


def sun(d, cx, cy, r):
    d.ellipse((cx-r-18, cy-r-18, cx+r+18, cy+r+18), fill=(255, 194, 66, 24))
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=YELLOW)
    d.ellipse((cx-r*.72, cy-r*.72, cx+r*.72, cy+r*.72), fill=(255, 221, 120))


def earth(d, cx, cy, r):
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(55, 142, 221))
    d.arc((cx-r, cy-r, cx+r, cy+r), 200, 20, fill=(175, 233, 215), width=max(4, r//8))
    # abstract, non-maplike land shapes
    d.ellipse((cx-r*.48, cy-r*.32, cx-r*.02, cy+r*.08), fill=(107, 204, 151))
    d.ellipse((cx+r*.12, cy+r*.04, cx+r*.48, cy+r*.42), fill=(107, 204, 151))
    d.arc((cx-r-7, cy-r-7, cx+r+7, cy+r+7), 65, 300, fill=(133, 205, 255), width=4)


def moon(d, cx, cy, r):
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(224, 232, 241))
    d.ellipse((cx-r*.75, cy-r*.2, cx-r*.15, cy+r*.33), fill=(196, 208, 222))
    d.ellipse((cx+r*.05, cy-r*.55, cx+r*.34, cy-r*.26), fill=(196, 208, 222))
    d.ellipse((cx+r*.18, cy+r*.08, cx+r*.55, cy+r*.43), fill=(196, 208, 222))


def sunbeam_window(d, t, final=False):
    # The final composition echoes the opening for a gentle visual loop.
    x_s, y_s = 170, 490
    sun(d, x_s, y_s, 76)
    # window and sill
    rounded(d, (330, 310, 650, 710), 18, (24, 39, 70), outline=(255, 248, 224, 110), width=5)
    d.line((490, 315, 490, 705), fill=(255,248,224,100), width=5)
    d.line((335, 510, 645, 510), fill=(255,248,224,100), width=5)
    # moving ray and lit patch
    ray_end = 355 + int(220 * ease((t % 2.7) / 2.7))
    d.polygon([(225, 445), (ray_end, 475), (ray_end, 565), (225, 535)], fill=(255, 195, 68, 48))
    d.line((215, 490, ray_end, 520), fill=(255, 214, 116, 235), width=8)
    # simple seated viewer silhouette
    d.ellipse((470, 725, 555, 810), fill=(CORAL[0], CORAL[1], CORAL[2], 255))
    d.rounded_rectangle((457, 810, 576, 1015), radius=48, fill=(238, 118, 102, 255))
    d.line((478, 1005, 442, 1125), fill=(238,118,102,255), width=34)
    d.line((552, 1005, 604, 1120), fill=(238,118,102,255), width=34)
    d.line((472, 865, 385, 820), fill=(238,118,102,255), width=26)


def scene(t):
    im = base_frame(t)
    d = ImageDraw.Draw(im, 'RGBA')
    if t < 4.5:
        sunbeam_window(d, t)
        center_text(d, 'THE SUNLIGHT ON YOU', 80, FONTS['small'], CREAM)
        rounded(d, (158, 1070, 562, 1162), 28, (255, 248, 224, 245))
        center_text(d, 'IS ALREADY 8m 20s OLD', 1087, FONTS['small'], INK)
    elif t < 9.5:
        sun(d, 155, 585, 82)
        earth(d, 560, 585, 94)
        d.line((250, 585, 462, 585), fill=(255, 194, 66, 220), width=6)
        for x in range(260, 455, 32):
            d.ellipse((x-5, 580, x+5, 590), fill=CREAM)
        center_text(d, 'EARTH IS FARTHER\nTHAN IT LOOKS', 210, FONTS['bold'], CREAM)
        center_text(d, 'about 150 million km', 735, FONTS['body'], MINT)
        center_text(d, 'The journey is the whole point.', 1090, FONTS['small'], (222, 232, 250))
    elif t < 15.5:
        center_text(d, 'LIGHT TRAVELS FAST.', 205, FONTS['bold'], CREAM)
        center_text(d, 'SPACE IS VERY, VERY BIG.', 264, FONTS['small'], MINT)
        # path and animated photon
        d.arc((95, 460, 625, 900), 195, 345, fill=(255, 255, 255, 130), width=5)
        p = ease((t-9.5)/6)
        px = int(140 + 430*p)
        py = int(750 - 220*math.sin(p*math.pi))
        sun(d, 135, 730, 48)
        earth(d, 585, 730, 62)
        d.ellipse((px-17, py-17, px+17, py+17), fill=(255,255,235,255))
        d.ellipse((px-28, py-28, px+28, py+28), outline=(255,214,116,170), width=5)
        rounded(d, (208, 1010, 512, 1120), 28, (255,248,224,240))
        center_text(d, '8 min 20 sec', 1027, FONTS['bold'], INK)
    elif t < 21:
        earth(d, 360, 535, 158)
        # curved direction indicator and orbiting dot
        d.arc((145, 320, 575, 750), 205, 340, fill=(117,231,196,220), width=7)
        angle = math.radians(210 + 110*ease((t-15.5)/5.5))
        ex, ey = 360+184*math.cos(angle), 535+184*math.sin(angle)
        d.ellipse((ex-13,ey-13,ex+13,ey+13), fill=(255,248,224,255))
        center_text(d, 'YOU SEE IT AS IT WAS.', 820, FONTS['bold'], CREAM)
        center_text(d, 'The light is a little late.', 900, FONTS['small'], (222,232,250))
        # window + simple person silhouette below
        rounded(d, (205, 1000, 515, 1160), 22, (24,39,70), outline=(255,248,224,130), width=4)
        d.line((360,1005,360,1155), fill=(255,248,224,100), width=4)
        d.line((210,1080,510,1080), fill=(255,248,224,100), width=4)
    elif t < 26:
        earth(d, 205, 595, 83)
        moon(d, 525, 595, 48)
        d.line((300, 595, 450, 595), fill=(224,232,241,220), width=6)
        p = ease((t-21)/5)
        x = int(310 + p*130)
        d.ellipse((x-11, 584, x+11, 606), fill=CREAM)
        center_text(d, 'MOONLIGHT?', 270, FONTS['bold'], CREAM)
        rounded(d, (167, 790, 553, 922), 30, (255,248,224,245))
        center_text(d, 'ABOUT 1.3 SECONDS', 816, FONTS['small'], INK)
        center_text(d, 'A reflected ray crosses the gap.', 1010, FONTS['small'], (222,232,250))
    else:
        sunbeam_window(d, t-26, final=True)
        center_text(d, 'SPACE IS A LITTLE', 100, FONTS['small'], CREAM)
        center_text(d, 'BIT OF TIME TRAVEL.', 140, FONTS['bold'], YELLOW)
        # gently fade brightness at the tail for a clean repeat
        fade = ease((t-29.3)/0.7)
        if fade:
            veil = Image.new('RGBA', (W,H), (9,18,43,int(75*fade)))
            im = Image.alpha_composite(im.convert('RGBA'), veil).convert('RGB')
        d = ImageDraw.Draw(im, 'RGBA')
    # Small beat marker provides visual rhythm without clutter.
    d.text((32, 1225), 'SUNLIGHT / EXPLAINED', font=FONTS['small'], fill=(222,232,250,185))
    return im


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    proc = subprocess.Popen([
        ffmpeg, '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
        '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast',
        '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT)
    ], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    try:
        for i in range(FPS * DURATION):
            frame = scene(i / FPS).convert('RGB')
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        err = proc.stderr.read().decode('utf-8', 'replace')
        code = proc.wait()
        if code:
            raise RuntimeError(err[-2500:])
    finally:
        if proc.poll() is None:
            proc.kill()
    if VOICE.exists():
        tmp = OUT.with_name('sunlight_reel_with_audio.mp4')
        subprocess.run([
            ffmpeg, '-y', '-i', str(OUT), '-i', str(VOICE),
            '-filter_complex', '[1:a]apad=pad_dur=30,volume=0.95[a]',
            '-map', '0:v:0', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac',
            '-b:a', '128k', '-t', str(DURATION), '-movflags', '+faststart', str(tmp)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        tmp.replace(OUT)
    print(f'Reel ready: {OUT} ({OUT.stat().st_size} bytes)')

if __name__ == '__main__':
    main()
