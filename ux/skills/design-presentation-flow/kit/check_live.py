# python3 kit/check_live.py <out folder> <node_modules with react and react-dom 18.3.1> <project folder>
# Runs <project>/taps.py (tap, has, see, next, switch, pg), then opens every screen from the map and tries every window size. Pictures: live-NN.png
import subprocess,sys,time,os
from playwright.sync_api import sync_playwright
O=os.path.abspath(sys.argv[1]);N=sys.argv[2];P=sys.argv[3]
srv=subprocess.Popen([sys.executable,'-m','http.server','8124','-d',O+'/live'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1440,'height':860})
    pg.on('pageerror',lambda e:print('ERROR',str(e)[:300]));pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:200]))
    for m in('react','react-dom'):pg.route(f'**/{m}.production.min.js',(lambda m:lambda r:r.fulfill(path=f'{N}/{m}/umd/{m}.production.min.js',content_type='text/javascript'))(m))
    pg.goto('http://127.0.0.1:8124/');pg.wait_for_timeout(900);n=[0]
    def see(t):
        n[0]+=1;o=pg.evaluate("[...document.querySelectorAll('.scr')].filter(s=>s.scrollHeight>s.clientHeight+1).map(s=>s.innerText.slice(0,30)+' '+s.scrollHeight)")
        pg.screenshot(path=f'{O}/live-{n[0]:02d}.png');print(f'{n[0]:02d}',t,'|',pg.inner_text('#step'),'| TOO TALL '+str(o) if o else '')
    def tap(t,w=500):pg.locator('#phone').get_by_text(t,exact=True).last.click(timeout=4000);pg.wait_for_timeout(w)
    def has(t,ms=9000):pg.locator('#phone').get_by_text(t).first.wait_for(timeout=ms);pg.wait_for_timeout(300)
    def next(w=1200):pg.click('#next');pg.wait_for_timeout(w)
    def switch(t):pg.locator('.bar').get_by_text(t,exact=True).click()
    exec(open(P+'/taps.py').read())
    everything=lambda:pg.get_by_role('button',name='All screens').click()
    everything();pg.wait_for_timeout(900);see('map of all the screens')
    for s in pg.evaluate("[...document.querySelectorAll('.node')].map(n=>n.dataset.n)"):
        everything();pg.wait_for_timeout(100);pg.click(f'.node[data-n={s}]');pg.wait_for_timeout(150);assert pg.locator(f'.node.on[data-n={s}]').count(),s
    print('every screen opens from the map')
    for w,h in((1920,1080),(1100,760),(960,1300),(800,1050),(390,800)):
        pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(300);see(f'{w} wide');x=pg.evaluate('document.documentElement.scrollWidth-innerWidth');x>0 and print('TOO WIDE by',x)
    b.close()
finally:srv.terminate()
