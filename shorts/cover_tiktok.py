import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
c=cv2.VideoCapture("../ep/clips_hd/a8_deal.mp4"); c.set(1,20); _,f=c.read(); h,w=f.shape[:2]
k=1.42; cw=int(1080/ (1920/h)/1.0); x=int(.215*w-cw/2); x=max(0,x); f=f[:,x:x+cw]; f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
f=cv2.convertScaleAbs(f,alpha=1.18,beta=6); f=np.float32(f); y=np.linspace(0,1,1920)[:,None,None]; f*=1-.75*np.clip((y-.55)/.25,0,1); f*=1-.35*np.clip(1-y/.12,0,1)
im=Image.fromarray(np.uint8(f.clip(0,255))[...,::-1].copy()); d=ImageDraw.Draw(im); A="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
def t(s,y,col,mw=940):
    z=300
    while d.textlength(s,font=ImageFont.truetype(A,z))>mw: z-=2
    g=ImageFont.truetype(A,z); b=d.textbbox((0,0),s,font=g); d.text(((1080-b[2]-b[0])/2,y-b[1]),s,font=g,fill=col,stroke_width=12,stroke_fill=(0,0,0)); return y+b[3]-b[1]+44
y=t("S-A DAT DREPT",1090,(255,42,32)); y=t("TRAFICANT DE ARME",y,(255,255,255)); print(y)
im.save("/home/claude/coperta_tiktok.jpg",quality=92); im.crop((0,240,1080,1680)).resize((405,540)).save("/tmp/c.jpg")
im.save("episodes/publish/001-tiktok-cover.jpg",quality=92)
