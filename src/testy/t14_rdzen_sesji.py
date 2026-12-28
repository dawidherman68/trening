import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'s'
srv=subprocess.Popen(['python3','-m','http.server','8139','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None);pg.on('dialog',lambda d:d.accept())
    pg.clock.install(time=D(2027,1,5,17,0));pg.goto('http://localhost:8139/');pg.wait_for_selector('.hero');pg.clock.run_for(5000);pg.wait_for_timeout(400)
    pg.evaluate("mut(cur).stan='Dobry dzień';save();render()");pg.wait_for_timeout(200);pg.screenshot(path=O+'20.png',full_page=True)
    print(pg.inner_text('h1'),'| zaznaczone',pg.locator('.ex.wz').count(),'| przycisk końca (0):',pg.locator('text=Kończę, dzień zaliczony').count())
    pg.evaluate("()=>{const x=subM(cur);x.sets={};view(cur).ex.forEach(e=>{if(S.plan.rdzen[session(cur)].includes(e.name))x.sets[e.nr]=9});save();render()}");print('po rdzeniu (1):',pg.locator('text=Kończę, dzień zaliczony').count(),pg.locator('h2:has-text("Plan sesji") + p').inner_text())
    pg.click('text=Kończę, dzień zaliczony');print('formularz:',pg.locator('[data-a=savef]').count());pg.evaluate("shX()")
    pg.evaluate("openPL(view(cur).ex.findIndex(e=>e.name.startsWith('Limit')))");pg.wait_for_timeout(200);pg.screenshot(path=O+'21.png');print(pg.inner_text('.dose'),'|',pg.locator('.dose + p').inner_text())
    print('Boli palec, zaznaczone:',pg.evaluate("rdzen('2027-01-05',calc(session('2027-01-05'),1,'Boli palec',{})).map(e=>e.name)"))
    pg.evaluate("()=>{closePL();S.days['2027-01-16']={koniec:{palec:0,energia:4,rpe:8,min:90,at:1,cw:[{n:'Palce z pinem',z:'',s:false,p:'3 × 5 na rękę',t:3,d:3,v:'L 34 / P 36 kg',cz:'ok'}]}};cur='2027-02-27';render();openPL(1)}");pg.wait_for_timeout(200);pg.screenshot(path=O+'22.png');print(pg.inner_text('#pl h1'),'|',pg.locator('#pl .tip').all_inner_texts())
    pg.evaluate("delete S.days['2027-01-16'];vPL()");print(pg.locator('#pl .tip').all_inner_texts())
    pg.evaluate("closePL();cur='2027-01-07';render();openPL(2)");pg.wait_for_timeout(200);pg.screenshot(path=O+'23.png')
    print('stary plan bez rdzenia:',pg.evaluate("(()=>{closePL();const r=S.plan.rdzen;delete S.plan.rdzen;render();const n=document.querySelectorAll('.ex.wz').length;S.plan.rdzen=r;return n})()"),'błędy',err)
finally:srv.kill()
