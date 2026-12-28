"""python video/mix.py <core> <voce_dir> <sfx_dir> <out.wav>: voce, dialoguri, muzică puțină, efecte foarte discrete, -14 LUFS"""
import sys,os,subprocess,numpy as np,pyloudnorm as pyln
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
HERE=os.path.dirname(os.path.abspath(__file__)); CORE,VD,SD,OUT=sys.argv[1:5]; sys.path[:0]=[HERE,CORE+"/sound"]
import tl,heist_tracks as HT,voice_chain as VC
SR=44100; L,SH,TOT=tl.build(); N=int(TOT/tl.FPS*SR); START={x["id"]:x["t0"]/tl.FPS for x in SH}; END={x["id"]:x["t1"]/tl.FPS for x in SH}
def load(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"]),np.float32).astype(np.float64)
def loud(x):
    e=np.sqrt(np.convolve(x*x,np.ones(2205)/2205,"same")); q=e[e>e.max()*.12]; return 20*np.log10(np.sqrt(np.mean(q**2))+1e-9)
def put(b,x,t,g=1.):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
def fades(x,a,b):
    x=x.copy(); a=int(a*SR); b=int(b*SR)
    if a: x[:a]*=.5-.5*np.cos(np.linspace(0,np.pi,a))
    if b: x[-b:]*=.5+.5*np.cos(np.linspace(0,np.pi,b))
    return x
rng=np.random.default_rng(3); ir=rng.normal(size=int(.35*SR))*np.exp(-np.linspace(0,7,int(.35*SR))); ir=sosfilt(butter(2,[250,4500],"bandpass",fs=SR,output="sos"),ir); ir/=np.sqrt((ir**2).sum())
voice=np.zeros(N); act=np.zeros(N)
for k,v in tl.V.items():
    p=f"{VD}/{k}.mp3"
    if not os.path.exists(p): print("lipsă voce",k); continue
    x=VC.chain(load(p),SR).astype(np.float64)
    if k[0]=="X":
        if k=="X4": x=sosfilt(butter(4,[380,3000],"bandpass",fs=SR,output="sos"),x); x=np.tanh(x*3.2)/2.2; x+=rng.normal(size=len(x))*.0035
        else: x=x+fftconvolve(x,ir)[:len(x)]*.16
        x*=10**((-20.5-loud(x))/20)
    t=L[k][0]; put(voice,x,t); i=int(t*SR); act[i:i+len(x)]=1
vl=pyln.Meter(SR).integrated_loudness(voice); voice*=10**((-16-vl)/20)
# ---- muzica: doar în momentele tensionate
mus=np.zeros(N); M=[("clockwork",L["a4"][0]-.4,L["T"][0]+4.3,2.2,3.0,0),("clockwork",L["c3"][0],START["c6_seal"]-.2,3.,2.2,-2),("vault_run",START["c7_locker"],L["c9"][0]+4.6,2.5,3.,-2),("memory_piano",L["e4"][0]-.2,L["e7"][0]+.4,2.5,3.,0),
 ("spy_wire",L["f6"][0]-.3,START["f11_refuse"]+.2,3.,1.6,-1),("clockwork",L["f13"][0],L["g2"][0]+1.,2.5,2.5,-1),("memory_piano",L["h3"][0],L["h4"][0]+5.6,2.5,3.,-2),("memory_piano",L["i4"][0],TOT/30-.1,3.,4.5,0)]
for n,a,b,fi,fo,g in M:
    x=getattr(HT,n)(b-a+8)[:int((b-a)*SR)]; x=x*10**((-20-pyln.Meter(SR).integrated_loudness(x))/20); put(mus,fades(x,fi,fo),a,10**(g/20)); print("muzică",n,round(a,1),round(b,1))
s=np.ones(int(.5*SR))/int(.5*SR); du=fftconvolve(act,s,"same").clip(0,1); mus*=10**((-15.5+5.5*(1-du))/20)
# ---- lovituri joase
def hit(f0=62,f1=31,d=2.6): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)*np.minimum(1,t/.008)
sfx=np.zeros(N)
for t,g in((START["count62"],.26),(L["T"][0]+.45,.34),(START["e9_shadow"],.20),(START["f11_refuse"],.18),(START["grid27"],.16),(START["i5_forest"],.12),(START["unknown"]+2.4,.16)): put(sfx,hit(),t,g)
# ---- efecte: nume, plan, decalaj, nivel dB (vocea e la -16)
F=[("car_gravel","a0_headlights",-.8,-33),("wind_forest","a1_forest",0,-40),("snow_steps","a2_soldiers",0,-34),("snow_steps","a2_walkpost",0,-35),("wind_forest","a2_face",-.5,-37),("crow","a2_face",2.6,-41),("wire_snap","a4_cut",1.75,-29),("steel_door","a4_door",0,-36),("police_radio","a5_checkpoint",.1,-38),("furnace","a6_stoker",0,-37),
("whoosh","t_title",.1,-34),("wind_forest","t_title",0,-37),("wind_forest","S1",0,-38),("whoosh","map1",0,-40),("wind_forest","b3_lane",0,-39),("tick","S3",.9,-40),("tick","S4",.9,-40),("wind_forest","b6_lamp",0,-39),
("rain_soft","c1_torch",0,-38),("steps_leaves","c1_torch",.2,-37),("rain_soft","c2_print",0,-39),("wire_snap","c3_bend",.7,-31),("steps_leaves","c4_run",0,-34),("steel_door","c5_slide",0,-33),("cabinet","c7_locker",.2,-35),("steel_door","c7_crates",.2,-41),("sack","c7_hands",0,-36),("pistol_drop","c8_pistol",.9,-32),("steps_leaves","c8_bayonet",0,-39),("steps_leaves","c9_carry",0,-35),
("rain_soft","d1_alt",0,-37),("rain_soft","d3_door",0,-38),("rain_soft","d1_sergeant",0,-37),("cabinet","d2_empty",.2,-39),("tick","calendar",1.4,-38),("police_radio","d5_queue",.2,-39),("car_leave","d5_car",.4,-41),("snow_steps","d8_lineup",0,-37),("steps_leaves","d7_dog",0,-37),("camera_flash","e2_escort",.6,-37),("camera_flash","e3_lawyer",.5,-38),("lab_hum","e3_lab",0,-46),("furnace","e4_fire",0,-34),("cell_door","e5_corridor",.1,-34),("phone_line","e6_phone",0,-38),
("paper","e7_file",.3,-36),("lab_hum","g8_cell",0,-46),("wind_forest","f1_village",0,-39),("car_gravel","f3_buyer",0,-41),("money","f5_money",.2,-36),("car_gravel","f6_stop",.6,-37),("car_leave","f6_leave",.2,-36),("sack","f7_open",0,-35),("sack","f8_sacks",.2,-37),("police_radio","f9_van",-.2,-37),("wind_forest","f9_lens",0,-39),("steps_leaves","f12_back",0,-37),("sack","f13_sacks",.2,-36),
("van_pass","g1_vans",1.2,-34),("police_radio","g1_breach",0,-39),("breach","r14",-.55,-29),("raid_shouts","r14",0,-37),("steps_leaves","r35",0,-40),("cabinet","g4_bench",.3,-41),("snow_steps","g6_release",0,-36),("lab_hum","g7_lab",0,-46),("paper","g9_archive",.6,-36),("court_room","h2_court",0,-40),("paper","h2_judge",.4,-36),("cabinet","h3_attic",.2,-41),
("steel_door","h4_door",.2,-41),("paper","h4_paper",.2,-37),("wind_forest","h5_booth",0,-39),("rain_soft","h6_court",0,-39),("court_room","h7_accused",0,-41),("snow_steps","i1_walk",0,-36),("money","money",2.4,-40),("rain_soft","i3_desk",0,-42),("crow","i5_forest",0,-38),("wind_forest","i6_shed",0,-37),("wind_forest","i7_end",0,-38),("whoosh","end1",0,-38)]
for n,s_,o,lv in F:
    x=load(f"{SD}/{n}.mp3"); mx=END[s_]-START[s_]-o+.45; x=x[:int(max(.4,mx)*SR)]; x=fades(x,.05 if n not in("wire_snap","breach","pistol_drop","tick","camera_flash") else .003,min(.6,len(x)/SR/3)); g=10**((lv-loud(x))/20); pk=np.abs(x).max()*g
    if pk>.22: g*=.22/pk
    put(sfx,x,START[s_]+o,g)
