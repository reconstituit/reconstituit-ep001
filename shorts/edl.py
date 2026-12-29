"""Montajele verticale. Segment: (replică, primul cuvânt, ultimul cuvânt [incl.], textul afișat, [planuri]); plan: (id, x 0..1, zoom de start, zoom de final, pondere)"""
SHORT=dict(name="short_jaful",speed=1.10,head=("62 DE ARME","FURATE DIN ARMATĂ"),end=("POVESTEA COMPLETĂ","E PE CANAL"),seg=[
("a3",0,9,"Nu se aude nimic. Nicio alarmă. Niciun foc de armă.",[("c7_hands",.33,1.0,1.10,1.0),("a1_forest",.42,1.0,1.1,1.0),("c9_carry",.50,1.12,1.0,1.1)],{}),
("a4",0,13,"Dar gardul e tăiat. Lacătele au dispărut. Și, odată cu ele, 62 de arme.",[("v:a4_cut",.42,1.0,1.1,1.0),("a4_door",.76,1.0,1.15,1.1,"Lacătele"),("c7_locker",.76,1.15,1.0,1.7,"odată")],{"big":("62","DE ARME","62")}),
("c5",0,17,"La ușa de metal apare prima ciudățenie. Lacătele lipsesc, dar nu se vede nicio urmă de forțare.",[("a2_depot",.68,1.0,1.12,1.2),("c5_hasp",.60,1.12,1.0,1.1),("v:c5_slide",.52,1.0,1.06,1.1)],{}),
("c6",0,8,"Iar sigiliul e întreg. Cineva a tăiat doar sfoara.",[("c6_seal",.50,1.0,1.08,1.0),("c6_seal",.50,1.5,1.7,1.0,"Cineva",.66)],{}),
("c7",8,18,"Dispar 20 de pistoale-mitralieră, 41 de pistoale și o mitralieră.",[("c7_crates",.66,1.0,1.12,1.25),("c8_pistol",.55,1.15,1.0,1.0,"41"),("f10_barrel",.62,1.0,1.15,.75,"o")],{"tally":1}),
("c9",0,13,"Un experiment făcut mai târziu arată că totul putea dura 20, 30 de minute.",[("v:c4_run",.52,1.0,1.08,1.3),("v:a2_walkpost",.50,1.0,1.08,1.0,"putea")],{"big":("20–30","DE MINUTE","20,"),"by":500}),
("a6",0,5,"Trei militari sunt condamnați pentru furt.",[("a6_dock",(.19,.84),1.0,1.0,1.0)],{}),
("a7",0,6,"Doar că armele nu erau la ei.",[("a7_trunk",.70,1.12,1.0,1.0)],{"note":"Militarii: achitați definitiv de furt, 2011"}),
("i6",0,11,"Și, poate, undeva, 11 arme pe care nu le mai caută nimeni.",[("i6_shed",.55,1.0,1.1,1.0),("i6_buried",.78,1.12,1.0,1.1)],{"end":1}),
])
TIKTOK=dict(name="tiktok_cumparatorul",speed=1.08,head=("S-A DAT DREPT","TRAFICANT DE ARME"),end=("EPISODUL COMPLET","PE YOUTUBE: RECONSTITUIT"),seg=[
("a8",4,15,"Un om al poliției a trebuit să pretindă că lucrează pentru teroriști.",[("v:a8_deal",.22,1.05,1.1,1.0),("f5_money",.36,1.0,1.12,1.0,"lucrează")],{}),
("a4",4,13,"Lacătele au dispărut. Și, odată cu ele, 62 de arme.",[("a4_door",.76,1.0,1.15,1.0),("c7_hands",.33,1.12,1.0,1.4)],{"big":("62","DE ARME","62"),"tag":"IANUARIE 2009 · DEPOZIT MILITAR, CIOROGÂRLA"}),
("d7",0,4,"Dar armele nu apar nicăieri.",[("v:d7_dog",.56,1.0,1.1,1.0)],{}),
("f1",6,12,"Polițiștii aud de un grup din Dragomirești.",[("f1_village",.45,1.0,1.12,1.0)],{}),
("f2",0,14,"Unul dintre ei umblă mereu cu un pistol la el. Și are arme de vânzare.",[("f2_seller",.33,1.0,1.1,1.3),("f2_seller",.31,1.75,1.9,1.0)],{}),
("f3",0,12,"Așa că poliția îi trimite un cumpărător. Numele lui de cod: Marian Guță.",[("v:f3_buyer",.44,1.0,1.08,1.1),("f4_car",.30,1.0,1.1,1.0,"Numele")],{"card":1}),
("X2",0,0,"Și unde le duci?",[("f4_car",.62,1.1,1.2,1.0)],{"dlg":1}),
("X3",0,0,"În Spania. Mai mult nu te interesează.",[("v:f4_talk",.29,1.0,1.1,1.0)],{"dlg":1}),
("f4",7,18,"Armele, zice el, merg mai departe, la o organizație teroristă din Spania.",[("v:f3_buyer",.44,1.3,1.4,1.0),("f8_sacks",.50,1.0,1.12,1.2,"merg")],{}),
("f6",10,21,"Vânzătorul îi arată un sac de rafie, lăsat pe margine, și pleacă.",[("f6_sack",.45,1.0,1.12,1.2),("v:f6_leave",.55,1.0,1.06,1.1)],{}),
("f7",0,10,"În sac sunt arme. Seriile de pe ele au fost șlefuite.",[("f7_open",.50,1.0,1.12,.85),("f7_serial",.50,1.12,1.0,1.1)],{}),
("X4",0,0,"Nu interveniți. Repet: nu interveniți.",[("v:f9_van",.63,1.0,1.1,1.0)],{"dlg":1}),
("f9",11,18,"Un singur gest greșit, și totul se termină.",[("f9_lens",.47,1.0,1.14,1.0)],{}),
("f10",0,12,"Pe 3 decembrie, dintr-un sac iese țeava unei arme mari. E mitraliera.",[("f10_barrel",.36,1.0,1.1,1.0),("f10_barrel",.60,1.12,1.4,1.3,"iese",.68)],{}),
("f11",0,4,"Și Marian Guță o refuză.",[("v:f11_refuse",.40,1.0,1.06,1.0)],{}),
("X5",0,0,"Asta nu. N-am cui s-o dau.",[("v:f11_refuse",.40,1.35,1.45,1.0)],{"dlg":1,"cont":1}),
("f12",10,15,"Un traficant adevărat nu cumpără orice.",[("f12_eyes",.48,1.0,1.12,1.0)],{}),
("f13",0,6,"În aceeași seară, pleacă cu 13 arme.",[("f13_sacks",.52,1.0,1.12,1.0)],{"big":("13","ARME","13"),"by":480}),
("g1",0,3,"27 decembrie. 6 dimineața.",[("v:g1_vans",.55,1.0,1.1,1.0)],{}),
("X7",0,0,"Poliția! Deschideți!",[("g1_breach",.66,1.0,1.12,1.0)],{"dlg":1}),
("i2",2,14,"Din documentele pe care le-am găsit, numărăm 51 recuperate. Din 62.",[("h3_attic",.55,1.0,1.1,1.2),("c8_mags",.45,1.1,1.0,1.0)],{"big":("51 / 62","RECUPERATE","51")}),
("i6",0,11,"Și, poate, undeva, 11 arme pe care nu le mai caută nimeni.",[("i6_shed",.55,1.0,1.1,1.0),("i6_buried",.78,1.12,1.0,1.1)],{"end":1}),
])
# „Fochistul”: varianta fără nicio armă în imagine, voce sau text (TikTok a respins „cumpărătorul”, 29 dec 2026). Clipuri native verticale: <assets>/sclips
FOCHIST=dict(name="fochistul",speed=1.08,head=("10 LUNI ÎNCHIS","PENTRU UN FURT NEFĂCUT"),end=("EPISODUL COMPLET","PE YOUTUBE: RECONSTITUIT"),seg=[
("k1",0,99,"A stat zece luni închis pentru un furt pe care nu-l făcuse. Iar urma hoților era deja la dosar.",[("n:k_cell",.5,1.0,1.10,1.0),("n:k_cell",.5,1.45,1.6,1.0,"pentru",2.0),("n:k_lab",.5,1.0,1.1,1.0,"Iar")],{}),
("k2",0,99,"Era fochistul unei unități militare. Omul de la cazane. Într-o noapte de ianuarie, cineva golește depozitul.",[("n:k_fire",.5,1.0,1.08,1.0),("n:k_fire",.5,1.4,1.55,1.0,"Omul",1.8),("n:k_depot",.5,1.0,1.12,1.0,"Într-o")],{"tag":"IANUARIE 2009 · CIOROGÂRLA"}),
("e1",0,13,"Procurorii cred că numai cineva familiarizat cu locul putea să umble așa la sigiliu.",[("n:k_seal",.5,1.0,1.12,1.0),("n:k_seal",.5,1.5,1.65,1.0,"putea",2.2)],{}),
("e6",9,20,"Întreba mereu ce mănâncă copiii lui. Răspunsul era același: margarină pe pâine.",[("n:k_phone",.5,1.0,1.1,1.0),("n:k_bread",.5,1.0,1.1,1.0,"Răspunsul")],{"note":"Așa a povestit el, ani mai târziu, la televizor."}),
("k3",0,99,"Aproape un an mai târziu, poliția prinde alți oameni. Iar urmele se potrivesc.",[("n:k_arrest",.5,1.0,1.1,1.0),("n:k_lab",.5,1.4,1.6,1.0,"Iar",1.8)],{}),
("h2",0,15,"Ianuarie 2011. Un tribunal militar îi condamnă pe cei trei pentru furt. 15 ani. 14. 14.",[("n:k_court",.5,1.0,1.06,1.0),("n:k_court",.5,1.3,1.45,1.0,"15",2.6)],{"big":("15 ANI","PENTRU FURT","15")}),
("h4",0,14,"Abia în septembrie, judecătorii militari îi achită definitiv pe cei trei de acuzația de furt.",[("n:k_exit",.5,1.0,1.08,1.0)],{"note":"Au rămas condamnări pentru călcarea consemnului."}),
("i1",0,15,"Fochistul a dat statul în judecată. A cerut 500.000 de euro. A primit zece mii.",[("n:k_cold",.5,1.0,1.08,1.0),("n:k_money",.5,1.0,1.12,1.0,"A")],{"end":1}),
])
ALL=(SHORT,TIKTOK)
IDS=sorted({(p[0],-1 if isinstance(p[1],tuple) else p[1]) for v in ALL for s in v["seg"] for p in s[4] if not p[0].startswith("v:")})
