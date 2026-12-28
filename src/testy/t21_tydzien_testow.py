import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8146','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Europe/Warsaw',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    pg.clock.install(time=datetime.datetime(2026,12,30,17));pg.goto('http://localhost:8146/');pg.wait_for_selector('.hero')
    print(pg.evaluate("['2026-12-29','2026-12-30','2027-01-02','2027-01-03'].map(d=>session(d)+' ~'+Math.round(planMin(d))+' '+warnings(d).join('|'))"))
    print(pg.evaluate("(()=>{const e=view(cur).ex.find(e=>/Abra/.test(e.name)),c=exTimer(e),f=phases(c);return [e.dose,f.filter(x=>x.k==='work').length,f[1].l,total(c),pola(e)]})()"))
    print(pg.evaluate("(()=>{mut(cur).stan='Boli palec';const e=view(cur).ex.find(e=>/Abra/.test(e.name));return e.skip})()"))
    pg.evaluate("delete S.days[cur];render()");pg.screenshot(path=TMP+'w1.png',full_page=True)
    pg.evaluate("mut(cur).start=Date.now()-6e5;openPL(1)");pg.wait_for_timeout(300);pg.screenshot(path=TMP+'w2.png');print('błędy',err)
finally:srv.kill()
