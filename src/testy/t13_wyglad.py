import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'s'
srv=subprocess.Popen(['python3','-m','http.server','8138','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    pg.clock.install(time=D(2027,1,16,9,0));pg.goto('http://localhost:8138/');pg.wait_for_selector('.hero');pg.clock.run_for(5000);pg.wait_for_timeout(500)
    sh=lambda n,f=False:(pg.wait_for_timeout(150),pg.screenshot(path=f'{O}{n}.png',full_page=f))
    sh(1);pg.click('nav [data-v=plan]');pg.click('[data-a=seg][data-v=mob]');pg.click('.rano summary');pg.wait_for_timeout(100);sh(2,True);pg.click('[data-a=mob][data-v=rano]');print('rano:',pg.inner_text('.rano summary').replace('\n',' '),pg.evaluate('rec(today()).rano'));pg.clock.run_for(5000);pg.click('[data-a=seg][data-v=tydz]');pg.click('nav [data-v=dzis]')
    pg.evaluate("openPL(2)");sh(3);print(pg.inner_text('#pl h1'),pg.locator('.sd').nth(2).inner_text());pg.evaluate("closePL();S.days['2027-01-12']={koniec:{palec:0,energia:4,rpe:8,min:100,at:1,cw:[]}};save()")
    pg.click('nav [data-v=plan]');sh(4,True);pg.click('[data-v=kal]');sh(5,True);pg.click('[data-a=seg][data-v=sezon]');sh(6,True)
    pg.click('nav [data-v=cele]');sh(7);pg.evaluate("cur='2027-02-16';tab='dzis';render()");sh(8);pg.evaluate("cur='2027-03-20';render()");sh(9);pg.evaluate("cur='2027-03-02';render()");sh(10);pg.evaluate("cur='2027-04-24';render()");sh(11)
    pg.clock.set_fixed_time(D(2027,3,3,9,0));pg.evaluate("sez=null;tab='plan';seg.plan='sezon';render()");sh(12)
    pg.evaluate("S.days[today()]={koniec:{palec:0,energia:4,rpe:8,min:100,at:1,sesja:'x',cw:[{n:'a',s:false,d:1,t:1}]}};cur=today();fin()");sh(13);pg.evaluate("$('#fin').hidden=true;tab='timer';render()");sh(14)
    print('błędy',err)
finally:srv.kill()
