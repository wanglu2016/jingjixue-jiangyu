"""专家投票：读 corybrunson/econpanel 的 igm.rda，配上 data/gongshi.txt 的中文，写 data/gongshi.json。
用法：python3 tools/gongshi.py <econpanel 仓库目录>（要 pyreadr）"""
import sys,os,json,pyreadr
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));d=pyreadr.read_r(sys.argv[1]+'/data/igm.rda')['igm']
G=list(d.groupby(['date','id','question','statement'],sort=True));V=['Strongly Agree','Agree','Uncertain','Disagree','Strongly Disagree'];out=[]
allv=[]
for (dt,a,q,s),x in G: v=x.vote.value_counts();allv.append([int(v.get(k,0)) for k in V])
NM=dict(l.rstrip('\n').split(' ',1) for l in open(R+'/data/gongshi-ming.txt'))
for l in open(R+'/data/gongshi.txt'):
    i,t,zh=l.rstrip('\n').split('|');(dt,a,q,s),x=G[int(i)]
    out.append(dict(t=t,n=NM[i],q=zh,v=allv[int(i)],d=str(dt),e=' '.join(s.split()),i=int(i)))
json.dump(dict(Q=out,n=len(G),panel=int(d.panelist.nunique())),open(R+'/data/gongshi.json','w'),ensure_ascii=False,separators=(',',':'))
def ag(v): n=sum(v)-v[2];return max(v[0]+v[1],v[3]+v[4])/n
def of(v): n=sum(v);return max(v[0]+v[1],v[3]+v[4])/n
print(len(out),'题；全部',len(G),'题；表态的人里九成以上站一边的',sum(ag(v)>=.9 for v in allv),'；占全体投票八成以上同向',sum(of(v)>=.8 for v in allv),'；没有一方过半',sum(of(v)<.5 for v in allv))
print('平均“不确定”',sum(v[2]/sum(v) for v in allv)/len(allv))
