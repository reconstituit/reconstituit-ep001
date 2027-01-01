"""python ep002s/qedit_v.py <out>:<prompt.txt>:<img> … : Qwen-Image-Edit-2511 vertical 768x1360, 2 variante"""
import os,sys
from gradio_client import Client,handle_file
from PIL import Image
os.makedirs("out",exist_ok=True); q=Client("Qwen/Qwen-Image-Edit-2511",token=os.environ["HF_TOKEN"])
for j in sys.argv[1:]:
    n,p,i=j.split(":")
    for v,sd in(("a",21),("b",77)):
        try:
            g,*_=q.predict(images=[{"image":handle_file(i),"caption":None}],prompt=open(p).read(),seed=sd,randomize_seed=False,true_guidance_scale=4.0,num_inference_steps=28,height=1360,width=768,rewrite_prompt=False,api_name="/infer")
            m=g[0].get("image") if isinstance(g[0],dict) else g[0]; Image.open(m["path"] if isinstance(m,dict) else m).convert("RGB").save(f"out/{n}_{v}.jpg",quality=95); print(n,v,flush=True)
        except Exception as e: print("ERR",str(e)[:300],flush=True); break
