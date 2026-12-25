"""“读图”用到的数。写 data/dutu.json。
用法：python3 tools/dutu.py <CausalClaimsInEconomics 仓库目录>；先跑过 corpus.py、yinguo.py、gongshi.py、parse.py 和 nber.py"""
import sys,json,os,re,pandas as pd,numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=lambda f:json.load(open(R+'/data/'+f));P=pd.read_pickle(R+'/work/papers.pkl');E=pd.read_pickle(R+'/work/edges.pkl');E=E[E.edge_overlap>=4];U={}
B=L('nber.json');G=dict(B['G']);N=B['N'];r=lambda n:[round(1000*k/m,2) for k,m in zip(G[n]['k'],N)];r3=lambda n:[round(1000*sum(G[n]['k'][max(0,i-2):i+1])/sum(N[max(0,i-2):i+1]),2) for i in range(len(N))]
U['hq']={n:r3(n) for n in('货币供应量','工会','汇率','人工智能','性别','中国')};U['ev']={n:r(n) for n in('金融危机','疫情','关税')};U['raw']={n:r(n) for n in('人工智能','关税','货币供应量','工会','汇率','性别')};U['Y1']=B['Y'][-1];U['n']=sum(N);U['last']=B['time']
# 方法
g=E.groupby('paper_id').causal_inference_method.agg(set);y=P.year.reindex(g.index);w=y.between(1980,2023);T=lambda S:[[int(a),round(100*float(v),1)] for a,v in g.apply(lambda s:bool(s&S))[w].groupby((y[w]//2*2)).mean().items()]
U['fa']={'理论推导':T({'theoretical/non-empirical'}),'双重差分与事件研究':T({'did','event study'}),'工具变量':T({'iv'}),'随机实验':T({'rct'})}
n=P.authors.fillna('').str.split(';').apply(lambda a:len([x for x in a if x.strip()]));m=n>0;U['du']=[[int(a),round(100*float(v),1)] for a,v in (n[m]==1).groupby(P.year[m]//2*2).mean().items()]
# 因果对
Y=L('yinguo.json');V=[v[0] for v in Y['V']];D={(a,b):(k,c) for a,b,k,c,*_ in Y['E']};A=sorted([[V[a],V[b],k,c,round(100*c/k)] for (a,b),(k,c) in D.items() if k>=40],key=lambda t:t[4]);U['ying']=A[::-1][:10];U['ruan']=A[:10];U['np']=len(D)
S=sorted([[V[a],V[b],D[(a,b)][0],D[(b,a)][0]] for a,b in D if a<b and(b,a)in D],key=lambda t:-min(t[2],t[3]));U['hu']=S[:9];U['nhu']=len(S)
mac=[x for x in A if {x[0],x[1]}&{'通货膨胀','利率','汇率','产出','货币政策','经济增长'}];mic=[x for x in A if {x[0],x[1]}&{'健康','教育','死亡率','医疗保险','学习成绩','移民','童年环境'}];U['mac']=round(100*sum(x[3] for x in mac)/sum(x[2] for x in mac),1);U['mic']=round(100*sum(x[3] for x in mic)/sum(x[2] for x in mic),1)
# 检验值；正好等于整数的（多半是四舍五入造成的）去掉
b=pd.read_csv(sys.argv[1]+'/analysis_data/core/benchmarks/brodeur_primary.csv',low_memory=False);z=b.zstat.abs();ok=z.notna()&((z-z.round()).abs()>1e-6);U['zn']=int(ok.sum());U['za']=int(b.title.nunique());U['z']=[int(((z>=t/10)&(z<t/10+.1)&ok).sum()) for t in range(0,50)]
# 每种方法自己的分布，每 0.25 一格，占该方法 0–5 之间的比例
U['zh']={}
for m in('RCT','DID','IV','RDD'):
    k=(b.method==m)&ok&(z<5);U['zh'][m]=[round(100*float(((z>=i/4)&(z<(i+1)/4)&k).sum()/k.sum()),2) for i in range(20)]
# 题目里的国家
C=[('美国',r'united states|u\.s\.|\bus\b(?= (?:data|states|evidence|economy|labor|firms|tax|monetary|trade|manufactur))|\busa\b|america(?!s)(?!n? (?:latin))',3.35),('英国',r'united kingdom|\bu\.?k\.?\b|britain|british|england',.68),('中国',r'\bchina|\bchinese',14.1),('印度',r'\bindia\b|\bindian (?!reserv)',14.2),('德国',r'german',.83),('日本',r'japan',1.24),('瑞典',r'swed(?:en|ish)',.105),('丹麦',r'denmark|danish',.059),('以色列',r'israel',.097),('肯尼亚',r'kenya',.55),('印度尼西亚',r'indonesia',2.8),('巴基斯坦',r'pakistan',2.4),('尼日利亚',r'nigeria',2.2),('孟加拉国',r'bangladesh',1.71),('埃塞俄比亚',r'ethiopia',1.26),('刚果（金）',r'\bcongo\b',1.02),('巴西',r'brazil',2.1),('墨西哥',r'mexic',1.28)]
t=P.title.str.lower();U['gj']=[[k,int(t.str.contains(v,regex=True).sum()),p] for k,v,p in C]
# 专家
Q=L('gongshi.json');U['qn']=Q['n']
J=L('cities.json')['cities'];NN=[x['n'] for x in L('cities.json')['nations']];ex=[0]*len(NN);im=[0]*len(NN)
for i,c in enumerate(J):
    for x in c['a']+c['b']:
        if J[x]['c']!=c['c']: ex[J[x]['c']]+=1;im[c['c']]+=1
U['mao']=sorted([[NN[i],ex[i],im[i]] for i in range(len(NN))],key=lambda t:t[2]-t[1])
json.dump(U,open(R+'/data/dutu.json','w'),ensure_ascii=False,separators=(',',':'))
print({k:(v if len(str(v))<700 else str(v)[:700]) for k,v in U.items()})
