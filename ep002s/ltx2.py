"""python ep002s/ltx2.py seturi/<set>.json [id…] : clipuri LTX-2.5 dintr-un set {"base":url imagini,"size":[w,h],"tail":"…","clips":{id:[prompt,secunde]}} -> out/"""
import os,sys,time,json,shutil,urllib.request
from gradio_client import Client,handle_file
from PIL import Image
D=json.load(open(sys.argv[1])); W,H=D["size"]; ids=sys.argv[2:] or list(D["clips"]); os.makedirs("out",exist_ok=True); c=None; tot=0
for k in ids:
    p,s=D["clips"][k]
    try: urllib.request.urlretrieve(f"{D['base']}/{D.get('src',{}).get(k,k)}.jpg",f"/tmp/{k}.jpg")
    except Exception as e: print(k,"LIPSĂ",e,flush=True); continue
    im=Image.open(f"/tmp/{k}.jpg").convert("RGB"); w,h=im.size; nw=round(h*W/H)
    im=im.crop(((w-nw)//2,0,(w+nw)//2,h)) if nw<=w else im.crop((0,(h-round(w*H/W))//2,w,(h+round(w*H/W))//2)); im.resize((W,H),Image.LANCZOS).save(f"/tmp/{k}.png")
    for a in range(3):
        t=time.time()
        try:
            c=c or Client("Lightricks/LTX-2.5",token=os.environ["HF_TOKEN"])
            r=c.predict(prompt=p+" "+D["tail"],image_path=handle_file(f"/tmp/{k}.png"),height=H,width=W,duration_s=float(s),seed=D.get("seed",5100)+sum(map(ord,k)),decoder="conv",auto_len=False,randomize_seed=False,do_enhance=False,api_name="/run")
            v=r[0]; v=v.get("video",v.get("path")) if isinstance(v,dict) else v; v=v["path"] if isinstance(v,dict) else v; shutil.copy(v,f"out/{k}.mp4"); tot+=time.time()-t; print(k,s,round(time.time()-t,1),"total",round(tot),r[2:],flush=True); break
        except Exception as e:
            print(k,"ERR",str(e)[:300],flush=True)
            if "quota" in str(e).lower(): sys.exit(0)
            time.sleep(20)
