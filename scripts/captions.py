"""Subtitrare RO din cronologie: textul scris corect, timpii din transcriere."""
import sys,re; sys.path.insert(0,"video"); import tl
L,_,_=tl.build(); D={"X1":"Unde sunt lacătele?","X2":"Și unde le duci?","X3":"În Spania. Mai mult nu te interesează.","X4":"Nu interveniți. Repet: nu interveniți.","X5":"Asta nu. N-am cui s-o dau.","X7":"Poliția! Deschideți!"}
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
out=[];rows=[]
for k in sorted((k for k in L if k in tl.V),key=lambda k:L[k][0]):
    t,d=L[k]; x=D.get(k) or tl.V[k]["t"]; P=[]; cur=""
    for s in re.split(r"(?<=[.!?,:;]) ",x):
        if len(cur)+len(s)>74 or (cur and cur[-1] in ".!?" and len(cur)>28): P.append(cur); cur=s
        else: cur=(cur+" "+s).strip()
    P.append(cur); n=sum(map(len,P)); a=t
    for p in P: b=a+d*len(p)/n; rows.append((a,b,("– " if k in D else "")+p)); a=b
for i,(a,b,p) in enumerate(rows):
    if len(p)>42: w=p.split(); j=min(range(1,len(w)),key=lambda j:abs(len(" ".join(w[:j]))-len(p)/2)); p=" ".join(w[:j])+"\n"+" ".join(w[j:])
    out.append(f"{i+1}\n{f(a)} --> {f(b)}\n{p}\n")
open("episodes/publish/001-captions-ro.srt","w").write("\n".join(out)); print(len(out),max(len(l) for o in out for l in o.split("\n")))
