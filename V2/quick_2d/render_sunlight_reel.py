#!/usr/bin/env python3
"""Render an original, music-backed 2D vertical science reel."""
from __future__ import annotations
import math
import subprocess
import wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DURATION = 720, 1280, 30, 30
OUT = Path('V2/quick_2d/sunlight_is_old_reel.mp4')
VOICE = Path('V2/quick_2d/narration.mp3')
MUSIC = Path('V2/quick_2d/original_warm_bed.wav')

NIGHT = (11, 15, 48)
PURPLE = (34, 41, 105)
PAPER = (255, 250, 237)
SUN = (255, 184, 63)
CORAL = (255, 106, 111)
CYAN = (93, 222, 231)
GREEN = (120, 224, 177)

FONT_PATHS = {
    True: ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf'],
    False: ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf'],
}

def ft(size, bold=True):
    for path in FONT_PATHS[bold]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

F_TITLE = ft(68)
F_HEAD = ft(50)
F_BODY = ft(34, False)
F_LABEL = ft(25)
F_NUM = ft(110)
F_MICRO = ft(20)


def ease(v):
    v = max(0., min(1., v))
    return v*v*(3-2*v)


def text_center(d, text, y, font, fill=PAPER, spacing=6):
    b = d.multiline_textbbox((0,0), text, font=font, align='center', spacing=spacing)
    d.multiline_text(((W-(b[2]-b[0]))/2, y), text, font=font, fill=fill, align='center', spacing=spacing)


def pill(d, box, fill, outline=None, width=2, radius=28):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def glow(d, cx, cy, r, color, layers=6):
    for i in range(layers, 0, -1):
        rr = int(r * (1 + i*.23))
        alpha = int(10 + 5*(layers-i))
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr), fill=(*color,alpha))
    d.ellipse((cx-r,cy-r,cx+r,cy+r), fill=color)
    d.ellipse((cx-r*.68,cy-r*.68,cx+r*.68,cy+r*.68), fill=(255,226,150))


def draw_earth(d, cx, cy, r, spin=0):
    d.ellipse((cx-r-9,cy-r-9,cx+r+9,cy+r+9), outline=(93,222,231,95), width=4)
    d.ellipse((cx-r,cy-r,cx+r,cy+r), fill=(58,140,231))
    # Stylized land masses shift subtly, not intended as a real map.
    shift = math.sin(spin)*r*.13
    d.polygon([(cx-r*.62+shift,cy-r*.12),(cx-r*.36,cy-r*.52),(cx-r*.08,cy-r*.39),(cx-r*.02,cy-r*.12),(cx-r*.26,cy+r*.04),(cx-r*.31,cy+r*.37),(cx-r*.54,cy+r*.22)], fill=(91,205,145))
    d.polygon([(cx+r*.12-shift,cy-r*.22),(cx+r*.52,cy-r*.28),(cx+r*.42,cy+r*.05),(cx+r*.24,cy+r*.16),(cx+r*.35,cy+r*.43),(cx+r*.08,cy+r*.29)], fill=(91,205,145))
    d.arc((cx-r*.78,cy-r*.92,cx+r*.36,cy+r*.91), 280, 80, fill=(179,248,235), width=max(4,int(r*.09)))


def draw_moon(d,cx,cy,r):
    d.ellipse((cx-r,cy-r,cx+r,cy+r), fill=(229,235,255))
    for dx,dy,rr in [(-.28,-.25,.14),(.25,-.04,.1),(-.03,.34,.18),(.4,.28,.07)]:
        q=rr*r
        d.ellipse((cx+dx*r-q,cy+dy*r-q,cx+dx*r+q,cy+dy*r+q),fill=(186,200,230))


def base(t):
    y=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
    top=np.array([11,15,48],dtype=np.float32)[None,None,:]
    bot=np.array([47,43,123],dtype=np.float32)[None,None,:]
    arr=np.repeat(top*(1-y)+bot*y,W,axis=1).astype(np.uint8)
    im=Image.fromarray(arr,'RGB')
    d=ImageDraw.Draw(im,'RGBA')
    # Small, crisp star field with a few gentle twinkles.
    for i in range(34):
        x=(i*191+61)%W; yy=(i*277+43)%H
        a=90+int(110*(.5+.5*math.sin(t*1.8+i*1.2)))
        r=2 if i%5==0 else 1
        d.ellipse((x-r,yy-r,x+r,yy+r),fill=(224,238,255,a))
    return im


def label(d, txt, y=1170):
    bounds=d.textbbox((0,0),txt,font=F_MICRO)
    tw=bounds[2]-bounds[0]
    pill(d,(34,y,34+tw+36,y+44),(10,16,48,205),outline=(255,255,255,45),width=1,radius=18)
    d.text((52,y+9),txt,font=F_MICRO,fill=(235,241,255,245))


