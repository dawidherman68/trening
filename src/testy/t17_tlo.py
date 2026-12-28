import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8142','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',reduced_motion='reduce',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    pg.clock.install(time=datetime.datetime(2026,12,28,17));pg.goto('http://localhost:8142/');pg.wait_for_selector('.tlo img');pg.wait_for_timeout(700);pg.clock.run_for(5000);w=[]
    V=[('dzis',''),('plan','tydz'),('plan','kal'),('plan','sezon'),('timer',''),('prog','forma'),('prog','baldy'),('cele','cele'),('cele','slabe')]
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':844})
      for k,(t,s) in enumerate(V):
        pg.evaluate("([t,s])=>{tab=t;if(s)seg[t]=s;render()}",[t,s]);n=pg.locator('.tlo img').count()
        if n!=(t=='dzis') or pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append((vp,t,s,n))
        if vp==390:pg.wait_for_timeout(120);pg.screenshot(path=TMP+f's{50+k}.png')
    print('ŹLE' if w else 'OK ',w)
    pg.evaluate("foto=null;tab='plan';seg.plan='tydz';render()");print('bez zdjęcia:',pg.locator('.tlo').count(),pg.locator('.hero image').count(),'błędy',err)
finally:srv.kill()
