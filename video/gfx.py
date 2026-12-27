"""Grafica din cod (cairo) peste fundaluri reale estompate. Fiecare funcție: fn(c, t, d, T) cu t=secunde în plan, T(line,cuv)=momentul cuvântului față de plan."""
import cairo,math,json,os,random
W,H=1920,1080
INK=(.925,.905,.87); ORG=(1.,.545,.16); GREY=(.60,.63,.66); RED=(.90,.25,.20); BLU=(.45,.70,.92); GRN=(.45,.80,.55)
B="Barlow Condensed"; SB="Barlow Condensed SemiBold"; MD="Barlow Condensed Medium"; MONO="Noto Sans Mono"
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def pr(t,a,d): return cl((t-a)/d)
def font(c,f,s): c.select_font_face(f,0,1 if f==B else 0); c.set_font_size(s)
def tw(c,s,f,z,tr=0): font(c,f,z); return c.text_extents(s).x_advance+tr*max(0,len(s)-1)
def text(c,s,x,y,z,col=INK,a=1.,f=B,al="l",tr=0,sh=True):
    if a<=0: return 0
    w=tw(c,s,f,z,tr); x=x-w/2 if al=="c" else x-w if al=="r" else x
    for dx,dy,cc,aa in (((2,3,(0,0,0),.55*a),) if sh else ())+((0,0,col,a),):
        c.set_source_rgba(*cc,aa)
        if tr:
            X=x
            for ch in s: c.move_to(X+dx,y+dy); c.show_text(ch); X+=c.text_extents(ch).x_advance+tr
        else: c.move_to(x+dx,y+dy); c.show_text(s)
    return w
def line(c,x0,y0,x1,y1,col=INK,a=1.,w=2,p=1.):
    if p<=0 or a<=0: return
    c.set_source_rgba(*col,a); c.set_line_width(w); c.move_to(x0,y0); c.line_to(x0+(x1-x0)*p,y0+(y1-y0)*p); c.stroke()
def rect(c,x,y,w,h,col,a=1.,lw=0):
    c.rectangle(x,y,w,h); c.set_source_rgba(*col,a)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
def circ(c,x,y,r,col,a=1.,lw=0,p=1.):
    c.new_path(); c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*p); c.set_source_rgba(*col,a)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
def fmt(n): return f"{int(n):,}".replace(",",".")
def shade(c,a=.72,side="l"):
    g=cairo.LinearGradient(0,0,W,0) if side=="l" else cairo.LinearGradient(0,H*.45,0,H)
    if side=="l": g.add_color_stop_rgba(0,0,0,0,a); g.add_color_stop_rgba(.62,0,0,0,0)
    else: g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,a)
    c.set_source(g); c.paint()
