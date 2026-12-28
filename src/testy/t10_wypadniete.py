import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'x'
srv=subprocess.Popen(['python3','-m','http.server','8134','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',permissions=['clipboard-read','clipboard-write'],reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    Q='text=Czemu wypadło?'
    def at(*a):pg.clock.set_fixed_time(D(*a,12,0));pg.goto('http://localhost:8134/');pg.wait_for_selector('.hero');pg.wait_for_timeout(300)
    pg.clock.install(time=D(2026,12,28,12,0));at(2026,12,28);print('28.12 nie pyta o święta (0):',pg.locator(Q).count())
    at(2026,12,29);print('29.12 pyta o test 1 (1):',pg.locator(Q).count(),pg.locator('.ci p').first.inner_text());pg.screenshot(path=O+'1.png')
    pg.click('[data-a=brak][data-k=czas]');print('po kliknięciu (0):',pg.locator(Q).count(),pg.inner_text('#toast'))
    at(2027,1,11);pg.evaluate("S.days={};save();render()");print('11.01 pyta o najnowszy:',pg.locator('.ci p').first.inner_text())
    pg.evaluate("S.days['2027-01-05']={brak:'czas'};S.days['2027-01-07']={brak:'czas'};save();tab='plan';weekAt='2027-01-04';render();shPrzeg('2027-01-04')");pg.screenshot(path=O+'2.png');print('w przeglądzie pytań (2):',pg.locator('#sheet').locator(Q).count())
    pg.click('#sheet [data-a=brak][data-k=palec] >> nth=0');print('zostało (1):',pg.locator('#sheet').locator(Q).count());pg.wait_for_timeout(100);pg.screenshot(path=O+'3.png')
    pg.click('[data-a=przegc]');pg.wait_for_timeout(200);t=pg.evaluate('navigator.clipboard.readText()');print(t[t.index('Sesje'):t.index('TRENINGI')]);pg.click('[data-a=shx]');pg.screenshot(path=O+'4.png',full_page=True)
    g=lambda js:pg.evaluate(js)
    print('czas T9+:',g("(()=>{const o=today;return 0})()"),g("(()=>{S.days={};for(const i of['2027-03-02','2027-03-04'])S.days[i]={brak:'czas'};return 1})()"));at(2027,3,8);pg.evaluate("for(const i of['2027-03-02','2027-03-04'])S.days[i]={brak:'czas'}");print(g("sygnaly('2027-03-01').o.map(x=>x[2])"))
    print('zrobiony później nie jest wypadnięty (false):',g("(()=>{S.days['2027-03-02'].koniec={palec:0,energia:3,cw:[],at:1};return wypadl('2027-03-02')})()"),'| wolne (false):',g("wypadl('2027-03-01')"),'| dziś (false):',g("wypadl(today())"))
    print('import: dobry',g("okDays({'2027-01-05':{brak:'czas'}})"),'zły',g("okDays({'2027-01-05':{brak:'<img>'}})"),g("okDays({'2027-01-05':{brak:'constructor'}})"))
    w=[]
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':700})
      for c in("cur='2027-01-07';tab='dzis'","tab='plan';weekAt='2027-01-04'"):
        pg.evaluate("()=>{S.days={};"+c+";render()}")
        if pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append((vp,c))
    print('wylewa',w,'błędy',err)
finally:srv.kill()
