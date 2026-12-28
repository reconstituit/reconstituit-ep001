"""python ep002/gen.py <part> <of> : Z-Image pentru episodul 2 (cheia HF e în acest repo). O singură trecere; sare ce există deja pe renders."""
import os,sys,time,subprocess; sys.path.insert(0,"ep002")
import images as M
from gradio_client import Client
from PIL import Image
p,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs("out",exist_ok=True)
subprocess.run("git fetch -q --depth 1 origin renders && git worktree add -f /tmp/rr FETCH_HEAD",shell=True,check=True)
J=[k for k in M.I if k not in M.GPT and not os.path.exists(f"/tmp/rr/ep002_img/{k}.jpg")][p::n]
c=Client("Tongyi-MAI/Z-Image-Turbo",token=os.environ["HF_TOKEN"])
for k in J:
    for a in range(3):
        t=time.time()
        try:
            g,*_=c.predict(prompt=M.full(k),resolution="2048x1152 ( 16:9 )",seed=7300+sum(map(ord,k)),steps=8,shift=3.0,random_seed=False,gallery_images=[],api_name="/generate")
            im=g[0].get("image") if isinstance(g[0],dict) else g[0]; src=im["path"] if isinstance(im,dict) else im
            Image.open(src).convert("RGB").save(f"out/{k}.jpg",quality=94); print(k,round(time.time()-t,1),flush=True); break
        except Exception as e:
            print(k,"ERR",str(e)[:250],flush=True)
            if "quota" in str(e).lower(): sys.exit(0)
            time.sleep(20)