# --- siluete de arme (doar contur schematic)
def pistol(c,x,y,s,col,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(*col,a)
    P=[(-31,-15),(-28,-18),(-24,-15),(31,-15),(33,-13),(33,-6),(30,-3),(5,-2),(-6,1),(-9,6),(-13,24),(-16,26),(-28,25),(-29,22),(-22,0),(-25,-4),(-31,-6)]
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill(); c.set_line_width(2.2); c.move_to(6,-2); c.curve_to(7,8,-3,10,-8,7); c.stroke(); c.set_line_width(2.4); c.move_to(-1,-1); c.line_to(-3,5); c.stroke(); c.restore()
def smg(c,x,y,s,col,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(*col,a)
    P=[(-72,-8),(-40,-10),(-20,-12),(18,-12),(20,-15),(24,-12),(50,-10),(50,-8),(76,-8),(76,-5),(50,-4),(34,-2),(12,-1),(-4,0),(-10,14),(-19,14),(-16,1),(-34,0),(-70,12)]
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
    c.move_to(2,-2); c.curve_to(4,14,10,24,20,32); c.line_to(31,26); c.curve_to(20,16,16,8,15,-2); c.close_path(); c.fill(); rect(c,64,-15,3,8,col,a); c.restore()
def mg(c,x,y,s,col,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(*col,a)
    P=[(-104,-6),(-70,-12),(-52,-16),(10,-16),(14,-12),(44,-12),(44,-9),(112,-9),(112,-4),(44,-3),(10,2),(-44,2),(-50,18),(-60,18),(-58,4),(-74,4),(-104,16)]
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill(); rect(c,-26,0,34,22,col,a)
    c.set_line_width(4); c.move_to(66,-4); c.line_to(52,34); c.move_to(66,-4); c.line_to(82,34); c.stroke(); c.restore()
def grid62(c,x0,y0,w,lit,p,la=.95,off=(.62,.64,.68),oa=.20,colf=None):
    """41 pistoale, 20 pistoale-mitralieră, 1 mitralieră = 62"""
    n=0; it=[]
    for i in range(20): it.append(("s",x0+(i%5)*w*.105*1.0,y0+(i//5)*92))
    for i in range(41): it.append(("p",x0+w*.60+(i%8)*w*.052,y0-6+(i//8)*66))
    it.append(("m",x0+w*.10,y0+4*92+6))
    return it
def draw62(c,x0,y0,lit,p,col=ORG,dead=GREY,da=.28):
    """20 pistoale-mitralieră, 41 de pistoale, o mitralieră (inventarul furtului)"""
    it=[(smg,x0+(i%5)*176,y0+(i//5)*86,1.0) for i in range(20)]+[(pistol,x0+960+(i%8)*82,y0-4+(i//8)*72,1.0) for i in range(41)]+[(mg,x0+40,y0+4*86+12,1.1)]
    for k,(f,x,y,s) in enumerate(it): a=eo((p*70-k)/8); f(c,x,y,s*(.8+.2*a),col,a)
def row62(c,lit,p,col=ORG,dead=GREY,da=.30):
    """62 de semne identice: nu știm ce tip de armă era fiecare"""
    for k in range(62):
        a=eo((p*70-k)/8); x=232+(k%13)*121; y=500+(k//13)*98; L=k<lit; rect(c,x-50,y-36,102,74,col if L else dead,(.16 if L else .07)*a); smg(c,x,y,.60,col if L else dead,(1. if L else da)*a)
# --- hărți
_E=None
def europe():
    global _E
    if _E is None: _E=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/europa.json"))
    return _E
def proj(lon,lat,c0,s): return (W/2+(lon-c0[0])*math.cos(math.radians(c0[1]))*s, H/2-(lat-c0[1])*s*1.02)
def land(c,c0,s,hl={},a=1.):
    for k,R in europe().items():
        for P in R:
            c.new_path()
            for q in P: c.line_to(*proj(q[0],q[1],c0,s))
            c.close_path(); h=hl.get(k); c.set_source_rgba(*(h or (.22,.27,.32)),(.50 if h else .55)*a); c.fill_preserve(); c.set_source_rgba(.62,.70,.78,.35*a); c.set_line_width(1.2); c.stroke()
def pin(c,x,y,t,col=ORG,r=9):
    q=(t*.7)%1; circ(c,x,y,r+34*q,col,.55*(1-q)*cl(t*3),2); circ(c,x,y,r*eo(t*3),col,1)
def kicker(c,s,x,y,t,a0=0.,col=ORG,al="l"): text(c,s,x,y,30,col,eo(pr(t,a0,.4)),MONO,al,2)
# ================== grafice
def count62(c,t,d,T):
    a=eo(t/.35); text(c,"62",W*.27,H*.60,470*(1.08-.08*a),INK,a,B,"c"); text(c,"DE ARME DISPĂRUTE",W*.27,H*.60+92,58,ORG,eo(pr(t,.2,.4)),SB,"c",4)
    c.save(); c.translate(0,0); c.scale(.56,.56); draw62(c,1720,640,62,cl(t/1.1),INK); c.restore()
def map1(c,t,d,T):
    a=eo(t/.4); z=1+.05*t/d; c.save(); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2)
    BX,BY=1290,560; k=26.0
    def P(kmx,kmy): return BX+kmx*k,BY-kmy*k
    # drumuri
    for ang in(20,62,118,160,205,250,300,338): line(c,BX,BY,BX+math.cos(math.radians(ang))*620,BY-math.sin(math.radians(ang))*620,(.55,.62,.70),.16*a,3)
    line(c,BX,BY,*P(-36,0.2),(.80,.84,.88),.35*a,7); text(c,"A1",*P(-25.5,-1.1),30,GREY,a,SB)
    # orașul
    c.save(); c.translate(BX,BY); c.scale(1.05,1); circ(c,0,0,205,(.62,.68,.75),.20*a); circ(c,0,0,130,(.72,.78,.85),.16*a); c.restore()
    text(c,"BUCUREȘTI",BX,BY+18,54,INK,a,SB,"c",3)
    # centura
    c.save(); c.translate(BX,BY); c.scale(1.08,1); circ(c,0,0,10.6*k,INK,.85*a,5,eo(t/1.0)); c.restore(); text(c,"șoseaua de centură",BX+70,BY-10.6*k-22,34,INK,eo(pr(t,.5,.4)),MD)
    ux,uy=P(-12.6,.9); p=eo(pr(t,.45,.5)); x0=BX-10.6*k*1.08; 
    c.set_source_rgba(.20,.33,.26,.75*p); c.save(); c.translate(ux-10,uy); c.scale(1.25,1); c.new_path(); c.arc(0,0,74,0,7); c.restore(); c.fill()
    pin(c,ux,uy,max(0,t-.6)); line(c,ux,uy,x0,uy,ORG,p,4,p); text(c,"1 km",(ux+x0)/2+4,uy-18,36,ORG,p,B,"c")
    text(c,"UNITATEA MILITARĂ",ux-110,uy-104,46,INK,p,B,"r",2); text(c,"în pădure, lângă Ciorogârla",ux-110,uy-60,34,GREY,p,MD,"r"); line(c,ux-104,uy-78,ux-16,uy-12,INK,.7*p,2)
    cx,cy=P(-17.5,-.9); circ(c,cx,cy,7,INK,.8*p); text(c,"Ciorogârla",cx-14,cy+44,34,INK,.85*p,MD,"c"); c.restore()
    text(c,"hartă schematică",W-70,H-56,24,GREY,.8*a,MONO,"r",sh=False)
def inv2(c,t,d,T):
    rows=[(smg,"20","pistoale-mitralieră",-1),(pistol,"41","de pistoale",T("c7","41")),(mg,"1","mitralieră",T("c7","o",7.))]
    for i,(f,n,s,at) in enumerate(rows):
        p=eo(pr(t,at-.05,.35)) if at>0 else 1; y=330+i*230
        if p<=0: continue
        line(c,330,y+66,1590,y+66,INK,.22*p,2,p); text(c,n,640,y+40,190,ORG if (i==2 or t<rows[min(2,i+1)][3]) else INK,p,B,"r"); text(c,s,690,y+36,76,INK,p,SB); f(c,1430,y-6,2.0 if f is not pistol else 2.4,INK,.9*p)
def calendar(c,t,d,T):
    a=eo(t/.35); x0,y0=520,300; cw,ch=126,112
    text(c,"IANUARIE 2009",x0,y0-86,74,INK,a,B,tr=3)
    for i,n in enumerate(["L","Ma","Mi","J","V","S","D"]): text(c,n,x0+i*cw+cw/2,y0-18,32,GREY,a,MD,"c")
    q0=pr(t,.35,.35); q1=T("d4","5")
    for k in range(1,32):
        i=(k+2)%7; r=(k+2)//7; x,y=x0+i*cw,y0+r*ch; p=a
        between=23<k<28
        if between:
            pp=eo(pr(t,q1-.3+(k-24)*.14,.3)); rect(c,x+4,y+4,cw-8,ch-8,ORG,.30*pp)
        rect(c,x+4,y+4,cw-8,ch-8,INK,.13*a,1.5)
        if k==23: rect(c,x+4,y+4,cw-8,ch-8,INK,.92*eo(q0))
        if k==28: rect(c,x+4,y+4,cw-8,ch-8,RED,.95*eo(pr(t,q1+.35,.35)))
        text(c,str(k),x+cw/2,y+ch/2+20,54,(.08,.1,.12) if (k==23 and q0>.5) else INK,p,SB,"c",sh=False)
    text(c,"23 IANUARIE",x0+7*cw+50,y0+3*ch-8,44,INK,eo(q0),B,tr=2); text(c,"depozitul e încuiat",x0+7*cw+50,y0+3*ch+34,36,GREY,eo(q0),MD)
    p=eo(pr(t,q1+.35,.35)); text(c,"28 IANUARIE",x0+7*cw+50,y0+4*ch+22,44,RED,p,B,tr=2); text(c,"lipsa e descoperită",x0+7*cw+50,y0+4*ch+64,36,GREY,p,MD)
    p=eo(pr(t,q1,.4)); text(c,"5 zile",x0-50,y0+3*ch+90,96,ORG,p,B,"r"); text(c,"fără un răspuns",x0-50,y0+3*ch+134,36,INK,p,MD,"r")
def people(c,t,d,T):
    r=random.Random(3); P=sorted([(r.random()**.8,r.uniform(-20,W+20),r.random()) for _ in range(760)])
    for k,(u,x,q) in enumerate(P):
        a=eo((t/1.6*1.3-q)*4)
        if a>0: sil(c,x+math.sin(t*1.1+k)*1.5,120+u*930,.10+.20*u,(.30+.22*u,.34+.22*u,.39+.22*u),a*(.45+.5*u),(.05,.06,.08),.8)
    g=cairo.RadialGradient(W/2,H/2,100,W/2,H/2,900); g.add_color_stop_rgba(0,.02,.03,.04,.93); g.add_color_stop_rgba(1,.02,.03,.04,0); c.set_source(g); c.paint()
    v=646621*eo(t/1.9); text(c,fmt(v),W/2,H/2+50,290,INK,eo(t/.3),B,"c"); text(c,"DE OAMENI VERIFICAȚI",W/2,H/2+140,60,ORG,eo(pr(t,.3,.4)),SB,"c",5)
def bands(c,x,y,w,h,sd,p,col,al=1.,n=13):
    r=random.Random(sd); rect(c,x,y,w,h,(.55,.66,.78),.07*al)
    for i in range(n):
        yy=y+h*(.04+.92*(i+r.uniform(.1,.9))/n); q=eo(p*1.6-i/n*.6); al2=(.45+.55*r.random())*al*q; g=cairo.LinearGradient(x,0,x+w,0)
        for s,a in((0,0),(.18,1),(.82,1),(1,0)): g.add_color_stop_rgba(s,*col,al2*a)
        c.set_source(g); hh=5+9*r.random(); c.rectangle(x,yy,w,hh); c.fill()
def dna(c,t,d,T):
    a=eo(t/.35); kicker(c,"PROFIL GENETIC",250,190,t); text(c,"Urma",430,280,56,INK,a,SB,"c")
    bands(c,330,310,200,560,77,pr(t,.1,.9),ORG)
    for i in range(3):
        x=760+i*300; p=eo(pr(t,.5+i*.18,.4)); text(c,f"Militarul {i+1}",x+100,280,50,INK,p,SB,"c"); bands(c,x,310,200,560,77 if i==1 else 20+i,pr(t,.5+i*.18,.9),INK,.9)
    p=eo(pr(t,1.55,.4)); text(c,"susținut de un avocat, în februarie 2009",W/2,970,42,GREY,p,MD,"c")
def unknown(c,t,d,T):
    a=eo(t/.3); q=T("e8","necunoscut"); text(c,"Profilul din depozit",470,250,50,INK,a,SB,"c"); bands(c,340,290,260,600,501,pr(t,0,.8),ORG)
    for i in range(6):
        x=800+(i%3)*300; y=290+(i//3)*320; p=eo(pr(t,.35+i*.13,.3)); bands(c,x,y,170,220,30+i,pr(t,.35+i*.13,.6),INK,.75,8); text(c,"testat",x+85,y+262,34,GREY,p,MD,"c")
        z=eo(pr(t,1.35+i*.17,.2)); 
        line(c,x+30,y+45,x+140,y+175,RED,.95*z,9); line(c,x+140,y+45,x+30,y+175,RED,.95*z,9)
    p=eo(pr(t,max(q,2.2),.35)); text(c,"NECUNOSCUT",470,985,86,RED,p,B,"c",5)
def map2(c,t,d,T):
    a=eo(t/.35); z=1+.06*t/d; c.save(); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2); k=74.; BX,BY=1760,700
    def P(x,y): return BX+x*k,BY-y*k
    c.save(); c.translate(BX,BY); c.scale(1.08,1); circ(c,0,0,10.6*k*.93,INK,.75*a,7); c.restore(); text(c,"centura Bucureștiului",*P(-10.0,-3.9),34,GREY,a,MD)
    line(c,*P(4,0),*P(-26,.2),(.8,.84,.88),.30*a,12); text(c,"A1",*P(-20.6,-.55),34,GREY,a,SB)
    u=P(-12.4,.9); g=P(-14.6,4.1); 
    c.set_source_rgba(.20,.33,.26,.7*a); c.save(); c.translate(u[0]-10,u[1]); c.scale(1.4,1); c.new_path(); c.arc(0,0,120,0,7); c.restore(); c.fill()
    pin(c,*u,t+.3,INK); text(c,"UNITATEA MILITARĂ",u[0]+34,u[1]+14,44,INK,a,B,tr=1)
    p=eo(pr(t,.45,.6)); c.set_dash([14,12]); line(c,*u,*g,ORG,.9,5,p); c.set_dash([]); pin(c,*g,max(0,t-.85)); q=eo(pr(t,.8,.35)); text(c,"DRAGOMIREȘTI",g[0]-34,g[1]-6,86,ORG,q,B,"r",2); text(c,"satul grupului, aflat în apropiere",g[0]-34,g[1]+40,36,INK,q,MD,"r"); c.restore()
    text(c,"hartă schematică",W-70,H-56,24,GREY,.8*a,MONO,"r",sh=False)
def code(c,t,d,T):
    a=eo(t/.35); x,y,w,h=500,300,920,480; c.save(); c.translate(W/2,H/2); c.rotate(-.018+.006*t); c.translate(-W/2,-H/2+(1-a)*60)
    rect(c,x+14,y+18,w,h,(0,0,0),.45*a); rect(c,x,y,w,h,(.80,.75,.64),a); rect(c,x+22,y+22,w-44,h-44,(.25,.20,.14),.5*a,2)
    dk=(.13,.11,.09); text(c,"CUMPĂRĂTOR SUB ACOPERIRE",x+60,y+92,40,dk,a,SB,tr=3,sh=False); line(c,x+60,y+116,x+w-60,y+116,dk,.6*a,2)
    text(c,"nume de cod",x+330,y+190,38,dk,.75*a,MD,sh=False); n="MARIAN GUȚĂ"; m=int(cl((t-.75)/.75)*len(n)); text(c,n[:m],x+330,y+276,92,dk,a,B,sh=False)
    text(c,"numele real",x+330,y+350,38,dk,.75*a,MD,sh=False); rect(c,x+330,y+372,430,52,dk,a*eo(pr(t,.2,.3)))
    rect(c,x+62,y+146,220,280,(.42,.40,.36),a); c.save(); c.rectangle(x+62,y+146,220,280); c.clip(); circ(c,x+172,y+254,56,(.10,.10,.10),a); c.save(); c.translate(x+172,y+430); c.scale(1,1.05); circ(c,0,0,112,(.10,.10,.10),a); c.restore(); c.restore(); c.restore()
def spain(c,t,d,T):
    u=eo(t/2.6); c0=(11.5-2.5*u,43.3); s=44+2*u; a=eo(t/.4); q=T("f4","Spania"); land(c,c0,s,{"ROU":ORG,"ESP":RED if t>q-.1 else (.22,.27,.32)},a)
    p0=proj(26.0,44.4,c0,s); p1=proj(-3.7,40.4,c0,s); p=eo(pr(t,.5,1.9)); n=60; c.set_line_width(5); c.set_source_rgba(*INK,.95); c.new_path()
    for i in range(int(n*p)+1): v=i/n; x=p0[0]+(p1[0]-p0[0])*v; y=p0[1]+(p1[1]-p0[1])*v-210*math.sin(math.pi*v); c.line_to(x,y)
    c.stroke(); pin(c,*p0,t); text(c,"ROMÂNIA",p0[0]+20,p0[1]-50,56,INK,a,B,tr=2)
    z=eo(pr(t,q-.1,.35)); 
    if z>0: pin(c,*p1,t-q+.2,RED); text(c,"SPANIA",p1[0],p1[1]+80,72,INK,z,B,"c",3)
    text(c,"povestea spusă vânzătorului",W/2,H-80,46,ORG,eo(pr(t,.6,.5)),SB,"c",1)
def prices(c,t,d,T):
    R=[(smg,2500,"pistolul-mitralieră",T("f5","2500")),(pistol,1000,"pistolul",T("f5","1000,"))]
    for i,(f,v,s,at) in enumerate(R):
        at=max(at,.05); p=eo(pr(t,at-.1,.4)); y=430+i*330
        if p<=0: continue
        f(c,480,y-30,3.4 if i==0 else 4.0,INK,p); text(c,fmt(v)+" €",860,y+10,210,ORG,p,B); text(c,s,866,y+78,56,INK,p,MD); line(c,250,y+126,1670,y+126,INK,.2*p,2,p)
def deals(c,t,d,T):
    R=[("6 NOIEMBRIE",3,-1),("7 NOIEMBRIE",4,T("f8","4.")),("27 NOIEMBRIE",5,T("f8","5."))]
    for i,(s,n,at) in enumerate(R):
        p=eo(pr(t,at-.15,.35)) if at>0 else eo(t/.3); x=380+i*580
        if p<=0: continue
        text(c,s,x,330,48,ORG,p,SB,"c",3); text(c,str(n),x,600,300,INK,p,B,"c"); text(c,"arme",x,665,50,GREY,p,MD,"c")
        for k in range(n): smg(c,x-(n-1)*48+k*96,760,.62,INK,.9*eo(pr(t,max(at,0)+k*.07,.2)))
        if i: line(c,x-330,500,x-250,500,INK,.5*p,4,p)
def bigcount(c,t,n,s,x=170,y=300,col=ORG): text(c,fmt(n*eo(t/.9)),x,y,220,col,eo(t/.3),B); 
def grid27(c,t,d,T):
    lit=27*eo(pr(t,T("f14","27")-.2 if T("f14","27")>0 else 0,1.2)); w=text(c,str(int(round(lit))),190,350,250,ORG,1,B); text(c,"de arme cumpărate sub acoperire",190+w+40,290,64,INK,eo(t/.4),SB); text(c,"din 62 dispărute",190+w+40,348,48,GREY,eo(t/.4),MD)
    row62(c,int(round(lit)),cl(.35+t/1.2))
def grid51(c,t,d,T):
    q=T("i2","62."); lit=51*eo(pr(t,.45,.9)); w=text(c,str(int(round(lit))),190,350,250,GRN,1,B); text(c,"recuperate, după documentele găsite",190+w+40,290,64,INK,eo(t/.4),SB); z=eo(pr(t,q+.2,.4)); text(c,"11 lipsesc",190+w+40,356,56,RED,z,SB)
    row62(c,int(round(lit)),1,GRN,RED if z>.2 else GREY,.30+.6*z)
def match(c,t,d,T):
    a=eo(t/.35); q=T("g8","Genetice"); text(c,"Urma din depozit",520,230,52,INK,a,SB,"c"); bands(c,390,270,260,600,901,pr(t,0,.7),ORG); text(c,"Baza națională de date genetice",1290,230,52,INK,a,SB,"c")
    stop=q+.1; sc=(min(t,stop))*9.; f=cl((t-stop)/.35)
    c.save(); c.rectangle(1130,262,320,620); c.clip()
    pos=sc%1 if t<stop else (1-eo(f))*(stop*9.%1); base=int(sc) if t<stop else 0
    for j in(-1,0,1):
        sd=901 if (t>=stop and j==0) else 40+base+j; bands(c,1160,270+(j+(pos if t<stop else 0))*640,260,600,sd,1.,ORG if sd==901 else INK,.95 if sd==901 else .6)
    c.restore()
    p=eo(pr(t,stop+.25,.35)); line(c,660,570,1150,570,GRN,p,5,p); text(c,"POTRIVIRE",905,545,92,GRN,p,B,"c",4); text(c,"era în bază pentru o tâlhărie",W/2,975,50,INK,eo(pr(t,stop+.6,.4)),MD,"c")
def timeline(c,t,d,T):
    y=600; line(c,260,y,1660,y,INK,.7,4,eo(t/1.2)); R=[(330,"FEBRUARIE 2009","urmele sunt analizate",.2,ORG),(1590,"DECEMBRIE 2009","oamenii devin suspecți",1.1,INK)]
    for x,s,u,at,col in R:
        p=eo(pr(t,at,.35)); circ(c,x,y,17*p,col,1); al="l" if x<900 else "r"; text(c,s,x-(20 if al=="l" else -20),y-120,66,col,p,B,al,2); text(c,u,x-(20 if al=="l" else -20),y-66,46,INK,p,MD,al)
    q=eo(pr(t,2.2,.4)); 
    for i in range(11): x=330+1260*(i+.5)/11; circ(c,x,y,5,INK,.6*eo(pr(t,.4+i*.07,.2)))
    text(c,"răspunsul era deja acolo",W/2,y+140,84,ORG,q,B,"c",2)
def sil(c,x,y,s,col=(.10,.12,.14),a=1.,rim=INK,ra=.5):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-105,200); c.curve_to(-105,90,-72,66,-30,52); c.curve_to(-22,46,-22,36,-28,22); c.curve_to(-52,-10,-48,-84,0,-86); c.curve_to(48,-84,52,-10,28,22); c.curve_to(22,36,22,46,30,52); c.curve_to(72,66,105,90,105,200); c.close_path()
    c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(*rim,ra*a); c.set_line_width(2.5); c.stroke(); c.restore()
def sentences(c,t,d,T):
    at=[max(.05,T("h2","15")),max(.05,T("h2","14")),T("h2","14",7.2)]
    text(c,"PRIMA INSTANȚĂ, 2011",W/2,190,44,ORG,eo(t/.4),SB,"c",4)
    for i in range(3):
        x=480+i*480; p=eo(pr(t,at[i]-.1,.35)); sil(c,x,470,1.25,a=eo(pr(t,i*.08,.3))); text(c,["15 ani","14 ani","14 ani"][i],x,850,130,INK,p,B,"c"); 
    text(c,"achitați definitiv de furt, opt luni mai târziu",W/2,960,46,GREY,eo(pr(t,max(at[2]+.8,2.9),.4)),MD,"c")
def six(c,t,d,T):
    q=T("h6","12"); text(c,"ÎNALTA CURTE, 2013",W/2,190,44,ORG,eo(t/.4),SB,"c",4)
    for i in range(6): sil(c,310+i*260,500+(0 if i else 0),1.0+(.12*eo(pr(t,q-.6,.4)) if i==0 else 0),a=eo(pr(t,i*.08,.3)),rim=ORG if (i==0 and t>q-.6) else INK,ra=.9 if (i==0 and t>q-.6) else .45)
    p=eo(pr(t,q-.1,.35)); text(c,"12 ani",310,850,130,ORG,p,B,"c"); text(c,"liderul grupării",310,905,44,INK,p,MD,"c"); text(c,"condamnați definitiv",1090,790,56,INK,eo(pr(t,.6,.4)),SB,"c",1)
def money(c,t,d,T):
    q=T("i1","10"); k=eo(t/.9); text(c,"A CERUT",260,300,46,ORG,eo(t/.3),SB,tr=4); rect(c,260,340,1400*k,120,INK,.85); text(c,fmt(500000)+" €",290,430,92,(.08,.1,.12),eo(pr(t,.3,.3)),B,sh=False)
    p=eo(pr(t,q-.45,.35)); text(c,"A PRIMIT",260,620,46,ORG,p,SB,tr=4); rect(c,260,660,28*p,120,ORG,1); text(c,fmt(10000)+" €",330,752,110,INK,eo(pr(t,q-.1,.3)),B)
def sources(c,t,d,T):
    R=[("0","unele surse","„s-au găsit toate”",.0,GREY),("10","șeful DIICOT","de atunci",.25,INK),("11","calculul nostru","62 dispărute − 51 recuperate",T("i3","11.")-.1,ORG)]
    text(c,"CÂTE ARME LIPSESC?",W/2,220,64,INK,eo(t/.4),B,"c",4)
    for i,(n,s,u,at,col) in enumerate(R):
        p=eo(pr(t,at,.35)); x=400+i*560; text(c,n,x,620,300,col,p,B,"c"); text(c,s,x,710,56,INK,p,SB,"c"); text(c,u,x,762,38,GREY,p,MD,"c")
        if i: line(c,x-280,380,x-280,780,INK,.2,2,eo(t/.6))
def unk2(c,t,d,T):
    for i in range(4): sil(c,480+i*320,500,1.25,(.05,.06,.075),eo(pr(t,i*.12,.4)),INK,.55); text(c,"?",480+i*320,530,120,ORG,eo(pr(t,.35+i*.12,.3))*(.75+.25*math.sin(t*3+i)),B,"c")
    p=eo(pr(t,.8,.4)); text(c,"URME GENETICE NEIDENTIFICATE",W/2,860,80,INK,p,B,"c",3); text(c,"dosarul din 2012",W/2,920,46,GREY,p,MD,"c")
def end1(c,t,d,T):
    a=eo(t/.4); text(c,"RECONSTITUIT",W/2,500,170,INK,a,B,"c",14); line(c,W/2-420,548,W/2+420,548,ORG,a,5,eo(pr(t,.2,.6))); text(c,"cazuri refăcute din documente",W/2,620,56,INK,eo(pr(t,.5,.4)),MD,"c",1)
def end2(c,t,d,T):
    a=eo(t/.4)*(1-eo(pr(t,d-.9,.9))); text(c,"RECONSTITUIT",W/2,190,96,INK,a,B,"c",9); line(c,W/2-240,220,W/2+240,220,ORG,a,4)
    rect(c,250,360,800,450,(0,0,0),.45*a); rect(c,250,360,800,450,INK,.55*a,3); text(c,"URMĂTORUL DOSAR",650,860,46,INK,a,SB,"c",3)
    circ(c,1430,585,172,(0,0,0),.45*a); circ(c,1430,585,172,ORG,a,5); text(c,"ABONEAZĂ-TE",1430,860,46,ORG,a,SB,"c",3)
    text(c,"Voce generată cu AI · scenele de reconstituire sunt create cu AI și 3D · sursele sunt în descriere",W/2,1000,30,GREY,a,MD,"c")
BG=dict(count62="a4_door",map1="",inv2="c7_hands",calendar="d4_keys",people="",dna="e3_lab",unknown="g8_cell",map2="",code="f3_seat",spain="",prices="f5_money",deals="f8_sacks",grid27="c7_crates",match="g7_lab",timeline="g9_archive",sentences="h2_court",six="h7_hall",money="h4_paper",grid51="c7_crates",sources="i3_desk",unk2="e9_shadow",end1="i7_end",end2="i7_end")
BG["code"]="d4_keys"
# ================== suprapuneri pe cadrele realiste
def over(c,s,t,d,T):
    o=s["o"]; k=s["kind"]
    if k in "vi" and "title" not in o:
        lab="DIALOG RECONSTITUIT" if o.get("dlg") else "RECONSTITUIRE"; a=.80*eo(pr(t,.1,.4)); w=tw(c,lab,MONO,22,2); rect(c,64,54,w+52,42,(0,0,0),.38*a); circ(c,84,75,5,ORG,a); text(c,lab,100,83,22,INK,a,MONO,tr=2,sh=False)
    if k=="s": a=.80*eo(pr(t,.1,.4)); lab="MACHETĂ 3D, DUPĂ DISTANȚELE DIN DOSAR"; w=tw(c,lab,MONO,22,2); rect(c,64,54,w+52,42,(0,0,0),.38*a); circ(c,84,75,5,BLU,a); text(c,lab,100,83,22,INK,a,MONO,tr=2,sh=False)
    at=o.get("at",.25)
    if "date" in o:
        p=eo(pr(t,at,.45)); q=1-eo(pr(t,at+3.0,.5)); shade(c,.55*p*q,"b"); line(c,96,H-(190 if "sub" in o else 140),96,H-86,ORG,p*q,6,p); text(c,o["date"],124,H-(134 if "sub" in o else 96),76,INK,p*q,B,tr=2)
        if "sub" in o: text(c,o["sub"],126,H-88,42,INK,.9*p*q,MD)
    if "num" in o or "txt" in o:
        p=eo(pr(t,at,.4)); shade(c,.74*p,"b"); v=o.get("txt") or fmt(o["num"]*eo(pr(t,at,1.1 if o["num"]>100 else .5))); 
        if k!="r": text(c,v,96,H-150,190,ORG,p,B); text(c,o["cap"],100,H-88,50,INK,p,SB)
    if "tag" in o:
        p=eo(pr(t,.5,.5)); shade(c,.6*p,"b"); line(c,96,H-190,96,H-86,ORG,p,6,p); text(c,o["tag"],124,H-134,76,INK,p,B,tr=2); text(c,o["tagsub"],126,H-88,42,INK,.9*p,MD)
    if "dist" in o:
        A=s["anc"]; q=A[min(len(A)-1,int(t*30))]; p=eo(pr(t,.9,.4)); x,y=q["m"]; x=cl(x,260,W-520); y=cl(y,260,H-120); w=tw(c,o["dist"],B,130); c.save(); c.translate(0,-30)
        rect(c,x-30,y-150,max(w,tw(c,o["cap"],MD,42))+60,190,(.03,.04,.06),.72*p); rect(c,x-30,y-150,6,190,ORG,p); text(c,o["dist"],x,y-40,130,ORG,p,B); text(c,o["cap"],x+2,y+14,42,INK,p,MD); c.restore()
        for e in "ab": 
            xx,yy=q[e]
            if 0<xx<W and 0<yy<H: circ(c,xx,yy,9,ORG,p); circ(c,xx,yy,20,ORG,.6*p,3)
    if "gap" in o:
        p=eo(pr(t,1.0,.6)); x0,x1,y0,y1=725,1270,340,950
        for (a,b,cc,dd) in((x0,y1,x1,y1),(x1,y1,x1,y0)): line(c,a,b,cc,dd,ORG,.95,4,p)
        for x,y,v in((x0,y1,1),(x1,y1,1),(x1,y0,0)): (line(c,x,y-14,x,y+14,ORG,p,4) if v else line(c,x-14,y,x+14,y,ORG,p,4))
        text(c,"100 cm",(x0+x1)/2,y1+58,60,ORG,eo(pr(t,2.7,.3)),B,"c"); text(c,"130 cm",x1+26,(y0+y1)/2,60,ORG,eo(pr(t,.95,.3)),B)
    if "title" in o:
        a=eo(pr(t,.5,1.0))*(1-eo(pr(t,d-.55,.5))); shade(c,.0); rect(c,0,0,W,H,(0,0,0),.30*a); text(c,"62 DE ARME",W/2,H/2+30,250,INK,a,B,"c",14); line(c,W/2-430,H/2+72,W/2+430,H/2+72,ORG,a,5,eo(pr(t,.9,.8))); text(c,"Furtul de la Ciorogârla",W/2,H/2+146,70,INK,a*eo(pr(t,1.2,.6)),MD,"c",3)
    if "inv" in o:
        p=eo(pr(t,.05,.35)); shade(c,.7*p,"b"); text(c,"20",96,H-120,210,ORG,p,B); text(c,"de pistoale-mitralieră",320,H-126,72,INK,p,SB)
def arch(c,s,t,d,T,box):
    x,y,w,h=box; o=s["o"]; a=eo(t/.3); L=o["side"]=="R"
    for sx,sy in((0,0),(1,0),(0,1),(1,1)):
        X,Y=x-14+sx*(w+28),y-14+sy*(h+28); line(c,X,Y,X+(28 if not sx else -28),Y,ORG,a,3); line(c,X,Y,X,Y+(28 if not sy else -28),ORG,a,3)
    for q,l in enumerate(("Imagini reale: Poliția Română / DIICOT","descinderile din 27 decembrie 2009")): text(c,l,x+w/2,y+h+56+q*34,28,INK if q==0 else GREY,.95*a,MD,"c")
    if (t*1.4)%1<.6: circ(c,x+6,y-36,7,RED,a)
    text(c,"ARHIVĂ",x+24,y-28,26,INK,a,MONO,tr=2)
    tx=150 if L else 760
    if "num" in o:
        v=int(round(o["num"]*eo(pr(t,.1,.9)))); ww=text(c,str(v),tx,640,380,ORG,a,B); text(c,"/ "+str(o["of"]),tx+ww+30,640,150,GREY,a,SB); text(c,o["cap"],tx+6,720,56,INK,a,MD); rect(c,tx+6,770,900,16,INK,.18); rect(c,tx+6,770,900*v/62,16,ORG,1)
    else: 
        text(c,o["big"],tx,560,150,INK,eo(pr(t,.1,.4)),B,tr=3); line(c,tx+4,600,tx+760,600,ORG,a,5,eo(pr(t,.2,.6))); text(c,o["cap"],tx+4,668,50,INK,eo(pr(t,.35,.4)),MD)