# aer de noapte, abia perceptibil, ca să nu existe liniște digitală
air=sosfilt(butter(2,[90,900],"bandpass",fs=SR,output="sos"),rng.normal(size=N)); air*=10**(-61/20)/np.sqrt(np.mean(air**2))
st=np.stack([voice+mus+sfx+air]*2,1); w=int(.011*SR); m2=np.roll(mus+.6*sfx,w); m2=sosfilt(butter(1,300,"highpass",fs=SR,output="sos"),m2)*.35; st[:,0]+=m2; st[:,1]-=m2
st=fades(st[:,0],.05,.8)[:,None]*[1,0]+fades(st[:,1],.05,.8)[:,None]*[0,1]
me=pyln.Meter(SR); st*=10**((-14-me.integrated_loudness(st))/20); c=10**(-2.4/20)
for _ in range(2):
    pk=np.abs(st).max(1); g=np.minimum(1,c/np.maximum(pk,1e-9)); from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=uniform_filter1d(minimum_filter1d(g,441),441); st*=g[:,None]; st*=10**((-14-me.integrated_loudness(st))/20)
st=np.clip(st,-c,c); print("LUFS",round(me.integrated_loudness(st),2),"vârf",round(20*np.log10(np.abs(st).max()),2),"durată",round(len(st)/SR,2))
wavfile.write(OUT,SR,(st*32767).astype(np.int16))
for n,b in(("voce",voice),("muzică",mus),("efecte",sfx)): print(n,"LUFS",round(me.integrated_loudness(b),1))
