import subprocess,time,datetime,json
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8143','-d',R],stdout=-3,stderr=-3);time.sleep(1)
def ok(o,a,b):print('OK ' if a==b else 'ŹLE',o,'|',a)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',reduced_motion='reduce',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.clock.install(time=datetime.datetime(2026,12,28,17));pg.goto('http://localhost:8143/');pg.wait_for_selector('.hero');pg.wait_for_timeout(700);pg.click('nav [data-v=cele]')
    L=lambda:pg.evaluate("celeL().map(x=>x.p+':'+x.n)")
    ok('start: 1 główny',[x for x in L() if x[0]=='g'],['g:Ali Baba']);pg.clock.run_for(5000);pg.screenshot(path=TMP+'s60.png',full_page=True)
    pg.evaluate("S.goals.dist={s:'próbuję'};save();render()")
    pg.click('[data-a=celed][data-v=dist]');pg.fill('#g_n','Disturbia <b>x</b>');pg.fill('#g_w','8B/+');pg.click('[data-a=celp][data-v=g]');ok('poziom nie gubi wpisu',pg.input_value('#g_n'),'Disturbia <b>x</b>');pg.wait_for_timeout(100);pg.screenshot(path=TMP+'s61.png');pg.click('[data-a=celsave]')
    ok('nowy główny',[x for x in L() if x[0]=='g'],['g:Disturbia <b>x</b>']);ok('Ali poboczny','p:Ali Baba' in L(),True);ok('status został',pg.evaluate("S.goals.dist.s"),'próbuję');ok('tytuł',pg.inner_text('.hero h1'),'Disturbia <b>x</b> 8B/+');ok('brak wstrzyknięcia',pg.locator('main b:text-is("x")').count(),0)
    ok('tylko zmienione pola',pg.evaluate("Object.keys(S.cele.dist).sort().join()"),'n,p,w')
    pg.click('[data-a=celnew][data-v=k]');pg.click('[data-a=celsave]');ok('pusta nazwa','nazwę' in pg.inner_text('#toast'),True);pg.fill('#g_n','L-sit');pg.fill('#g_t17','30 s');pg.click('[data-a=celsave]');ok('dodany krok','k:L-sit' in L(),True)
    pg.click('[data-a=celed][data-v=iluzja]');pg.click('[data-a=celdel]');ok('usunięty','p:Iluzja' in L(),False)
    pg.reload();pg.wait_for_selector('.hero');ok('po odświeżeniu',('k:L-sit' in L(),'p:Iluzja' in L(),'g:Disturbia <b>x</b>' in L()),(True,False,True))
    k=pg.evaluate("JSON.stringify(okCele(JSON.parse(JSON.stringify(S.cele))))===JSON.stringify(S.cele)");ok('kopia zachowuje',k,True);ok('zła kopia',pg.evaluate("JSON.stringify(okCele({dist:{n:5,p:'x',zz:1},'<b>':{n:'a'},u1:{}}))"),'{"dist":{}}')
    pg.click('nav [data-v=cele]');pg.click('[data-a=celback]');ok('przywrócony','p:Iluzja' in L(),True);print(pg.evaluate("celeTxt().join(' | ')")[:260])
    pg.evaluate("askTxt=1");w=[]
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':844});pg.evaluate("S.cele.u5={n:'Bardzodługanazwacelubezspacjiiiiiiiiiiiiiiiiiiiiii',p:'p',w:'8A+/8B'};render()")
      if pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append(vp)
    ok('nie wylewa',w,[]);print('błędy',err)
finally:srv.kill()
