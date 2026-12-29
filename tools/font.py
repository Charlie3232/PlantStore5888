"""重新產生進場畫面的手寫字型（只留用到的字）。
用法：python3 tools/font.py ChenYuluoyan-2.0-Thin.ttf    需要 pip install fonttools brotli"""
import sys,re,io,base64
from fontTools import subset
from fontTools.ttLib import TTFont
s=open('index.html').read();i=s.index('<div id="start">');j=s.index('<script src="catalog.js">')
T=set(re.sub('<[^>]*>','',s[i:j]))|set(''.join(re.findall(r'WASD[^\'`]*',s)))|set(''.join(re.findall(r"show\([^,]+,'([^']+)'\)",s)))|set(''.join(re.findall(r"\$\('go'\)\.textContent='([^']+)'",s)))|set('開門中，。、！？（）…「」')|{chr(c) for c in range(32,127)}
f=TTFont(sys.argv[1]);print('字型沒有的字：',[c for c in T if ord(c)>32 and ord(c) not in f.getBestCmap()])
o=subset.Options();o.hinting=False;o.name_IDs=[0,1,2,3,4,6,13,14];o.notdef_outline=True
z=subset.Subsetter(o);z.populate(unicodes=[ord(c) for c in T]);z.subset(f)
for r in f['name'].names:
    if r.nameID in(1,3,4,6):r.string='YGHand' if r.nameID==6 else 'YG Hand'
f.flavor='woff2';B=io.BytesIO();f.save(B);c=open('cover.js').read()
c,n=re.subn(r'src:url\(data:font/\w+;base64,[^)]*\) format\("\w+"\)',lambda m:'src:url(data:font/woff2;base64,'+base64.b64encode(B.getvalue()).decode()+') format("woff2")',c);assert n==1
open('cover.js','w').write(c);print('完成',len(T),'字',len(B.getvalue())//1024,'KB')
