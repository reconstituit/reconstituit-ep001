"""python ep002s/qedit.py <out> <prompt.txt> <img…>: Qwen-Image-Edit-2511, 2 variante, 1344x768"""
import os,sys
from gradio_client import Client,handle_file
from PIL import Image
n,p,*I=sys.argv[1:]; p=open(p).read(); os.makedirs("out",exist_ok=True); q=Client("Qwen/Qwen-Image-Edit-2511",token=os.environ["HF_TOKEN"])
for v,sd in(("a",21),("b",77)):
    try:
        g,*_=q.predict(images=[{"image":handle_file(x),"caption":None} for x in I],prompt=p,seed=sd,randomize_seed=False,true_guidance_scale=4.0,num_inference_steps=28,height=768,width=1344,rewrite_prompt=False,api_name="/infer")
        m=g[0].get("image") if isinstance(g[0],dict) else g[0]; Image.open(m["path"] if isinstance(m,dict) else m).convert("RGB").save(f"out/{n}_{v}.jpg",quality=95); print(n,v,flush=True)
    except Exception as e: print("ERR",str(e)[:300],flush=True); break
