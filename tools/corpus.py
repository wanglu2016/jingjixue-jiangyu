"""读 Garg、Fetzer《Causal Claims in Economics》的公开数据：合并 NBER、CEPR 的同名论文，写 work/papers.pkl、work/edges.pkl。
用法：python3 tools/corpus.py <CausalClaimsInEconomics 仓库目录>"""
import sys,glob,os,pandas as pd
src=sys.argv[1]+'/analysis_data/core/';R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(R+'/work',exist_ok=True)
m=pd.read_parquet(src+'paper_level/stage1_paper_metadata.parquet')
x=m.paper_id.str.extract(r'^(.*)_(nber|cepr)$');m['pid']=x[0].where(x[1]!='nber','w'+x[0]);m=m.drop_duplicates('pid').set_index('pid')
e=pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(src+'graph_aggregated/*.parquet'))]);n0=e.paper_id.nunique()
p=e.groupby('paper_id').agg(title=('title','first'),year=('year','first'));p=p[(p.year>=1980)&(p.year<=2023)];p['year']=p.year.astype(int)
p=p.join(m[['authors','jel_codes','keywords']]);p['key']=p.title.fillna('').str.lower().str.replace(r'[^a-z0-9]+','',regex=True)
p=p[p.key.str.len()>3].sort_values('year');p['main']=p.groupby('key').year.transform(lambda s:s.index[0])
e=e[e.paper_id.isin(p.index)];keep=set(p.main);p=p[p.index.isin(keep)]
e=e[e.paper_id.isin(keep)&(e.edge_overlap>=2)][['paper_id','year','edge_overlap','cause','effect','is_method_causal_inference','causal_inference_method','jel_cause','jel_effect']]
c=pd.read_csv(src+'paper_level/paper_level_cites.csv').set_index('paper_id').coalesced_cites;p['cites']=c.reindex(p.index).fillna(0)
t=e.groupby('paper_id').agg(c=('cause',lambda s:' ; '.join(map(str,s))),f=('effect',lambda s:' ; '.join(map(str,s))))
p['text']=(p.title.fillna('')+' ; '+(t.c+' ; '+t.f).reindex(p.index).fillna('')).str.lower().str.replace('–','-').str.replace('’',"'")
p.drop(columns=['key','main']).to_pickle(R+'/work/papers.pkl');e.to_pickle(R+'/work/edges.pkl')
print('原有',n0,'篇，合并同名、限 1980–2023 后',len(p),'篇，断言',len(e),'条（九次抽取里出现两次以上）')