def opening(d,t):
    # Cinematic sunbeam across an architectural window, with a simple viewer silhouette.
    cx,cy=122,480
    for i in range(8,0,-1):
        r=130+i*19
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,184,63,7+i))
    glow(d,cx,cy,118,SUN,6)
    # Window frame, gently parallaxing right.
    wx=337+int(7*math.sin(t*1.2))
    pill(d,(wx,300,665,700),(22,30,78,120),outline=(230,240,255,155),width=6,radius=24)
    d.line((wx+164,307,wx+164,694),fill=(230,240,255,110),width=5)
    d.line((wx+8,505,657,505),fill=(230,240,255,110),width=5)
    end=wx+int(160+145*ease((t%2.8)/2.8))
    d.polygon([(230,435),(end,473),(end,555),(230,525)],fill=(255,201,90,32))
    d.line((224,480,end,515),fill=(255,224,145,240),width=9)
    # Friendly, minimal human silhouette
    d.ellipse((490,735,574,819),fill=CORAL)
    d.rounded_rectangle((468,815,590,1010),radius=48,fill=CORAL)
    d.line((487,995,458,1114),fill=CORAL,width=34)
    d.line((566,995,611,1110),fill=CORAL,width=34)
    d.line((485,860,414,815),fill=CORAL,width=25)


def scene(t):
    im=base(t); d=ImageDraw.Draw(im,'RGBA')
    if t < 4.5:
        opening(d,t)
        text_center(d,'WAIT—THIS LIGHT',82,F_HEAD,PAPER)
        text_center(d,'IS ALREADY',145,F_LABEL,CYAN)
        text_center(d,'8 MINUTES OLD',190,F_TITLE,SUN)
        label(d,'ONE SPACE FACT')
    elif t < 9.5:
        glow(d,145,590,88,SUN,5)
        draw_earth(d,560,590,96,t)
        # a dotted, luminous long-distance path
        for x in range(248,480,23):
            d.ellipse((x-4,586,x+4,594),fill=(255,250,237,200))
        text_center(d,'IT LEFT THE SUN',208,F_HEAD,PAPER)
        pill(d,(178,740,542,827),(255,250,237,242),radius=29)
        text_center(d,'8 min 20 sec',758,F_HEAD,(21,28,68))
        text_center(d,'ago.',856,F_BODY,CYAN)
        label(d,'THE LIGHT-TRAVEL TIME')
    elif t < 15.5:
        text_center(d,'LIGHT MOVES AT',180,F_LABEL,CYAN)
        text_center(d,'300,000 km/s',230,F_TITLE,PAPER)
        text_center(d,'and still needs time.',320,F_BODY,(220,231,255))
        # Big kinetic orbital path and photon streak.
        d.arc((70,470,650,940),190,350,fill=(255,250,237,100),width=5)
        p=ease((t-9.5)/6)
        px=int(105+510*p); py=int(770-240*math.sin(p*math.pi))
        glow(d,95,770,43,SUN,3); draw_earth(d,625,770,61,t)
        for back in range(5,0,-1):
            trailx=px-back*18
            d.line((trailx,py,px,py),fill=(255,205,104,35+back*22),width=3+back)
        glow(d,px,py,17,(255,250,237),2)
        pill(d,(211,1035,510,1120),(255,184,63,240),radius=27)
        text_center(d,'FAST ≠ INSTANT',1052,F_LABEL,(24,27,63))
        label(d,'THE LONG WAY ROUND')
    elif t < 21:
        # Earth fills frame as a ray arrives; the day/night edge adds drama.
        draw_earth(d,360,535,177,t*.75)
        d.pieslice((183,358,537,712),90,270,fill=(12,17,52,170))
        d.arc((171,346,549,724),250,75,fill=(117,238,225,230),width=10)
        ang=math.radians(255+105*ease((t-15.5)/5.5))
        ex=360+190*math.cos(ang); ey=535+190*math.sin(ang)
        glow(d,int(ex),int(ey),17,SUN,3)
        text_center(d,'EARTH IS',810,F_LABEL,CYAN)
        text_center(d,'150 MILLION',860,F_TITLE,PAPER)
        text_center(d,'kilometers away',940,F_BODY,(220,231,255))
        label(d,'A POSTCARD FROM THE PAST')
    elif t < 26:
        # Explain moonlight as reflected sunlight with a clear two-leg ray.
        glow(d,143,565,57,SUN,4); draw_moon(d,505,565,56); draw_earth(d,310,836,74,t)
        d.line((211,539,440,539),fill=(255,210,119,225),width=6)
        d.line((465,616,350,755),fill=(185,222,255,230),width=6)
        for q in range(3):
            d.ellipse((220+q*59,531,232+q*59,543),fill=PAPER)
            d.ellipse((447-q*31,632+q*37,459-q*31,644+q*37),fill=(203,230,255))
        text_center(d,'MOONLIGHT?',185,F_HEAD,PAPER)
        pill(d,(80,988,640,1092),(255,250,237,242),radius=28)
        text_center(d,'JUST 1.3 SECONDS',1014,F_HEAD,(22,29,72))
        label(d,'REFLECTED SUNLIGHT')
    else:
        opening(d,t-26)
        text_center(d,'LOOK UP.',87,F_HEAD,CYAN)
        text_center(d,'YOU ARE WATCHING',150,F_LABEL,PAPER)
        text_center(d,'HISTORY ARRIVE.',190,F_TITLE,SUN)
        # Repeat the small title tag of the first beat as the end loops back.
        label(d,'ONE SPACE FACT')
        fade=ease((t-29.55)/.45)
        if fade:
            overlay=Image.new('RGBA',(W,H),(11,15,48,int(180*fade)))
            im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
    return im


