#!/usr/bin/env python3
"""Render a short, original 2D character-animation proof-of-concept for V2.
Uses Pillow for frame-by-frame drawing and imageio-ffmpeg's bundled encoder.
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

W,H,FPS,SECONDS=1280,720,24,30
OUT='V2/last-waterwheel-sample.mp4'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font=lambda n,b=False: ImageFont.truetype(BOLD if b else FONT,n)

def lerp(a,b,t): return a+(b-a)*max(0,min(1,t))
def smooth(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def line(d,pts,fill,width=6): d.line(pts,fill=fill,width=max(1,int(width)),joint='curve')
def ellipse(d,box,fill,outline=None,width=1): d.ellipse(tuple(map(int,box)),fill=fill,outline=outline,width=width)

def char(d,x,y,scale,name,pose,phase,talking=False,joy=False):
    # Compact, fully articulated hand-drawn character with changing arm/leg poses and mouth.
    s=scale; bob=math.sin(phase*2.1)*3*s
    x=float(x); y=float(y+bob)
    skin='#D99C70'; dark='#34271F'; cloth='#41658B' if name=='JUN' else ('#C87548' if name=='SISTER' else '#777252')
    # legs and shoes, cycles visibly while pushing/running
    stride=math.sin(phase*3.5)*15*s if pose in ('push','run') else 0
    hip=(x,y+103*s)
    line(d,[(x-10*s,y+95*s),(x-15*s-stride,y+145*s),(x-25*s-stride,y+152*s)],'#473B34',10*s)
    line(d,[(x+9*s,y+95*s),(x+15*s+stride,y+145*s),(x+28*s+stride,y+152*s)],'#473B34',10*s)
    ellipse(d,(x-34*s-stride,y+145*s,x-8*s-stride,y+158*s),'#302D2B')
    ellipse(d,(x+9*s+stride,y+145*s,x+38*s+stride,y+158*s),'#302D2B')
    # torso
    d.rounded_rectangle((int(x-34*s),int(y+49*s),int(x+34*s),int(y+112*s)),radius=int(12*s),fill=cloth,outline='#292D36',width=max(1,int(3*s)))
    line(d,[(x,y+54*s),(x,y+103*s)],'#E5CDA8',max(2,int(3*s)))
    # arms: pose-driven elbow and hand
    if pose=='push': arms=[((x-27*s,y+62*s),(x-56*s,y+72*s),(x-79*s,y+68*s)),((x+27*s,y+62*s),(x+54*s,y+72*s),(x+78*s,y+65*s))]
    elif pose=='think': arms=[((x-28*s,y+63*s),(x-49*s,y+37*s),(x-32*s,y+25*s)),((x+28*s,y+63*s),(x+48*s,y+82*s),(x+53*s,y+90*s))]
    elif pose=='cheer': arms=[((x-27*s,y+62*s),(x-49*s,y+39*s),(x-56*s,y+16*s)),((x+27*s,y+62*s),(x+49*s,y+39*s),(x+56*s,y+16*s))]
    elif pose=='offer': arms=[((x-27*s,y+62*s),(x-48*s,y+84*s),(x-72*s,y+88*s)),((x+27*s,y+62*s),(x+46*s,y+74*s),(x+75*s,y+74*s))]
    else: arms=[((x-27*s,y+62*s),(x-46*s,y+79*s),(x-50*s,y+101*s)),((x+27*s,y+62*s),(x+46*s,y+79*s),(x+52*s,y+101*s))]
    for a,b,c in arms:
        line(d,[a,b,c],skin,max(5,int(9*s))); ellipse(d,(c[0]-5*s,c[1]-5*s,c[0]+5*s,c[1]+5*s),skin)
    # head, hair, eyes, brows, mouth
    hx,hy=x,y+23*s; r=31*s
    ellipse(d,(hx-r,hy-r,hx+r,hy+r),skin,'#44352D',max(1,int(2*s)))
    # stylized dark cap/hair
    d.pieslice((int(hx-r),int(hy-r-5*s),int(hx+r),int(hy+r)),180,355,fill='#282421')
    ellipse(d,(hx-15*s,hy-1*s,hx-10*s,hy+5*s),'#211D1A'); ellipse(d,(hx+9*s,hy-1*s,hx+14*s,hy+5*s),'#211D1A')
    line(d,[(hx-19*s,hy-7*s),(hx-9*s,hy-8*s)],'#30241F',max(1,int(2*s)))
    line(d,[(hx+8*s,hy-8*s),(hx+18*s,hy-7*s)],'#30241F',max(1,int(2*s)))
    mouthw=(8 if talking and int(phase*8)%2==0 else 4)*s
    if joy: d.arc((hx-9*s,hy+7*s,hx+9*s,hy+19*s),10,170,fill='#6C3027',width=max(1,int(2*s)))
    else: ellipse(d,(hx-mouthw,hy+11*s-mouthw/2,hx+mouthw,hy+11*s+mouthw/2), '#5A2925')
    if name=='JUN': d.rounded_rectangle((int(x-39*s),int(y+44*s),int(x+39*s),int(y+52*s)),radius=3,fill='#B9955D')

def scene_bg(d,t):
    # cinematic sunrise sky and distant mountains
    for yy in range(H):
        u=yy/H; col=(int(lerp(111,239,u)),int(lerp(158,196,u)),int(lerp(184,139,u)))
        d.line([(0,yy),(W,yy)],fill=col)
    # warm sunlight
    ellipse(d,(980,55,1100,175),'#F8D890')
    d.polygon([(0,340),(180,190),(330,340),(530,150),(770,340),(980,205),(1280,340)],fill='#708887')
    d.polygon([(0,390),(250,245),(450,388),(710,220),(960,390),(1130,260),(1280,360),(1280,470),(0,470)],fill='#8E9A78')
    # terraced rice-field contour bands
    for k in range(5):
        yy=370+k*62
        d.polygon([(0,yy),(W,yy-12),(W,H),(0,H)],fill=['#9B8E58','#857D4C','#A28C51','#7E7648','#897E4D'][k])
        line(d,[(0,yy),(W,yy-12)],'#D0B26A',4)
    # stream/channel; water grows after wheel catches
    wet=smooth((t-13.5)/3.8)
    water_y=548-104*wet
    if t<13.8: water_y=620
    d.polygon([(0,water_y),(W,water_y-6),(W,water_y+25),(0,water_y+32)],fill='#378FA3' if t>13.4 else '#416877')
    for i in range(9):
        xx=(i*173+int(t*65))%W; yy=water_y+8+int(8*math.sin(i+t*3))
        line(d,[(xx,yy),(xx+52,yy-2)],'#B6EAF0',3)
    # bamboo wheel and axle
    cx,cy=832,440; rad=91
    angle=t*2.2 if t>9 else t*.28
    d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline='#6C482C',width=12)
    d.ellipse((cx-rad+18,cy-rad+18,cx+rad-18,cy+rad-18),outline='#C3924F',width=5)
    for i in range(10):
        a=angle+i*math.tau/10
        ex,ey=cx+rad*math.cos(a),cy+rad*math.sin(a)
        line(d,[(cx,cy),(ex,ey)],'#9B6B3B',7)
        # little scoops around rim
        ellipse(d,(ex-12,ey-7,ex+12,ey+7),'#D2A763')
    ellipse(d,(cx-12,cy-12,cx+12,cy+12),'#593E2C')
    # village houses
    for xx,yy in [(110,400),(1030,366),(1135,397)]:
        d.rectangle((xx,yy,xx+90,yy+68),fill='#CBB68E',outline='#584C3C',width=3)
        d.polygon([(xx-12,yy+5),(xx+45,yy-35),(xx+102,yy+5)],fill='#624A3B')
        d.rectangle((xx+37,yy+30,xx+57,yy+68),fill='#594438')

def render_frame(t):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    scene_bg(d,t)
    # scene-specific character blocking and continuous movement
    if t<6.5:
        char(d,360+8*math.sin(t),385,1.12,'JUN','think',t,False)
        char(d,205,435,.92,'SISTER','still',t,0.4<t<2.7,True)
    elif t<13.7:
        char(d,520+20*math.sin(t*2),385,1.12,'JUN','push' if t>9 else 'think',t,7<t<12.8)
        char(d,350,432,.9,'SISTER','push',t,False)
        # bamboo poles being lashed, then braces settle in
        line(d,[(575,470),(820,410)],'#B98C50',10); line(d,[(688,468),(786,370)],'#9A713D',8)
    elif t<20.7:
        char(d,450,400,1.12,'JUN','cheer',t,False,True)
        char(d,255,435,.92,'SISTER','cheer',t,14.3<t<18.2,True)
        char(d,1070,434,.9,'ELDER','cheer',t,False,True)
        # little water glints / droplets rise from wheel
        for i in range(12):
            x=824+35*math.sin(i*2.3+t*3); y=358+45*math.cos(i*1.7+t*2)
            ellipse(d,(x-3,y-5,x+3,y+5),'#D8F7F1')
    elif t<25.8:
        char(d,500,405,1.05,'JUN','still',t,False)
        char(d,795,420,1.0,'ELDER','offer',t,21.2<t<24,False)
        # coin-filled open box
        d.rounded_rectangle((685,520,785,584),radius=8,fill='#795034',outline='#3B2E24',width=3)
        d.rectangle((680,510,791,526),fill='#B67C3C',outline='#4A3728',width=3)
        for i in range(5): ellipse(d,(695+i*17,502-(i%2)*6,707+i*17,514-(i%2)*6),'#F5D56A','#A77A2D',2)
    else:
        char(d,540,390,1.1,'JUN','think',t,27.8<t<29.8)
        char(d,245,430,.94,'SISTER','still',t,False)
        # map unfurls on table, valley lines
        d.rounded_rectangle((700,480,1120,626),radius=8,fill='#E5D5AA',outline='#564733',width=4)
        line(d,[(730,555),(820,520),(905,559),(1010,505),(1080,548)],'#9A7954',4)
        line(d,[(790,585),(855,555),(920,594),(1020,548),(1080,578)],'#77A0A0',5)
        d.text((820,593),'DRY VALLEY',font=font(18,True),fill='#554838')
        for i in range(5): ellipse(d,(902+i*14,465,914+i*14,477),'#EFC957','#956F2D',2)
        # hand reaching for one coin, closing on decision
        hx=675+min(1,(t-26)/3)*76
        line(d,[(575,470),(hx,505)],'#D99C70',13)
        ellipse(d,(hx-12,495,hx+12,518),'#F4D46A','#9A712E',2)
    # scene grade framing / vignette-ish header & caption card
    d.rectangle((0,0,W,54),fill=(23,34,42))
    d.text((35,15),'THE LAST WATERWHEEL',font=font(23,True),fill='#F1D79A')
    d.text((1040,18),'ANIMATED SAMPLE',font=font(15,True),fill='#C8D6D0')
    if t<3.0: caption='Can we eat if the field dries?'
    elif 6.7<=t<14.0: caption='The stream is too low. I can lift the water with a bamboo wheel. Everyone, push with me!'
    elif 14.0<=t<20.7: caption='The water is back! Jun, you did it!'
    elif 21.0<=t<25.3: caption='I will pay for your wheel. Here is gold for your work.'
    elif 25.5<=t<27.4: caption='The next valley is dry.'
    elif t>=27.4: caption='Then we will build there too.'
    else: caption='Together, they bring water back to the fields.'
    box=(125,637,1155,691)
    d.rounded_rectangle(box,radius=16,fill=(20,29,34),outline=(219,195,137),width=2)
    # center caption, shrink to fit
    fs=25
    while d.textbbox((0,0),caption,font=font(fs,True))[2]>box[2]-box[0]-38 and fs>17: fs-=1
    bb=d.textbbox((0,0),caption,font=font(fs,True)); d.text(((W-(bb[2]-bb[0]))/2,649),caption,font=font(fs,True),fill='#FFFFFF')
    return im

ff=imageio_ffmpeg.get_ffmpeg_exe()
os.makedirs(os.path.dirname(OUT),exist_ok=True)
cmd=[ff,'-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',OUT]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(FPS*SECONDS):
    p.stdin.write(render_frame(i/FPS).tobytes())
p.stdin.close(); code=p.wait()
if code: raise SystemExit(code)
print(OUT)
