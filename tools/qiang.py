"""城墙一页的数据：假设、靠假设站着的定理、拆墙以后长出来的思想。写 assets/d-qiang.js。"""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=json.load(open(R+'/data/cities.json'));ix={c['id']:c for c in D['cities']}
rd=lambda f:[l.rstrip('\n').split('|') for l in open(R+'/data/'+f) if l.strip()]
T=[[a,b,c] for a,b,c in rd('dingli.txt')];ti=[t[0] for t in T];W=[]
for i,n,d,y,new,th in rd('qiang.txt'):
    W.append([i,n,d,int(y),[[x,ix[x]['n'],ix[x]['y'],ix[x]['w'],ix[x]['d']] for x in new.split(',')],[ti.index(x) for x in th.split(',')]])
used={x for w in W for x in w[5]};assert len(used)==len(T),[t[1] for i,t in enumerate(T) if i not in used]
s='window.Z='+json.dumps(dict(T=T,W=W),ensure_ascii=False,separators=(',',':'))+';';open(R+'/assets/d-qiang.js','w').write(s);print(len(W),'堵墙',len(T),'条定理',len({x[0] for w in W for x in w[4]}),'个新思想')
