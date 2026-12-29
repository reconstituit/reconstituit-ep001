"""python ep002s/zimg.py id … : imagini verticale Z-Image pentru Short-ul „Trenul” -> out/<id>_<a|b>.jpg"""
import os,sys,time
from gradio_client import Client
from PIL import Image
S=" Photorealistic documentary photograph, Romania in summer 2011, 35mm film, natural light, subtle grain, correct human anatomy, no text, no logos."
P=dict(
v_mec="Interior of an old Romanian electric freight locomotive cab at dusk, the train driver seen from behind over his right shoulder, grey hair, faded blue short-sleeved work shirt, his left hand resting on the big round controller wheel, dim analog gauges glowing, through the wide windscreen two straight railway tracks rush toward the horizon under an orange evening sky, overhead wires, tall vertical composition."+S,
v_gend="Seen from inside a dark wooden freight wagon with the sliding door open, two men in plain dark navy uniforms and caps sit on the floor at the open door with their backs to the camera, golden wheat fields and a row of trees outside in evening light, dust in the sunbeams, tall vertical composition."+S,
v_cans="A stout elderly train driver in a faded blue short-sleeved work shirt, seen from behind, carries two heavy old green metal jerrycans, one in each hand, through dry grass from the railway embankment toward an old dark red Romanian estate car parked on a dirt track with its boot open, hot summer afternoon, tall vertical composition."+S,
v_nota="Close view over the shoulder of a man in a plain dark navy uniform and cap, seen from behind, writing with a pencil in a small paper notebook held in his left hand, in the blurred background an old dark red estate car parked on a dirt track beside a freight train, summer afternoon, tall vertical composition."+S,
v_sapca="The rough old hands of a railway worker in a faded blue shirt rest on a worn wooden table and hold a dark blue cap, one hard lamp from above, dark bare interrogation room, empty chair across the table, the face is outside the frame, tall vertical composition."+S,
v_fuga="A railway worker in an orange high visibility vest and dark blue cap, seen from behind, runs along a very long grey covered freight train standing on the track, gravel ballast under his boots, hot summer afternoon, low camera angle, tall vertical composition."+S)
os.makedirs("out",exist_ok=True); c=Client("Tongyi-MAI/Z-Image-Turbo",token=os.environ["HF_TOKEN"])
try: print([p for e in c.view_api(return_format="dict")["named_endpoints"].values() for p in e["parameters"] if "resol" in p["parameter_name"]][:1])
except Exception as e: print(e)
for k in sys.argv[1:]:
    for q,sd in(("a",4101),("b",7733)):
        for a in range(3):
            try:
                t=time.time(); g,*_=c.predict(prompt=P[k],resolution="1152x2048 ( 9:16 )",seed=sd+sum(map(ord,k)),steps=8,shift=3.0,random_seed=False,gallery_images=[],api_name="/generate")
                im=g[0].get("image") if isinstance(g[0],dict) else g[0]; Image.open(im["path"] if isinstance(im,dict) else im).convert("RGB").save(f"out/{k}_{q}.jpg",quality=94); print(k,q,round(time.time()-t,1),flush=True); break
            except Exception as e: print(k,"ERR",str(e)[:300],flush=True); time.sleep(12)
