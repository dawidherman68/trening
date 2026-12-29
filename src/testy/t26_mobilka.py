import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime
srv=subprocess.Popen(['python3','-m','http.server','8151','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    ok=lambda n,w:print('OK ' if w else 'ŹLE',n);E=pg.evaluate
    def dzien(d):pg.clock.set_system_time(d);E("()=>{cur=today();tab='plan';seg.plan='mob';render()}")
    pg.clock.install(time=D(2027,1,13,19));pg.goto('http://localhost:8151/');pg.wait_for_selector('.hero');pg.clock.run_for(5000);pg.wait_for_timeout(300)
    ok('na starcie nie ma mobilki',pg.locator('.rano').count()==0)
    pg.click('nav [data-v=plan]');pg.click('[data-a=seg][data-v=mob]')
    # wpis sprzed zmiany zostaje i dalej się liczy
    E("()=>{S.days['2027-01-11']={rano:1};save();render()}");ok('stary wpis liczy się w tygodniu','1 z 5' in pg.inner_text('.rano[data-k=rano] summary'))
    ok('trzy karty',pg.locator('.rano').count()==3)
    ok('środa: dziś B','dziś' in pg.inner_text('.wb summary') and 'dziś' not in pg.inner_text('.wa summary'))
    dzien(D(2027,1,17,19));ok('niedziela: dziś A','dziś' in pg.inner_text('.wa summary') and 'w planie' in pg.inner_text('.wb summary'))
    dzien(D(2026,12,30,19));ok('30.12 biodra są w planie','w planie' in pg.inner_text('.wb summary'))
    dzien(D(2027,1,13,19))
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':844})
      ok(f'{vp} zakładki w pasku',E("()=>{const t=document.querySelector('#app .tabs'),b=t.lastElementChild;return b.getBoundingClientRect().right<=t.getBoundingClientRect().right+.5}"))
      for k in('rano','wa','wb'):
        pg.click(f'.rano[data-k={k}] summary');pg.wait_for_timeout(100);pg.locator(f'.rano[data-k={k}]').screenshot(path=TMP+f'mob_{k}_{vp}.png')
        pg.screenshot(path=TMP+f'cale_{k}_{vp}.png');ok(f'{vp} {k} mieści się',not E('document.documentElement.scrollWidth>innerWidth'))
        for a in pg.locator(f'.rano[data-k={k}] a').all():ok('link bezpieczny',a.get_attribute('href').startswith(('https://www.youtube.com/watch?v=','https://www.hoopersbeta.com/')) and 'noopener' in a.get_attribute('rel'))
        pg.click(f'.rano[data-k={k}] summary')
    ok('linki: 1, 3, 4',[pg.locator(f'.rano[data-k={k}] a').count() for k in('rano','wa','wb')]==[1,3,4])
    pg.click('.wb summary');pg.click('[data-a=mob][data-v=wb]');ok('B zapisane',E("rec(today()).wb")==1 and 'zrobione' in pg.inner_text('.wb summary') and not E("rec(today()).wa"))
    ok('przegląd dla Claude',"wieczór B 1" in E("przegText(monday(today()))"));ok('kopia da się wczytać',E("okDays(JSON.parse(JSON.stringify(S.days)))"));ok('zła wartość odrzucona',not E("okDays({'2027-01-13':{wb:'<b>'}})"))
    pg.click('.wb summary');pg.click('[data-a=mob][data-v=wb]');ok('cofnięcie',not E("rec(today()).wb"))
    ok('obcy link znika',not E("okLink('javascript:alert(1)')||okLink('https://evil.example/')||okLink('https://www.youtube.com/watch?v=mKUle2yBYq0\"onclick=')"))
    ok('stary plan bez wieczorów działa',E("()=>{const w=S.plan.wieczor;delete S.plan.wieczor;render();const n=document.querySelectorAll('.rano').length;S.plan.wieczor=w;render();return n}")==1)
    pg.click('[data-a=seg][data-v=tydz]');ok('tydzień dalej działa',pg.locator('.rano').count()==0 and pg.locator('#app .day').count()>0);print('błędy',err)
finally:srv.kill()
