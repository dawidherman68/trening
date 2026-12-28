import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8149','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    ok=lambda n,w:print('OK ' if w else 'ŹLE',n)
    pg.clock.install(time=datetime.datetime(2026,12,28,20));pg.goto('http://localhost:8149/');pg.wait_for_selector('.hero');pg.wait_for_timeout(700);pg.clock.run_for(5000);E=pg.evaluate
    E("d=>{S.days=d;save();render()}",STARY_WPIS);przed=E("[JSON.stringify(S),localStorage.getItem(KEY)]")
    pg.click('nav [data-v=prog]');pg.click('[data-a=seg][data-v=test]')
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':844})
      for s in('forma','slabe','baldy','sezon'):
        pg.click(f'[data-a=seg][data-k=demo][data-v={s}]');pg.wait_for_timeout(150);pg.screenshot(path=TMP+f'demo_{s}.png',full_page=True)
        ok(f'{vp} {s} mieści się',not E('document.documentElement.scrollWidth>innerWidth'))
        ok(f'{s}: tylko oglądanie',set(E("[...document.querySelectorAll('#app [data-a]')].map(x=>x.dataset.a)"))<={'seg','wyk','rob','rd','sez','pods'})
        for a in('wyk','rob','rd','sez'):
          for k in range(min(4,pg.locator(f'#app [data-a={a}]').count())):E("([a,k])=>{const x=document.querySelectorAll(`#app [data-a=${a}]`)[k];x&&!x.disabled&&x.dispatchEvent(new MouseEvent('click',{bubbles:true}))}",[a,k])
    pg.click('[data-a=seg][data-k=demo][data-v=forma]');pg.click('[data-a=pods]')
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':844})
      for k in range(pg.locator('[data-a=podz]').count()):pg.locator('[data-a=podz]').nth(k).click();ok(f'podsumowanie {k} mieści się',not E("$('#sheet').scrollWidth>$('#sheet').clientWidth"))
    ok('kopia do analizy z dema',E("wDemo(podsText).includes('WYNIKI')"));pg.click('[data-a=shx]')
    ok('wpisy i pamięć bez zmian',E("[JSON.stringify(S),localStorage.getItem(KEY)]")==przed);ok('data wróciła',E('today()')=='2026-12-28');ok('kopia bez dema',E("!kopiaTxt().includes('Bald demo')"))
    w=E('''()=>{const st=S;S=demoS;DZIS=DEMO_DZIS;try{const f=(n,ix)=>[werdykt(n,seria(n,ix).te)[0],seria(n,ix).te.length];return{waga:f('Test: waga i rozkrok',0),rozkrok:f('Test: waga i rozkrok',1),przyblok:f('Test: przyblok'),deload:seria('Martwy ciąg').all.some(q=>q.d)&&!seria('Martwy ciąg').te.some(q=>q.d)}}finally{S=st;DZIS=null}}''')
    ok(f'retest w deloadzie się liczy {w}',w['waga']==['up',2] and w['rozkrok']==['up',2] and w['przyblok']==['up',2]);ok('zwykły deload dalej pominięty',w['deload'])
    r=E('''()=>{const st=S,c=v=>({koniec:{palec:0,energia:3,at:1,cw:[{n:'Test: waga i rozkrok',z:'',s:false,p:'max',t:1,d:1,v,cz:''}]}});S={...S,days:{'2026-12-28':c('10 s, 150 cm'),'2027-02-27':c('15 s, 140 cm')}};try{return[seria('Test: waga i rozkrok',1).te.map(q=>q.y),werdykt('Test: waga i rozkrok',seria('Test: waga i rozkrok',1).te)[0]]}finally{S=st}}''')
    ok(f'dłuższa waga to nie postęp w biodrach {r}',r==[[150,140],'tr']);print('błędy',err)
finally:srv.kill()
