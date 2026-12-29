"""python ep002s/ltx.py id … : clipuri verticale LTX-2.5 (832x1472, 24 fps) din reconstituit-ep002/images/scurt -> out/"""
import os,sys,time,shutil,urllib.request; sys.path.insert(0,"ep002s")
from gradio_client import Client,handle_file
from PIL import Image
from clips import C,T
os.makedirs("out",exist_ok=True); c=None
for k in sys.argv[1:]:
    p,s=C[k]; urllib.request.urlretrieve(f"https://raw.githubusercontent.com/reconstituit/reconstituit-ep00{1 if k[0]==chr(107) else 2}/main/images/scurt/{k}.jpg",f"/tmp/{k}.jpg"); im=Image.open(f"/tmp/{k}.jpg").convert("RGB"); w,h=im.size; nw=round(h*832/1472)
    im=im.crop(((w-nw)//2,0,(w+nw)//2,h)) if nw<=w else im.crop((0,(h-round(w*1472/832))//2,w,(h+round(w*1472/832))//2)); im.resize((832,1472),Image.LANCZOS).save(f"/tmp/{k}.png")
    for a in range(3):
        t=time.time()
        try:
            c=c or Client("Lightricks/LTX-2.5",token=os.environ["HF_TOKEN"])
            r=c.predict(prompt=p+T,image_path=handle_file(f"/tmp/{k}.png"),height=1472,width=832,duration_s=float(s),seed=5100+sum(map(ord,k)),decoder="conv",auto_len=False,randomize_seed=False,do_enhance=False,api_name="/run")
            v=r[0]; v=v.get("video",v.get("path")) if isinstance(v,dict) else v; v=v["path"] if isinstance(v,dict) else v; shutil.copy(v,f"out/{k}.mp4"); print(k,s,round(time.time()-t,1),r[2:],flush=True); break
        except Exception as e:
            print(k,"ERR",str(e)[:400],flush=True)
            if "quota" in str(e).lower(): sys.exit(0)
            time.sleep(20)
