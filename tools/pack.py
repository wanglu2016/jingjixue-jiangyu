"""把 data/ 里的结果打成网页用的 assets/d-*.js。"""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=lambda f:json.load(open(R+'/data/'+f))
rd=lambda f:[l.rstrip('\n').split('|') for l in open(R+'/data/'+f) if l.strip()]
def W(n,v,o): s=f'window.{v}='+json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';';open(R+'/assets/'+n,'w').write(s);print(n,len(s.encode())//1024,'KB')
D=L('cities.json');ix={c['id']:i for i,c in enumerate(D['cities'])};B=L('nber.json')
T=[]
for n,q,l in rd('lunzhan.txt'):
    I=[ix[x] for x in l.split(',')];I.sort(key=lambda i:D['cities'][i]['y']);T.append([n,q,I])
W('d-jiangyu.js','D',dict(N=[[n['id'],n['n'],n['q'],n['h']] for n in D['nations']],S=D['schools'],F=D['foreign'],
  C=[[c['id'],c['n'],c['y'],c['w'],c['t'],c['k'],c['c'],c['a'],c['b'],''.join(c['im']),''.join(c['ex']),c['d'],c['nb'],c['f']] for c in D['cities']],
  O=D['nobel'],E=[[int(a),int(b),t,d] for a,b,t,d in rd('shidai.txt')],T=T,H={c['id']:[[w.strip() for w in c['q'].split('/')],B['I'][c['id']]['k']] for c in D['cities'] if c['q'] and c['id'] in B['I'] and sum(B['I'][c['id']]['k'])>=25},HN=B['N']))
sec=[];S=[];K=dict(B['G'])
for l in open(R+'/data/gupiao.txt'):
    l=l.strip()
    if l[0]=='#': sec.append(l[1:])
    else: n,q=l.split('|');S.append([n,len(sec)-1,q.split('/'),K[n]['k'],K[n]['top']])
W('d-hangqing.js','G',dict(N=B['N'],sec=sec,S=S,time=B['time'],last=B['last']))
Y=L('yinguo.json');pi={};PL=[]
def pid(p):
    if p[0] not in pi: pi[p[0]]=len(PL);PL.append([p[0],p[1],p[2][:1].upper()+p[2][1:]])
    return pi[p[0]]
MT=['其他','双重差分','工具变量','随机实验','断点回归','合成控制','结构估计','理论推导']
W('d-yinguo.js','Y',dict(G=Y['G'],V=Y['V'],M=MT,E=[[a,b,n,c,h,[[MT.index(x),k] for x,k in m],[[pid(p),p[3],p[4],MT.index(p[5]),p[6]] for p in L_]] for a,b,n,c,h,m,L_ in Y['E']],P=PL))
W('d-gongshi.js','Q',L('gongshi.json'))
if os.path.exists(R+'/data/dutu.json'): W('d-dutu.js','U',L('dutu.json'))
