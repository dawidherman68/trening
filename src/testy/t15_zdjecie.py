import subprocess,time,datetime,os
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'s';IMG=R+'img/moc.webp';open(TMP+'zly.jpg','w').write('nie obraz')
srv=subprocess.Popen(['python3','-m','http.server','8140','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None);req=[];pg.on('request',lambda r:req.append((r.method,r.url[:60])))
    u='http://localhost:8140/';pg.clock.install(time=D(2027,1,5,17,0));pg.goto(u);pg.wait_for_selector('.hero');pg.wait_for_timeout(4000);pg.clock.run_for(5000)
    def daj(f,btn):
      if btn=='.cam':pg.click('.cam');btn='[data-a=foton]'
      with pg.expect_file_chooser() as c:pg.click(btn)
      c.value.set_files(f);pg.wait_for_timeout(1800);pg.evaluate("foto&&!foto.start&&shOn?0:shOn&&shX()")
    pg.screenshot(path=O+'30.png');daj(TMP+'zly.jpg','.cam');print('zły plik:',pg.inner_text('#toast'),pg.evaluate('foto'))
    pg.evaluate("S.days['2026-12-28']={koniec:{palec:0,energia:4,at:1,cw:[]}};save()");n=len(req);daj(IMG,'.cam');print('żądania po dodaniu zdjęcia:',[r for r in req[n:] if not r[1].startswith('data:')])
    pg.clock.run_for(5000);pg.screenshot(path=O+'31.png');print('rozmiar KB',pg.evaluate('Math.round(foto.src.length/1024)'),pg.evaluate("(async()=>{const i=new Image;i.src=foto.src;await i.decode();return [i.width,i.height]})()"))
    pg.evaluate("()=>{const f=$('#fy');f.value=12;f.dispatchEvent(new Event('input',{bubbles:true}))}");pg.clock.run_for(500);pg.wait_for_timeout(300);pg.click('#sheet .main');pg.wait_for_timeout(200);pg.screenshot(path=O+'32.png')
    pg.reload();pg.wait_for_function('foto&&!foto.start');print('po ponownym otwarciu: kadr',pg.evaluate('foto.y'),'| wpisy',pg.evaluate("!!S.days['2026-12-28'].koniec"),'| localStorage KB',pg.evaluate("Math.round(JSON.stringify(localStorage).length/1024)"),'| zdjęcie w localStorage:',pg.evaluate("JSON.stringify(localStorage).includes('data:image')"))
    pg.evaluate("S.days[today()]={koniec:{palec:0,energia:4,rpe:8,min:90,at:1,sesja:session(today()),cw:[{n:'a',s:false,d:1,t:1}]}};cur=today();fin()");pg.wait_for_timeout(200);pg.screenshot(path=O+'33.png');pg.evaluate("$('#fin').hidden=true;delete S.days[today()];cur='2027-01-28';render()");pg.wait_for_timeout(200);pg.screenshot(path=O+'34.png')
    pg.evaluate("cur=today();render()");pg.click('.cam');pg.click('[data-a=fotox]');pg.wait_for_timeout(300);print('głaz:',pg.locator('.tlo .foto').count());pg.reload();pg.wait_for_selector('.hero');pg.wait_for_timeout(500);print('po usunięciu:',pg.evaluate('foto'))
    pg.evaluate("()=>{indexedDB.open=()=>{throw new Error('x')}}");daj(IMG,'.cam');print('brak bazy:',pg.inner_text('#toast'),pg.evaluate('foto'))
    pg.set_viewport_size({'width':320,'height':700});print('wylewa 320:',pg.evaluate('document.documentElement.scrollWidth>innerWidth'),'błędy',err)
finally:srv.kill()
