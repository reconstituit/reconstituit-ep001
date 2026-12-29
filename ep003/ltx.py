"""python ep002/ltx.py id:sec … : clipuri LTX-2.5 (1472x832, 24 fps) din imaginile Cuba; oprește la cotă epuizată"""
import os,sys,time,shutil,subprocess,urllib.request; sys.path.insert(0,"ep003")
from gradio_client import Client,handle_file
from PIL import Image
from clips import C,TAIL
os.makedirs("out",exist_ok=True); c=None
def ia(u,f):
    for a in range(8):
        try: return urllib.request.urlretrieve(u,f)
        except Exception as e: print("descarc iar",e,flush=True); time.sleep(10*(a+1))
    raise SystemExit("nu pot descărca "+u)
for q in sys.argv[1:]:
    k,s=q.split(":"); f=f"/tmp/{k}.jpg"; ia(f"https://raw.githubusercontent.com/reconstituit/reconstituit-ep003/renders/img/{k}.jpg",f)
    im=Image.open(f).convert("RGB"); w,h=im.size; nh=round(w*832/1472); im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh)) if nh<=h else im.crop(((w-round(h*1472/832))//2,0,(w+round(h*1472/832))//2,h)); im.resize((1472,832),Image.LANCZOS).save(f"/tmp/{k}.png")
    for a in range(3):
        t=time.time()
        try:
            c=c or Client("Lightricks/LTX-2.5",token=os.environ["HF_TOKEN"])
            r=c.predict(prompt=C[k]+TAIL,image_path=handle_file(f"/tmp/{k}.png"),height=832,width=1472,duration_s=float(s),seed=4200+(77 if k in("e_window","e_fighters") else 0)+sum(map(ord,k)),decoder="conv",auto_len=False,randomize_seed=False,do_enhance=False,api_name="/run")
            v=r[0]; v=v.get("video",v.get("path")) if isinstance(v,dict) else v; v=v["path"] if isinstance(v,dict) else v; shutil.copy(v,f"out/{k}.mp4"); print(k,s,round(time.time()-t,1),r[2:],flush=True); break
        except Exception as e:
            m=str(e); print(k,"ERR",m[:400],flush=True)
            if "quota" in m.lower(): sys.exit(0)
            time.sleep(20)
