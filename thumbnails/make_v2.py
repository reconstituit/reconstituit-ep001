"""python thumbnails/make_v2.py <assets>: miniaturi ep. 001, runda 2 (alb + roșu, om în plină faptă, 2–3 cuvinte)"""
import sys,cairo,cv2,numpy as np
R=sys.argv[1]; W,H=1280,720; I=(1,1,1); RD=(1,.13,.10); F="Anton"
def base(p,x,y,s,g=.70,sat=1.25,warm=0):
    im=cv2.imread(f"{R}/{p}"); h,w=im.shape[:2]; cw=int(w*s); ch=int(cw*9/16); X=int((w-cw)*x); Y=int((h-ch)*y); im=cv2.resize(im[Y:Y+ch,X:X+cw],(W,H),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_LANCZOS4)
    im=cv2.LUT(im,np.array([255*(i/255)**g for i in range(256)]).round().astype(np.uint8)); b=cv2.GaussianBlur(im,(0,0),26); im=cv2.addWeighted(im,1.32,b,-.32,0)
    hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); hs[...,1]=cv2.multiply(hs[...,1],sat); im=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR); b=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1.45,b,-.45,0)
def shade(im,x0,y0,rx,ry,a):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-x0)/rx,(yy-y0)/ry); k=1-a*np.clip(1.25-d,0,1)**.8; return (im*k[...,None]).clip(0,255).astype(np.uint8)
def go(n,im,T):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); a=np.ndarray((H,W,4),np.uint8,s.get_data())
    def draw(sh):
        for t,x,y,z,col,al in T:
            c.select_font_face(F,0,0); c.set_font_size(z); e=c.text_extents(t); X=x-(e.x_advance if al=="r" else e.x_advance/2 if al=="c" else 0); c.move_to(X,y); c.text_path(t); c.set_line_join(1)
            c.set_source_rgba(0,0,0,1); c.set_line_width(z*(.13 if sh else .055)); c.stroke_preserve(); c.set_source_rgba(*((0,0,0) if sh else col),1); c.fill()
    draw(True); s.flush(); k=cv2.GaussianBlur(a[...,3],(0,0),13).astype(np.float32)/255; im=(im*(1-.80*k)[...,None]).astype(np.uint8)
    c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); draw(False); s.flush(); al=a[...,3:4].astype(np.float32)/255; out=(im*(1-al)+a[...,:3]).clip(0,255).astype(np.uint8); cv2.imwrite(f"thumbnails/ep001_v2_{n}.jpg",out,[1,94])
go("1_dulap",shade(base("gpt/c7_locker.png",1,.3,.86,.58),330,380,620,480,.45),[("62",46,380,370,RD,"l"),("DE ARME",50,582,172,I,"l")])
go("2_sac",shade(base("gpt/c7_hands.png",.5,1,1,.60),420,700,760,150,.7),[("62",40,694,150,RD,"l"),("DE ARME",206,694,150,I,"l")])
go("3_lada",shade(base("gpt/c9_carry.png",.5,.3,1,.60),625,210,380,300,.35),[("62",640,236,235,RD,"c"),("DE ARME",640,386,128,I,"c")])
go("4_cleste",shade(base("img/a4_cut.jpg",.2,1,.93,.62),500,130,900,220,.6),[("JAF ÎN",50,226,176,I,"l"),("ARMATĂ",470,226,176,RD,"l")])
go("5_vanzare",shade(base("gpt/f10_barrel.png",.35,.75,.94,.62),640,110,1000,230,.6),[("DE VÂNZARE",640,212,178,RD,"c")])
go("6_soldat",shade(base("gpt/d2_inside.png",.12,.9,.74,.85),930,330,520,420,.5),[("62",1236,296,300,RD,"r"),("DE ARME",1236,462,150,I,"r"),("DISPĂRUTE",1236,622,130,I,"r")])
