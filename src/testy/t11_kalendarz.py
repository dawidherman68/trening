import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'k'
srv=subprocess.Popen(['python3','-m','http.server','8135','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    pg.clock.install(time=D(2027,1,14,12,0));pg.goto('http://localhost:8135/');pg.wait_for_selector('.hero');pg.wait_for_timeout(4000)
    pg.evaluate("""()=>{S.days={'2027-01-05':{koniec:{palec:0,energia:4,rpe:8,min:100,at:1,cw:[]}},'2027-01-07':{brak:'czas'}};save()}""")
    pg.click('nav [data-v=plan]');pg.click('[data-a=seg][data-v=kal]');pg.wait_for_timeout(200);pg.clock.run_for(5000);pg.screenshot(path=O+'1.png',full_page=True)
    ms=[]
    pg.evaluate("kalM='2026-12';kalD='';render()")
    while True:
      ms.append((pg.inner_text('.kalh h2'),pg.locator('.kd').count(),pg.locator('.kd svg').count(),pg.locator('.tw svg').count()))
      n=pg.locator('.kalh button').last
      if n.is_disabled():break
      n.click()
    print(ms)
    pg.evaluate("kalM='2027-02';render()");pg.click('.kd[data-v="2027-02-25"]');pg.screenshot(path=O+'2.png',full_page=True);print(pg.inner_text('.cgj')[:150].replace('\n',' | '))
    pg.click('.ci [data-a=day]');print('otwiera:',pg.evaluate("tab+' '+cur"));pg.click('nav [data-v=plan]');pg.click('[data-v=sezon]');pg.wait_for_timeout(200);pg.screenshot(path=O+'3.png',full_page=True)
    print('stary plan bez opisów:',pg.evaluate("(()=>{const o=S.plan.opisy;delete S.plan.opisy;seg.plan='kal';kalD='2027-02-25';kalM='2027-02';render();S.plan.opisy=o;return document.querySelectorAll('.cgj dt').length})()"))
    t='';w=[]
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':700})
      for a,s in(('dzis',''),('plan','tydz'),('plan','kal'),('plan','sezon')):
        pg.evaluate("([t,s])=>{tab=t;if(s)seg[t]=s;render()}",[a,s]);t+=pg.inner_text('main')
        if pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append((vp,a,s))
    pg.set_viewport_size({'width':320,'height':700});pg.evaluate("seg.plan='kal';render()");pg.screenshot(path=O+'4.png',full_page=True)
    import re;print('godziny w tekście:',re.findall(r'.{15}\d h\b',t),'wylewa',w,'błędy',err)
finally:srv.kill()
