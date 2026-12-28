"""python shorts/assets.py <part> <of>: decupaj vertical al imaginilor, clarificat 4x (Real-ESRGAN x4v3, 60% + 40% Lanczos) -> out/<id>.jpg (raport 3:4, 2400 px înălțime)"""
import sys,os,time,json,urllib.request,cv2,numpy as np,torch,torch.nn as nn; sys.path.insert(0,"shorts"); import edl
R=os.environ.get("SRC","r"); p,n=int(sys.argv[1]),int(sys.argv[2])
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); s.body=nn.ModuleList([nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)])
        for _ in range(nc): s.body.append(nn.Conv2d(nf,nf,3,1,1)); s.body.append(nn.PReLU(nf))
        s.body.append(nn.Conv2d(nf,3*up*up,3,1,1)); s.up=nn.PixelShuffle(up)
    def forward(s,x):
        o=x
        for m in s.body: o=m(o)
        return s.up(o)+nn.functional.interpolate(x,scale_factor=4,mode="nearest")
urllib.request.urlretrieve("https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth","/tmp/m.pth")
net=Net(); net.load_state_dict(torch.load("/tmp/m.pth",map_location="cpu")["params"]); net.eval()
for id_,x in edl.IDS[p::n]:
    t=time.time(); f=next(q for q in (f"images/gpt/{id_}.jpg",f"images/gpt/{id_}.png",f"{R}/img/{id_}.jpg") if os.path.exists(q)); im=cv2.imread(f); h,w=im.shape[:2]; cw=w if x<0 else int(h*.75); x0=min(max(0,int(x*w-cw/2)),w-cw); im=im[:,x0:x0+cw]
    H,W=im.shape[:2]; T,M=288,12; pad=np.pad(im[...,::-1],((M,M),(M,M),(0,0)),"reflect"); o=np.zeros((H*4,W*4,3),np.uint8)
    for y in range(0,H,T):
        for q in range(0,W,T):
            hh,ww=min(T,H-y),min(T,W-q); a=torch.from_numpy(pad[y:y+hh+2*M,q:q+ww+2*M].copy()).permute(2,0,1)[None].float()/255
            with torch.inference_mode(): b=net(a)
            o[y*4:(y+hh)*4,q*4:(q+ww)*4]=(b[0].clamp(0,1).permute(1,2,0).numpy()*255).round().astype(np.uint8)[M*4:(M+hh)*4,M*4:(M+ww)*4]
    S=(round(2400*W/H),2400); a=cv2.resize(o[...,::-1],S,interpolation=cv2.INTER_AREA); b=cv2.resize(im,S,interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(f"out/{id_}_{int(x*100)}.jpg",cv2.addWeighted(a,.6,b,.4,0),[1,94]); json.dump(dict(x0=x0,cw=cw,w=w),open(f"out/{id_}_{int(x*100)}.json","w")); print(id_,f,round(time.time()-t),flush=True)
