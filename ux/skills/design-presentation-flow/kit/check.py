# python3 kit/check.py <out folder>: pictures of every board in one sheet (out/sheet.png), and a list of text that doesn't fit.
import re,sys,os,glob
from playwright.sync_api import sync_playwright
from PIL import Image
O=os.path.abspath(sys.argv[1]);K=os.path.dirname(os.path.abspath(__file__))
ff=''.join(f'@font-face{{font-family:"{n}";font-weight:{w};src:url(file://{K}/fonts/{f}-latin-{w}-normal.woff2)}}' for n,f,ws in(("Shantell Sans","shantell-sans",(500,600,700,800)),("Figtree","figtree",(400,500,600,700)),("IBM Plex Sans","ibm-plex-sans",(400,500,600,700)),("Source Serif 4","source-serif-4",(400,500,600,700)),("Space Grotesk","space-grotesk",(500,700))) for w in ws)
JS="""[...document.querySelectorAll('.card,.pick,.tag,.stat,.solid,.ph,.hand,.title,.cap')].filter(e=>!e.classList.contains('like')&&(e.scrollHeight>e.clientHeight+6||e.scrollWidth>e.clientWidth+2)).map(e=>e.className+': '+e.textContent.slice(0,50))"""
OVER="""(()=>{const t=document.querySelector('.title'),l=document.querySelector('.loop');if(!t||!l)return [];const r=document.createRange();r.selectNodeContents(t);return r.getBoundingClientRect().right>l.getBoundingClientRect().left-130?['the title runs into the loop: shorten it']:[]})()"""
pics=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    for f in sorted(glob.glob(O+'/project/*.dc.html')):
        s=open(f).read();n=os.path.basename(f)[:-8];w,h=map(int,re.search(r'"width":(\d+),"height":(\d+)',s).groups())
        t=f'{O}/project/_{n}.html';open(t,'w').write('<!doctype html><meta charset=utf-8><style>'+ff+re.search(r'<style>(.*?)</style>',s,re.S).group(1)+'</style>'+s[s.index('</helmet>')+9:s.index('</x-dc>')])
        pg.set_viewport_size({'width':w,'height':h});pg.goto('file://'+t);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(120)
        bad=pg.evaluate(JS);bad+=pg.evaluate(OVER);print(n,'fits' if not bad else bad);pg.screenshot(path=f'{O}/{n}.png');os.remove(t);pics.append(Image.open(f'{O}/{n}.png').convert('RGB'))
    b.close()
W=900;pics=[i.resize((W,round(i.height*W/i.width))) for i in pics];R=-(-len(pics)//3);H=max(i.height for i in pics)
s=Image.new('RGB',(3*(W+10),R*(H+10)),'#888')
for i,x in enumerate(pics):s.paste(x,((i%3)*(W+10),(i//3)*(H+10)))
s.resize((s.width*2//3,s.height*2//3)).save(O+'/sheet.png')
