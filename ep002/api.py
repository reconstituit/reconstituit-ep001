import os
from gradio_client import Client
c=Client("Lightricks/LTX-2.5",token=os.environ["HF_TOKEN"])
for k,v in c.view_api(return_format="dict")["named_endpoints"].items(): print(k,[(q["parameter_name"],q.get("parameter_default"),str(q.get("python_type"))[:200]) for q in v["parameters"]],[str(r)[:200] for r in v["returns"]],flush=True)
open("out/ok","w").write("1")
