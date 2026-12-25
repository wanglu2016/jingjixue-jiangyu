"""因果网：把论文里“甲 → 乙”的断言归到 data/bianliang.txt 的变量上。写 data/yinguo.json。
断言取九次抽取里出现 4 次以上的（与原论文的基准一致）；一篇论文对同一对变量只算一次。"""
import json,os,re,pandas as pd,numpy as np
from collections import defaultdict,Counter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=pd.read_pickle(R+'/work/papers.pkl');E=pd.read_pickle(R+'/work/edges.pkl');E=E[E.edge_overlap>=4]
V=[];G=[]
for l in open(R+'/data/bianliang.txt'):
    l=l.strip()
    if l[0]=='#':G.append(l[1:]);continue
    n,q=l.split('|',1);V.append((n,len(G)-1,re.compile(q)))
ph=pd.unique(pd.concat([E.cause,E.effect]).astype(str).str.lower());M={}
for p in ph: M[p]=[i for i,v in enumerate(V) if v[2].search(p)]
MT={'did':'双重差分','event study':'双重差分','iv':'工具变量','rct':'随机实验','rdd':'断点回归','synthetic controls':'合成控制','structural estimation':'结构估计','theoretical/non-empirical':'理论推导','simulation':'理论推导'}
pair=defaultdict(dict);hit=0;vp=defaultdict(set)
for pid,c,f,ov,cm,me in zip(E.paper_id,E.cause.astype(str).str.lower(),E.effect.astype(str).str.lower(),E.edge_overlap,E.is_method_causal_inference,E.causal_inference_method):
    A,B=M[c],M[f]
    for a in A: vp[a].add(pid)
    for b in B: vp[b].add(pid)
    if A and B: hit+=1
    for a in A:
        for b in B:
            if a==b: continue
            o=pair[(a,b)].get(pid);k=(int(cm==1),ov)
            if o is None or k>o[0]: pair[(a,b)][pid]=(k,c,f,MT.get(me,'其他'))
yr=P.year.to_dict();ci=P.cites.to_dict();ti=P.title.to_dict()
out=[]
for (a,b),d in pair.items():
    if len(d)<4: continue
    L=sorted(d.items(),key=lambda t:-(ci[t[0]]+1)*(2.5 if t[1][0][0] else 1))[:7]
    h=[0]*9
    for p in d: h[min(8,(yr[p]-1980)//5)]+=1
    out.append([a,b,len(d),sum(v[0][0] for v in d.values()),h,Counter(v[3] for v in d.values() if v[0][0]).most_common(3),[[p,yr[p],ti[p],v[1],v[2],v[3],v[0][0]] for p,v in L]])
out.sort(key=lambda t:-t[2])
print(len(V),'变量',len(E),'断言，两头都认得',hit,round(hit/len(E),3),'；有四篇以上论文的因果对',len(out),'论文',len({p for d in pair.values() for p in d}))
json.dump(dict(G=G,V=[[v[0],v[1],len(vp[i])] for i,v in enumerate(V)],E=out),open(R+'/data/yinguo.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    for t in out[:60]: print(V[t[0]][0],'→',V[t[1]][0],t[2],t[3],end=' ¦ ')
    un=Counter(p for p in list(E.cause.astype(str).str.lower())+list(E.effect.astype(str).str.lower()) if not M[p]);print('\n漏掉的',un.most_common(60))
