import sys,os,cairo,cv2,numpy as np
R=sys.argv[1]; W,H=1280,720
def base(p,x,y,s,al=1.18,be=6):
    im=cv2.imread(p); h,w=im.shape[:2]; cw=int(w*s); ch=int(cw*9/16); X=int((w-cw)*x); Y=int((h-ch)*y); im=cv2.resize(im[Y:Y+ch,X:X+cw],(W,H),interpolation=cv2.INTER_LANCZOS4)
    im=cv2.convertScaleAbs(im,alpha=al,beta=be); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); hsv[...,1]=cv2.multiply(hsv[...,1],1.22); im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR); b=cv2.GaussianBlur(im,(0,0),2); return cv2.addWeighted(im,1.5,b,-.5,0)
def txt(c,s,x,y,z,col,al="l"):
    c.select_font_face("Barlow Condensed",0,1); c.set_font_size(z); w=c.text_extents(s).x_advance; x=x-w if al=="r" else x-w/2 if al=="c" else x
    c.move_to(x,y); c.text_path(s); c.set_line_join(1); c.set_source_rgba(0,0,0,.96); c.set_line_width(z*.11); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
Y=(1,.80,.10); I=(1,1,.98); RD=(1,.22,.16)
def go(n,im,T,sh):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); a=np.ndarray((H,W,4),np.uint8,s.get_data()); a[...,:3]=im; s.mark_dirty(); c=cairo.Context(s)
    g=cairo.LinearGradient(*sh); g.add_color_stop_rgba(0,0,0,0,.78); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.paint()
    for t in T: txt(c,*t)
    s.flush(); cv2.imwrite(f"thumbnails/ep001_{n}.jpg",a[...,:3],[1,93])
go("A_62",base(f"{R}/gpt/c7_hands.png",.35,.1,.92,1.45,10),[("62",40,330,380,Y),("DE ARME",52,480,150,I)],(0,0,760,0))
go("B_lipsesc11",base(f"{R}/gpt/f10_barrel.png",.25,.75,.86,1.45,10),[("LIPSESC",1240,190,170,I,"r"),("11",1240,480,340,RD,"r")],(1280,0,560,0))
go("C_cine",base(f"{R}/img/d2_inside.jpg",.05,.0,.80,1.2,4),[("CINE",1245,300,250,I,"r"),("LE ARE?",1245,500,210,Y,"r")],(1280,0,500,0))
