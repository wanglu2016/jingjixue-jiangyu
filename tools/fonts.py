"""按用字裁剪字体。用法：python3 tools/fonts.py <放字体的目录>
目录里要有 ZCOOLXiaoWei-Regular.ttf、BodoniModa.ttf（可变字体）、NotoSansSC-{Regular,Medium,Bold}.otf。"""
import sys,os,glob,subprocess
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=R+'/assets/fonts';S=sys.argv[1];os.makedirs(F,exist_ok=True)
rd=lambda fs:''.join(open(f,encoding='utf8').read() for f in fs)
code=rd(glob.glob(R+'/*.html')+glob.glob(R+'/assets/*.js'));base=''.join(map(chr,range(32,127)))+'，。、；：？！“”‘’（）《》〈〉「」—…·－＋×％№→←↑↓'
zi=''.join(sorted(set(code+base)-set('\n\r\t')));open('/tmp/zi.txt','w',encoding='utf8').write(zi)
b='/tmp/bodoni.ttf';f=TTFont(S+'/BodoniModa.ttf');instantiateVariableFont(f,{'opsz':28,'wght':800}).save(b);open('/tmp/wei.txt','w',encoding='utf8').write(''.join(c for c in zi if c not in '，。、；：？！“”‘’（）《》〈〉「」…·—'));open('/tmp/num.txt','w').write('0123456789.,-–+%№ ')
for src,n,t in[(S+'/ZCOOLXiaoWei-Regular.ttf','wei','/tmp/wei.txt'),(b,'num','/tmp/num.txt')]+[(S+f'/NotoSansSC-{a}.otf',n,'/tmp/zi.txt') for a,n in(('Regular','sans-400'),('Medium','sans-500'),('Bold','sans-700'))]:
    subprocess.run(['pyftsubset',src,'--text-file='+t,'--flavor=woff2','--layout-features=kern,palt,locl,liga,lnum','--output-file='+F+'/'+n+'.woff2'],check=True);print(n,os.path.getsize(F+'/'+n+'.woff2')//1024,'KB')
have=set(TTFont(S+'/ZCOOLXiaoWei-Regular.ttf').getBestCmap());print('标题字体里没有的字：',''.join(c for c in zi if ord(c)>0x2e80 and ord(c) not in have))
open(F+'/fonts.css','w').write(''.join('@font-face{font-family:"%s";font-weight:%s;font-display:swap;src:url(%s.woff2) format("woff2")}\n'%x for x in[('Wei',400,'wei'),('Num','400 800','num'),('Noto Sans SC',400,'sans-400'),('Noto Sans SC',500,'sans-500'),('Noto Sans SC',700,'sans-700')]))
