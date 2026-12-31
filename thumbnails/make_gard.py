"""Miniaturi ep. 001 despre gard (proprietarul, 31 dec 2026, 20:47). Fochistul a fost achitat: nu i se pune în gură ordinul de a tăia gardul."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
f=lambda:low(base("src/f1_brat_b.jpg",0,0,.9,.68,1.2),340,.7); WH=I
go("gard_1_fochist.jpg",f(),[("NU L-AM",1250,400,176,WH,"r"),("TĂIAT EU!",1250,628,186,RD,"r")])
go("gard_2_taie_l.jpg",shade(base("src/a4_cut.jpg",.2,1,.93,.62),500,130,900,260,.6),[("TAIE-L!",50,262,268,RD,"l")])
go("gard_3_nevinovat.jpg",f(),[("NEVINOVAT!",1250,610,205,RD,"r")])
go("gard_4_taie_l_fochist.jpg",low(base("src/f1_brat_b.jpg",0,0,.9,.68,1.2),400,.6),[("TAIE-L!",1250,660,270,RD,"r")])   # cerut de proprietar, 20:50; de văzut, nepus
go("gard_5_l_a_taiat.jpg",low(base("src/f1_brat_b.jpg",0,0,.9,.68,1.2),400,.6),[("L-A TĂIAT!",1250,606,232,RD,"r")])   # proprietarul, 20:52
