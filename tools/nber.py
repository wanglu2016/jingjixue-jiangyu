"""在 GitHub Actions 里跑：取 NBER 工作论文的公开元数据（题目、摘要、日期、作者），只留下统计结果，不留摘要。
写 data/nber.json：每年论文数、每只“股票”和每个思想逐年被多少篇提到、最近被提到的几篇的题目。"""
import json,os,re,bisect,urllib.request,datetime
from collections import Counter,defaultdict
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def get(n):
    for u in('https://data.nber.org/nber_paper_chapter_metadata/tsv/','https://www.nber.org/wp_metadata/tsv/'):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u+n,headers={'User-Agent':'Mozilla/5.0 (jingjixue-jiangyu)'}),timeout=120).read();print(n,u,len(b));return b.decode('utf8','replace')
        except Exception as e: print(n,u,repr(e)[:160])
    return ''
def tab(n):
    o={};t=get(n).split('\n');print('  ',t[0][:200],'|',t[1][:200] if len(t)>1 else '')
    for l in t[1:]:
        a=l.split('\t')
        if len(a)>1: o.setdefault(a[0],[]).append(a[1:])
    return o
ref=tab('ref.tsv');dt=tab('date.tsv');ab=tab('abs.tsv');ti=tab('title.tsv') 
D={}
for p,v in (dt or ref).items():
    if not re.match(r'^w\d+$',p): continue
    s=' '.join(' '.join(x) for x in v);m=re.search(r'\b(19[6-9]\d|20[0-3]\d)-\d\d',s)
    if m: D[p]=int(m.group(1))
T={}
for p in D:
    t=(ti.get(p) or [['']])[0][0] or (' '.join(ref[p][0][1:2]) if p in ref else '');T[p]=t.strip().strip('"')
A={p:' '.join(ab[p][0]) for p in D if p in ab}
print('论文',len(D),'有题目',sum(map(bool,T.values())),'有摘要',len(A),sorted(Counter(D.values()).items())[-5:])
Y=list(range(1980,max(D.values())+1));P=[p for p in D if D[p]>=1980 and T[p]]
X={p:(T[p]+' ; '+A.get(p,'')).lower().replace('–','-').replace('’',"'") for p in P};N=Counter(D[p] for p in P);NA=Counter(D[p] for p in P if p in A)
# 全部文字接成一条长串，逐词查找再对回论文，比逐篇跑正则快得多
B='\n'.join(X[p] for p in P);O=[];n=0
for p in P: O.append(n);n+=len(X[p])+1
TB='\n'.join(T[p].lower() for p in P);TO=[];n=0
for p in P: TO.append(n);n+=len(T[p].lower())+1
AZ=set('abcdefghijklmnopqrstuvwxyz0123456789')
def find(ws,B,O):
    h=set()
    for w in ws:
        i=B.find(w)
        while i>=0:
            j=i+len(w)
            if (i==0 or B[i-1] not in AZ) and (j>=len(B) or B[j] not in AZ): h.add(bisect.bisect_right(O,i)-1)
            i=B.find(w,j)
    return h
def count(ws):
    h=find(ws,B,O);k=Counter(D[P[i]] for i in h);tt=sorted((P[i] for i in find(ws,TB,TO)),key=lambda p:-int(p[1:])) or sorted((P[i] for i in h),key=lambda p:-int(p[1:]))
    return dict(k=[k.get(y,0) for y in Y],top=[[p,T[p],D[p]] for p in tt[:3]])
G=[];
for l in open(R+'/data/gupiao.txt'):
    l=l.strip()
    if l and l[0]!='#': n,q=l.split('|');G.append([n,count(q.split('/'))])
I={}
for f in sorted(os.listdir(R+'/data/cities')):
    for l in open(R+'/data/cities/'+f):
        a=l.rstrip('\n').split('|')
        if len(a)==11 and a[10]: I[a[0]]=count([w.strip() for w in a[10].split('/')])
# 作者人数与题目里的国家
au=tab('auths.tsv') or {};na=defaultdict(list)
for p in P:
    if p in au: na[D[p]].append(len([x for x in re.split(r',| and |;',' '.join(au[p][0])) if x.strip()]))
json.dump(dict(time=str(datetime.date.today()),Y=Y,N=[N[y] for y in Y],NA=[NA[y] for y in Y],last=max(P,key=lambda p:int(p[1:])),G=G,I=I,au={y:[len(v),sum(v),sum(x==1 for x in v),sum(x>=4 for x in v)] for y,v in na.items()}),open(R+'/data/nber.json','w'),ensure_ascii=False,separators=(',',':'))
