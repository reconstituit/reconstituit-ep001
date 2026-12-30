"""python ep002s/zimg2.py seturi/<set>.json [id…]: Z-Image, câte 2 variante pe imagine; set {"stil":…,"img":{id:[prompt,"16:9"|"9:16"]}}"""
import os,sys,time,json
from gradio_client import Client
from PIL import Image
D=json.load(open(sys.argv[1])); RZ={"16:9":"2048x1152 ( 16:9 )","9:16":"1152x2048 ( 9:16 )"}; os.makedirs("out",exist_ok=True); c=Client("Tongyi-MAI/Z-Image-Turbo",token=os.environ["HF_TOKEN"])
for k in sys.argv[2:] or D["img"]:
    p,r=D["img"][k]
    for q,sd in(("a",4101),("b",7733))[:D.get("variante",2)]:
        for a in range(3):
            try:
                g,*_=c.predict(prompt=p+" "+D["stil"],resolution=RZ[r],seed=sd+sum(map(ord,k)),steps=8,shift=3.0,random_seed=False,gallery_images=[],api_name="/generate")
                im=g[0].get("image") if isinstance(g[0],dict) else g[0]; Image.open(im["path"] if isinstance(im,dict) else im).convert("RGB").save(f"out/{k}_{q}.jpg",quality=94); print(k,q,flush=True); break
            except Exception as e: print(k,"ERR",str(e)[:300],flush=True); sys.exit(0) if "quota" in str(e).lower() else time.sleep(12)
