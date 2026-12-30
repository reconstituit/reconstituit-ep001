"""Miniaturi ep. 001: fochistul strigă (cerute de proprietar, 30 dec 2026). Chip inventat."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
go("fochist_1_deget.jpg",low(base("src/f4_deget_a.jpg",0,0,1,.68,1.2),400,.6),[("NU EU!",1250,640,300,RD,"r")])
go("fochist_2_brat.jpg",low(base("src/f1_brat_b.jpg",0,0,.9,.68,1.2),400,.6),[("NU EU!",1250,660,270,RD,"r")])
go("fochist_3_politie.jpg",low(base("src/f3_politie_a.jpg",.3,.1,.9,.72,1.2),400,.6),[("NU EU!",1250,660,270,RD,"r")])
