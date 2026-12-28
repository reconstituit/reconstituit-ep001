"""Cronologia: replici + planuri. Timpii planurilor sunt relativi la începutul replicii (din transcrierea pe cuvinte)."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); V=json.load(open(D+"/voice.json")); FPS=30
GAP=.38; LEAD=1.6
PAUSE=dict(a3=.7,a5=.5,a7=.5,a8=.6,b1=.5,b6=1.0,c4=.5,c6=.6,c9=1.0,d3=.38,d8=.7,e5=.6,e6=.8,e7=.5,e9=1.2,f3=.55,f9=.7,f10=.1,f11=.25,X5=.24,X2=.3,X3=.7,X4=.4,X1=.5,X7=.25,f14=1.0,g2=.5,g5=.6,g9=.35,h1=.45,h3=.6,h5=.6,h7=1.1,i1=.7,i4=.7,i5=.6,i6=1.1,i7=.4)
TITLE=4.6; END=8.2
# (moment, fel, id, opțiuni): v=clip, i=imagine 2.5D, s=machetă 3D, g=grafică, r=filmare reală
S={
"a1":[(0,"v","a0_headlights",{"date":"IANUARIE 2009","sub":"lângă București"}),(3.0,"i","a1_forest",{"m":"right","fog":1})],
"a2":[(0,"i","a2_soldiers",{"m":"in","snow":1}),(2.4,"v","a2_walkpost",{}),(4.7,"i","a2_depot",{"m":"in","fog":1})],
"a3":[(0,"v","a2_face",{})],
"a4":[(0,"v","a4_cut",{"ss":1.6}),(2.6,"i","a4_door",{"m":"in","dust":1}),(4.55,"g","count62",{})],
"a5":[(0,"v","a5_checkpoint",{"num":76010,"at":1.5,"cap":"polițiști trimiși pe urmele lor","blue":1})],
"a6":[(0,"i","a6_dock",{"m":"left","dust":1}),(2.6,"i","a6_stoker",{"m":"in","flick":1,"dust":1})],
"a7":[(0,"i","a7_trunk",{"m":"in","fog":1})],
"a8":[(0.75,"v","a8_deal",{})],
"T":[(0,"i","t_title",{"m":"in","fog":1,"title":1})],
"b1":[(0,"s","S1",{"ss":0})],
"b2":[(0,"s","S2",{"ss":0,"tag":"UNITATEA MILITARĂ","tagsub":"Ciorogârla, județul Ilfov"}),(3.6,"g","map1",{})],
"b3":[(0,"v0","b3_lane",{"m":"in","fog":1}),(4.0,"i","b3_fence",{"m":"right","fog":1})],
"b4":[(0,"s","S3",{"dist":"70 m","cap":"până la poartă"}),(3.1,"s","S4",{"dist":"200 m","cap":"până la primul post"})],
"b5":[(0,"s","S5",{"dist":"30 m","cap":"până la gard"})],
"b6":[(0,"i","b6_lamp",{"m":"up","fog":1}),(3.2,"i","b6_bulb",{"m":"in","fog":1})],
"c1":[(0,"i","c1_torch",{"m":"in","rain":1})],
"c2":[(0,"i","c2_tyres",{"m":"in","rain":1}),(3.5,"i","c2_print",{"m":"right","rain":1})],
"c3":[(0,"i","c3_bend",{"m":"in","fog":1}),(2.8,"i","c3_hole",{"m":"in","fog":1,"gap":1})],
"c4":[(0,"v","c4_run",{})],
"c5":[(0,"v","c5_slide",{"max":2.75}),(2.65,"i","c5_hasp",{"m":"in","dust":1})],
"c6":[(0,"i","c6_seal",{"m":"in"})],
"c7":[(0,"i","c7_locker",{"m":"in","dust":1}),(2.0,"i","c7_crates",{"m":"left","dust":1}),(3.2,"i","c7_hands",{"m":"in","dust":1,"inv":1}),(6.0,"g","inv2",{})],
"c8":[(0,"i","c8_pistol",{"m":"in","dust":1}),(2.95,"i","c8_bayonet",{"m":"right","fog":1}),(5.1,"i","c8_mags",{"m":"left","fog":1})],
"c9":[(0,"v","c9_carry",{}),(2.9,"i","a3_listen",{"m":"in","snow":1,"txt":"20–30","at":.2,"cap":"de minute, după experimentul făcut mai târziu"})],
"d1":[(0,"i","d1_alt",{"m":"right","rain":1,"date":"28 IANUARIE 2009","sub":"ora 10:30"}),(3.7,"i","d1_sergeant",{"m":"in","rain":1})],
"X1":[(0,"i","d1_hasp",{"m":"in","rain":1,"dlg":1})],
"X7":[],
"d2":[(0,"i","d2_inside",{"m":"in","dust":1}),(2.35,"i","d2_empty",{"m":"left","dust":1})],
"d3":[(0,"i","d3_door",{"m":"left","rain":1})],
"d4":[(0,"i","d4_keys",{"m":"in","dust":1,"flick":1}),(1.75,"g","calendar",{})],
"d5":[(0,"i","d5_queue",{"m":"in","snow":1}),(1.55,"v","d5_car",{"num":22098,"at":1.4,"cap":"filtre ale poliției","blue":1}),(4.65,"g","people",{})],
"d6":[(0,"i","d6_cap",{"m":"in","dust":1}),(4.4,"i","d6_corridor",{"m":"in","num":14,"at":.3,"cap":"ofițeri și subofițeri demiși, cel puțin"})],
"d7":[(0,"v","d7_dog",{})],
"d8":[(0,"i","d8_lineup",{"m":"right","snow":1})],
"e1":[(0.3,"i","e1_exam",{"m":"in","dust":1})],
"e2":[(0,"i","e2_escort",{"m":"in","flash":1}),(2.95,"i","d8_faces",{"m":"left","snow":1})],
"e3":[(0,"i","e3_lawyer",{"m":"in","flash":1}),(2.9,"i","e3_lab",{"m":"in"}),(5.9,"i","e3_work",{"m":"right","dust":1})],
"e4":[(0,"v","e4_fire",{"flick":1})],
"e5":[(0,"i","e5_corridor",{"m":"in","dust":1,"flick":1})],
"e6":[(0,"i","e6_phone",{"m":"in"}),(3.0,"i","e5_window",{"m":"in","snow":1}),(5.05,"i","e6_bread",{"m":"in","flick":1,"dust":1})],
"e7":[(0.15,"i","e7_file",{"m":"in","dust":1})],
"e8":[(0,"i","g8_cell",{"m":"right"}),(2.7,"g","unknown",{})],
"e9":[(0,"i","e9_shadow",{"m":"in","fog":1})],
"f1":[(0,"i","f1_village",{"m":"right","fog":1,"date":"SEPTEMBRIE 2009","at":2.0}),(4.2,"g","map2",{})],
"f2":[(0.5,"i","f2_seller",{"m":"in","fog":1})],
"f3":[(0,"v","f3_buyer",{"ss":2.15}),(2.75,"g","code",{})],
"X2":[(0,"i","f4_car",{"m":"in","dlg":1})],
"X3":[(0,"v","f4_talk",{"dlg":1})],
"f4":[(0,"i","f4_alt",{"m":"in","fog":1}),(4.0,"g","spain",{})],
"f5":[(0,"i","f5_money",{"m":"in","dust":1}),(3.15,"i","f5_yard",{"m":"right"}),(7.05,"g","prices",{})],
"f6":[(0,"i","f6_stop",{"m":"in","fog":1}),(4.15,"i","f6_sack",{"m":"in","fog":1}),(6.5,"v","f6_leave",{})],
"f7":[(0,"i","f7_open",{"m":"in","dust":1}),(1.7,"i","f7_serial",{"m":"left","dust":1})],
"f8":[(0,"i","f8_sacks",{"m":"in","fog":1}),(1.5,"g","deals",{})],
"X4":[(0,"v","f9_van",{"dlg":1})],
"f9":[(0,"i","f9_hide",{"m":"in","fog":1}),(3.9,"i","f9_lens",{"m":"right","fog":1})],
"f10":[(0.6,"i","f10_barrel",{"m":"in","fog":1,"date":"3 DECEMBRIE 2009"})],
"f11":[(0.35,"v","f11_refuse",{"dlg":1})],
"X5":[],
"f12":[(0,"v","f12_back",{}),(3.55,"i","f12_eyes",{"m":"in"})],
"f13":[(0,"i","f13_sacks",{"m":"in","num":13,"at":1.6,"cap":"arme într-o singură seară"})],
"f14":[(1.2,"g","grid27",{})],
"g1":[(0,"v","g1_vans",{"date":"27 DECEMBRIE 2009","sub":"ora 6:00","blue":1}),(4.4,"i","g1_breach",{"dlg":1,"m":"right","blue":1,"snow":1})],
"g2":[(0,"r","r14",{"bg":"g3_barrel","side":"R","big":"IMAGINI REALE","cap":"filmate de poliție în timpul descinderilor"}),(2.9,"r","r47",{"bg":"g3_barrel2","src":"g4_bench","side":"L","big":"PROBA NR. 1","cap":"arma pusă lângă ruleta criminaliștilor","ss":9})],
"g3":[(0,"r","r35",{"bg":"g3_barrel","side":"R","big":"BUTOIUL","cap":"un pachet învelit în folie, la lumina lanternei","draw":"barrel"})],
"g4":[(0,"i","g4_bench",{"m":"in","dust":1}),(3.7,"i","g4_paint",{"m":"right","dust":1})],
"g5":[(0,"r","r72",{"bg":"c7_crates","side":"L","num":35,"of":62,"cap":"arme recuperate din 62"})],
"g6":[(0,"i","g6_release",{"m":"in","snow":1,"date":"23 DECEMBRIE 2009"})],
"g7":[(0,"i","g7_lab",{"m":"in"})],
"g8":[(0.2,"g","match",{})],
"g9":[(0,"i","g9_archive",{"m":"in","dust":1}),(4.85,"g","timeline",{})],
"h1":[(0,"i","h1_bench",{"m":"left","dust":1}),(3.45,"i","h1_corridor",{"m":"in","dust":1})],
"h2":[(0,"i","h2_court",{"m":"in","dust":1,"date":"IANUARIE 2011"}),(2.1,"i","h2_judge",{"m":"in","dust":1}),(5.55,"g","sentences",{})],
"h3":[(0,"i","h3_house",{"m":"right","fog":1}),(3.0,"i","h3_attic",{"m":"in","dust":1,"txt":"+15","at":.2,"cap":"arme, în casa bunicilor"})],
"h4":[(0,"i","h4_door",{"m":"in","dust":1,"date":"SEPTEMBRIE 2011"}),(3.6,"i","h4_paper",{"m":"left","dust":1,"flick":1})],
"h5":[(0,"i","h5_guard",{"m":"in"}),(3.35,"i","h5_booth",{"m":"in","snow":1,"flick":1})],
"h6":[(0,"i","h6_court",{"m":"in","rain":1,"date":"DECEMBRIE 2013"}),(3.15,"g","six",{})],
"h7":[(0,"i","h7_accused",{"m":"in","dust":1}),(2.7,"i","h7_gym",{"m":"right","dust":1}),(4.3,"i","c7_dark",{"src":"d2_empty","m":"right","dust":1}),(8.4,"i","h7_hall",{"m":"in","dust":1})],
"i1":[(0,"v","i1_walk",{"max":2.4}),(1.95,"g","money",{})],
"i2":[(0,"r","r86",{"bg":"c7_crates","src":"c8_mags","side":"R","big":"RECUPERATE","cap":"o parte dintre ele, filmată de poliție în 2009"}),(2.9,"g","grid51",{})],
"i3":[(0,"i","i3_desk",{"m":"in","rain":0,"flick":1,"dust":1}),(4.0,"g","sources",{})],
"i4":[(0,"i","i4_swabs",{"m":"in"}),(2.9,"g","unk2",{})],
"i5":[(0,"i","i5_forest",{"m":"in","fog":1}),(.6,"i","i5_wire",{"m":"right","fog":1}),(2.1,"i","i5_bulb",{"m":"in","fog":1})],
"i6":[(0,"i","i6_shed",{"m":"in","fog":1}),(3.4,"i","i6_buried",{"m":"in","fog":1})],
"i7":[(0,"i","i7_end",{"m":"in","fog":1}),(4.0,"g","end1",{})],
"Z":[(2.3,"g","end2",{})],
}
AFTER=dict(d1=["X1"],f3=["X2","X3"],f11=["X5"],g1=["X7"],f8=["X4"]); BEFORE={}
def build():
    ids=list(V); t=LEAD; L={}; shots=[]
    order=[]
    for k in ids:
        if k[0]=="X": continue
        order+=BEFORE.get(k,[])+[k]+AFTER.get(k,[])
        if k=="a8": order.append("T")
    order.append("Z")
    for n,k in enumerate(order):
        d=TITLE if k=="T" else END if k=="Z" else V[k]["d"]
        L[k]=[t,d]; end=t+d+(0 if k in"TZ" else PAUSE.get(k,GAP)); st=0. if n==0 else t-.10
        for a,(r,kind,id_,o) in enumerate(S[k]): shots.append(dict(line=k,t0=round((st if a==0 and r==0 else t+r)*FPS),kind=kind,id=id_,o=o,L=t))
        t=end
    tot=round(t*FPS)
    for a,b in zip(shots,shots[1:]+[dict(t0=tot)]): a["t1"]=b["t0"]
    return L,shots,tot
def check():
    L,s,tot=build(); seen={}; bad=0; real=0
    for x in s:
        d=(x["t1"]-x["t0"])/FPS; lim=6.05 if x["line"]=="Z" else 5.02
        if d>lim or d<.5: print("DURATA",x["line"],x["id"],round(d,2)); bad+=1
        if x["id"] in seen: print("REPETAT",x["id"]); bad+=1
        seen[x["id"]]=1; real+=d if x["kind"]!="g" else 0
    print("planuri",len(s),"durata",round(tot/FPS,1),"realist %",round(100*real*FPS/tot,1),"probleme",bad); return bad
if __name__=="__main__": check()
