"""读 data/cities/*.txt，查引用与年份，算每个思想逐年的“存量”与“流量”，写 data/cities.json、data/cities.csv。
存量：直接承它、驳它的后来者各记 1 分，隔一层 ½，再隔一层 ¼，只增不减。
流量：同样的分，但每一分从那位后来者出现起按 30 年衰减（e^-t/30）。久没人理的思想会缩小，重新被人提起又会长大。"""
import glob,json,os,csv,math
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd=lambda f:[l.rstrip('\n').split('|') for l in open(R+'/data/'+f) if l.strip()]
N=rd('nations.txt');S=rd('schools.txt');C=[];ix={}
FOR=dict(数='数学',物='物理',生='生物',心='心理学',统='统计学',计='计算机',法='法学',政='政治学',社='社会学',史='历史学',工='工程',医='医学',哲='哲学',地='地理与气候')
files=sorted(glob.glob(R+'/data/cities/*.txt'));assert len(files)==len(N)
for ni,f in enumerate(files):
    assert f.endswith(N[ni][0]+'.txt'),(f,N[ni][0])
    for l in open(f):
        p=l.rstrip('\n').split('|');assert len(p)==11,l;assert p[0] not in ix,p[0];ix[p[0]]=len(C)
        im,ex=[],[]
        for t in filter(None,p[8].split(',')): (ex if t[0]=='>' else im).append(t.lstrip('>'))
        assert all(t in FOR for t in im+ex),l
        assert p[4] in [s[0] for s in S] and p[5] in '理模律法策争',l
        C.append(dict(id=p[0],n=p[1],y=int(p[2]),w=p[3],t=p[4],k=p[5],c=ni,a=[x for x in p[6].split(',') if x],b=[x for x in p[7].split(',') if x],im=im,ex=ex,d=p[9],q=p[10]))
bad=0
for c in C:
    for f in 'ab':
        for x in c[f]:
            if x not in ix: print('缺',c['id'],x);bad+=1
            elif C[ix[x]]['y']>c['y'] or x==c['id']: print('年份',c['id'],c['y'],x,C[ix[x]]['y']);bad+=1
if bad: raise SystemExit(f'{bad} 处要改')
for c in C: c['a']=[ix[x] for x in c['a']];c['b']=[ix[x] for x in c['b']]
nb={}
for y,w,l in rd('nobel.txt'):
    for x in filter(None,l.split(',')): nb.setdefault(ix[x],[]).append(int(y))
dn=[set() for _ in C]
for i,c in enumerate(C):
    for x in c['a']+c['b']: dn[x].add(i)
for i,c in enumerate(C):
    seen={i};cur={i};R_=[]
    for k in(1,.5,.25):
        nx=(set().union(*[dn[x] for x in cur]) if cur else set())-seen;R_+=[(j,k) for j in nx];seen|=nx;cur=nx
    c['inf']=sorted(R_,key=lambda t:C[t[0]]['y']);c['f']=round(sum(k for _,k in R_),2);c['nb']=nb.get(i,[]);c['dn']=len(dn[i])
json.dump(dict(nations=[dict(id=n[0],n=n[1],q=n[2],h=[float(n[3]),float(n[4])]) for n in N],schools=S,foreign=FOR,cities=C,nobel=[[int(a),b,[ix[x] for x in filter(None,c.split(','))]] for a,b,c in rd('nobel.txt')]),open(R+'/data/cities.json','w'),ensure_ascii=False,separators=(',',':'))
SN={s[0]:s[1] for s in S};K=dict(理='理论',模='模型与定理',律='经验事实',法='方法',策='政策与制度',争='难题与争论')
with open(R+'/data/cities.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow('名称 国 年份 人物或出处 流派 种类 承 驳 从别的学科进口 出口到别的学科 直接后继数 影响分 诺奖年份 说明'.split())
    for c in C: w.writerow([c['n'],N[c['c']][1],c['y'],c['w'],SN[c['t']],K[c['k']],'、'.join(C[x]['n'] for x in c['a']),'、'.join(C[x]['n'] for x in c['b']),'、'.join(FOR[x] for x in c['im']),'、'.join(FOR[x] for x in c['ex']),c['dn'],c['f'],' '.join(map(str,c['nb'])),c['d']])
if __name__=='__main__':
    print(len(C),'城',sum(len(c['a']) for c in C),'承',sum(len(c['b']) for c in C),'驳')
    for c in sorted(C,key=lambda c:-c['f'])[:30]: print(c['n'],c['f'],end=' ¦ ')
    print()
    from collections import Counter
    print(Counter(c['t'] for c in C),Counter(c['k'] for c in C),Counter(x for c in C for x in c['im']),Counter(x for c in C for x in c['ex']))
    print('没有任何连线',[c['n'] for i,c in enumerate(C) if not c['a'] and not c['b'] and not dn[i]])
