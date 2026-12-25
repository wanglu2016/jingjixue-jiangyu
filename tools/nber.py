"""在 GitHub Actions 里跑：取 NBER 工作论文的公开元数据（题目、摘要、日期、作者），只留下统计结果，不留摘要。
写 data/nber.json：每年论文数、每只“股票”和每个思想逐年被多少篇提到、最近被提到的几篇的题目。"""
import json,os,re,io,csv,urllib.request,datetime,sys
from collections import Counter,defaultdict
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def get(n):
    for u in('https://data.nber.org/nber_paper_chapter_metadata/tsv/','https://data.nber.org/wp_metadata/tsv/','https://www2.nber.org/wp_metadata/tsv/'):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u+n,headers={'User-Agent':'Mozilla/5.0 (jingjixue-jiangyu)'}),timeout=180).read();print(n,u,len(b));return b.decode('utf8','replace')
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
    s=' '.join(' '.join(x) for x in v);m=re.search(r'(19[6-9]\d|20[0-3]\d)',s)
    if m: D[p]=int(m.group(1))
T={}
for p in D:
    t=(ti.get(p) or [['']])[0][0] or (' '.join(ref[p][0][1:2]) if p in ref else '');T[p]=t.strip().strip('"')
A={p:' '.join(ab[p][0]) for p in D if p in ab}
print('论文',len(D),'有题目',sum(map(bool,T.values())),'有摘要',len(A),sorted(Counter(D.values()).items())[-5:])
Y=list(range(1980,max(D.values())+1));P=[p for p in D if D[p]>=1980 and T[p]]
X={p:(T[p]+' ; '+A.get(p,'')).lower().replace('–','-').replace('’',"'") for p in P};N=Counter(D[p] for p in P);NA=Counter(D[p] for p in P if p in A)
rx=lambda ws:re.compile(r'(?<![a-z0-9])(?:'+'|'.join(re.escape(w) for w in ws)+r')(?![a-z0-9])')
def count(ws):
    r=rx(ws);h=[p for p in P if r.search(X[p])];k=Counter(D[p] for p in h);tt=[p for p in h if r.search(T[p].lower())] or h
    tt.sort(key=lambda p:-int(p[1:]));return dict(k=[k.get(y,0) for y in Y],top=[[p,T[p],D[p]] for p in tt[:3]])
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