def create_music(path):
    """Generate an original, gentle major-key synth bed; no sampled or borrowed music."""
    sr=44100; n=sr*DURATION
    x=np.arange(n,dtype=np.float32)/sr
    out=np.zeros((n,2),dtype=np.float32)
    # Gentle C–G–Am–F progression, two bars per chord.
    chords=[(261.63,329.63,392.00),(196.00,246.94,392.00),(220.00,261.63,329.63),(174.61,220.00,349.23)]
    bar=3.2
    for k,chord in enumerate(chords):
        start=k*bar*2; end=min(DURATION,(k+1)*bar*2)
        mask=(x>=start)&(x<end)
        local=x[mask]-start
        fadein=np.minimum(local/.7,1.)
        fadeout=np.minimum((end-x[mask])/.9,1.)
        env=np.minimum(fadein,fadeout)
        pad=np.zeros_like(local)
        for f in chord:
            pad += .55*np.sin(2*np.pi*f*local)+.16*np.sin(2*np.pi*2*f*local)
        pad/=len(chord)*1.5
        out[mask,0]+=pad*env*.12
        out[mask,1]+=pad*env*.12
    # Soft bell-like arpeggio, about two notes per second.
    melody=[523.25,392.00,440.00,349.23,392.00,523.25,587.33,493.88]
    beat=.62
    for j,start in enumerate(np.arange(.25,DURATION,beat)):
        f=melody[j%len(melody)]
        i0=int(start*sr); length=min(int(.72*sr),n-i0)
        if length<=0: continue
        tt=np.arange(length,dtype=np.float32)/sr
        env=np.exp(-tt*5.5)*(1-np.exp(-tt*55))
        tone=(np.sin(2*np.pi*f*tt)+.18*np.sin(2*np.pi*2*f*tt))*env*.045
        pan=.5+.28*math.sin(j*.8)
        out[i0:i0+length,0]+=tone*(1-pan)
        out[i0:i0+length,1]+=tone*pan
    # Slow fade-in/out; cap levels comfortably beneath narration.
    out*=np.minimum(x/1.3,1.)[:,None]
    out*=np.minimum((DURATION-x)/1.5,1.)[:,None]
    out=np.clip(out,-.65,.65)
    pcm=(out*32767).astype('<i2')
    with wave.open(str(path),'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr); f.writeframes(pcm.tobytes())


def main():
    OUT.parent.mkdir(parents=True,exist_ok=True)
    ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    silent=OUT.with_name('sunlight_silent.mp4')
    proc=subprocess.Popen([
        ffmpeg,'-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(silent)
    ],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    try:
        for i in range(FPS*DURATION):
            proc.stdin.write(scene(i/FPS).convert('RGB').tobytes())
        proc.stdin.close(); err=proc.stderr.read().decode('utf-8','replace'); code=proc.wait()
        if code: raise RuntimeError(err[-2500:])
    finally:
        if proc.poll() is None: proc.kill()
    create_music(MUSIC)
    if VOICE.exists():
        subprocess.run([
            ffmpeg,'-y','-i',str(silent),'-i',str(VOICE),'-i',str(MUSIC),
            '-filter_complex','[1:a]volume=1.0[voice];[2:a]volume=0.42,afade=t=out:st=28:d=2[music];[voice][music]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]',
            '-map','0:v:0','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',str(DURATION),
            '-movflags','+faststart',str(OUT)
        ],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    else:
        silent.replace(OUT)
    silent.unlink(missing_ok=True)
    print(f'Polished 2D reel saved: {OUT} ({OUT.stat().st_size} bytes)')

if __name__=='__main__':
    main()
