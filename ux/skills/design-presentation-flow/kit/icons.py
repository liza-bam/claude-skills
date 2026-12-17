# python3 kit/icons.py <project folder> <diagram-maker folder>: puts the icons chosen in the panel into <project>/pics.
# project.json: "icons": the set (default, simple, red-blue, textured-print), "pics": {the name used in content.mjs: the icon's name in that set}
import json,os,subprocess,sys,tempfile
from PIL import Image
P,D=sys.argv[1:3];m=json.load(open(P+'/project.json'));S=m['icons'];os.makedirs(P+'/pics',exist_ok=True)
for name,icon in m['pics'].items():
    with tempfile.TemporaryDirectory() as t:
        r=subprocess.run([sys.executable,D+'/icons.py',S,icon,'--out',t,'--color',m.get('primary','#1f2d38')],capture_output=True,text=True)
        if r.returncode:print(r.stderr.strip());continue
        f=os.path.join(t,os.listdir(t)[0]);o=f'{P}/pics/{name}.webp'
        if f.endswith('.svg'):
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                b=p.chromium.launch();g=b.new_page(viewport={'width':256,'height':256});g.set_content('<body style="margin:0">'+open(f).read().replace('width="96" height="96"','width="256" height="256"'));g.screenshot(path=t+'/i.png',omit_background=True);b.close()
            f=t+'/i.png'
        Image.open(f).convert('RGBA').save(o,quality=92)
K=os.path.dirname(os.path.abspath(__file__))+'/pics/';c=open(P+'/content.mjs').read()
left=[f[:-5] for f in sorted(os.listdir(K)) if f"'{f[:-5]}'" in c and not os.path.exists(f'{P}/pics/{f}')]
if left:print('STILL IN THE KIT\'S OWN STYLE, add them to pics:',', '.join(left))
print('icons:',', '.join(sorted(os.listdir(P+'/pics'))))
