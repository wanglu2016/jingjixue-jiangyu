"""打离线包 download/jingjixue-jiangyu-site.zip。"""
import zipfile,os,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(R+'/download',exist_ok=True);O=R+'/download/jingjixue-jiangyu-site.zip'
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for f in sorted(glob.glob(R+'/*.html')+glob.glob(R+'/assets/**/*',recursive=True)+[R+'/README.md',R+'/LICENSE',R+'/data/cities.csv']):
        if os.path.isfile(f) and 'preview' not in f: z.write(f,'经济学疆域图/'+os.path.relpath(f,R))
    z.writestr('经济学疆域图/使用说明.txt','双击 index.html 就能看，不用联网。\n六个页面在顶上切换。\n')
print(os.path.getsize(O)//1024,'KB')
