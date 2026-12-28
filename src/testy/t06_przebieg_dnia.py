import subprocess,time,datetime,json,sys
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+''
srv=subprocess.Popen(['python3','-m','http.server','8130','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',permissions=['clipboard-read','clipboard-write'],reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None);pg.on('dialog',lambda d:d.accept())
    pg.clock.install(time=D(2027,1,14,17,0));pg.goto('http://localhost:8130/');pg.wait_for_selector('.hero');pg.wait_for_timeout(500)
    def sh(n,full=False):pg.evaluate("$('#toast').hidden=true;try{$('#toast').hidePopover()}catch(e){}");pg.wait_for_timeout(120);pg.screenshot(path=f'{O}u{n}.png',full_page=full)
    sh(1)
    for k,v in(('g',0),('str',1),('je',1),('en',1),('bol',0),('czas',0)):pg.click(f'[data-a=ci][data-k={k}][data-v="{v}"]')
    print('check-in słaby sen:',pg.evaluate('rec(cur).stan'),'|',pg.inner_text('.light h3'));pg.click('details summary');sh(2)
    print('reguły',pg.evaluate("[[2,2,0,0],[1,1,0,0],[0,2,0,0],[0,0,0,0],[2,2,1,1],[2,2,0,1],[0,1,0,1]].map(([sen,en,pal,czas])=>ocena({sen,en,pal,czas}))"))
    pg.click('[data-a=ci0]');print('bez check-inu brak CTA:',pg.locator('.cta').count());pg.evaluate('scrollTo(0,0)');sh(21)
    for k,v in(('g',4),('str',0),('je',2),('en',2),('bol',0),('czas',0)):pg.click(f'[data-a=ci][data-k={k}][data-v="{v}"]')
    pg.click('.cta .main');sh(3);n=pg.evaluate("view(cur).ex.length");print('OK ' if pg.locator('.sx').count()==n else 'ŹLE','cała sesja na jednym ekranie',n)
    nr=lambda q:pg.evaluate("q=>view(cur).ex.findIndex(e=>e.name===q)",q)
    pg.locator('.sx summary').nth(1).click();pg.locator('.sx [data-a=bald]').first.click();pg.fill('#bn','Mistress <b>x</b>');pg.click('[data-k=w][data-v="8A"]');pg.click('[data-k=st][data-v="krawądki"]');pg.click('[data-a=bp][data-v="1"]');sh(5);pg.click('[data-a=bsave]')
    print('OK ' if pg.locator('.sx details[open]').count()==1 else 'ŹLE','opis zostaje otwarty')
    pg.click(f"#sx{nr('Blok i dotknięcie')} [data-a=prz]");print('timer',pg.inner_text('#timer').replace('\n',' '));sh(6);pg.click('#ts')
    w=nr('Wyciskanie żołnierskie');print('OK ' if not pg.is_visible(f'#sx{w} .czs') else 'ŹLE','ocena ukryta bez kg');pg.fill(f'#f{w}_0','22,5');pg.click(f'#sx{w} [data-a=cz][data-v=lekko]');v=pg.evaluate('JSON.stringify(sub(cur).vals)');print('OK ' if '22,5 kg' in v else 'ŹLE','wynik zapis:',v)
    pg.click(f'#sx{w} summary');pg.click(f'#sx{w} [data-a=plalt]');sh(7);pg.click('[data-a=shx]')
    pg.click('#pl .ft .main');print('OK ' if pg.locator('.zrl .on').count()==pg.evaluate("view(cur).ex.filter(e=>!e.skip).length") else 'ŹLE','na starcie zaznaczone wszystko')
    m=pg.evaluate("w=>prog(view(cur).ex[w]).n",w);pg.click(f'.zrl [data-n="{w}"]')
    for _ in range(pg.evaluate("prog(view(cur).ex[0]).n")):pg.click('.zrl [data-n="0"]')
    pg.click('[data-a=savef]');print('brak:',pg.inner_text('#toast'));pg.click('[data-k=rpe][data-v="8"]');pg.click("[data-a=f][data-k=szlo][data-v=\"4\"]");pg.click("[data-a=f][data-k=bol][data-v=\"1\"]");pg.click("[data-a=fg][data-v=palec]");pg.click('[data-k=energia][data-v="4"]');pg.fill('#note','Statyka siadła');sh(8);pg.click('[data-a=savef]');pg.wait_for_timeout(300);sh(9);c=pg.evaluate('rec(cur).koniec.cw');print('OK ' if c[w]['d']==m-1 and c[0]['d']==0 and all(q['d']==q['t'] for i,q in enumerate(c) if i not in(0,w) and not q['s']) and pg.evaluate("!('zr' in rec(cur).koniec)") else 'ŹLE','zapisane dokładnie to, co w podsumowaniu')
    pg.click('#fin [data-a=copy]');pg.wait_for_timeout(200);print(pg.evaluate('navigator.clipboard.readText()'));pg.click('[data-a=finx]')
    # historia do wykresów
    pg.evaluate("""()=>{for(let k=1;k<=9;k++){const i=add(today(),-k*2);S.days[i]={koniec:{rpe:5+k%4,palec:k%3,energia:3,min:70+k*5,at:Date.now()-k*1e6,notatka:'',sesja:'Limit + siłka A',stan:'Dobry dzień',tydz:'T1',cw:[{n:'Palce z pinem',z:'',s:false,p:'3 × 5',t:3,d:3,v:`L ${30-k} / P ${32-k} kg`,cz:'ok'},{n:'Test: waga i rozkrok',z:'',s:false,p:'max',t:1,d:1,v:'Waga s 3 / Rozkrok cm 165',cz:''}]}}};['7B','7C','7C','7C+','8A','8A','8A+'].forEach((w,j)=>S.baldy.push({id:j+1,d:add(today(),-j),n:'Bald '+j,w,r:j%3?'top':'projekt',p:j+1,g:'Kilter',st:[STYL[j%6]],o:''}));save()}""")
    pg.click('nav [data-v=plan]');pg.wait_for_timeout(200);sh(10);pg.click('[data-a=pick0]');pg.click('.day >> nth=5');pg.click('.day >> nth=6');print('zamiana:',pg.evaluate("[session('2027-01-16'),session('2027-01-17')]"),pg.inner_text('#toast'))
    pg.click('[data-a=seg][data-v=sezon]');pg.wait_for_timeout(300);sh(11,True);pg.click('.fazy [data-v="7"]');print('sezon klik:',pg.inner_text('.pin h3'));pg.click('.pin [data-a=sez] >> nth=1')
    pg.evaluate("sez=14;render()");pg.wait_for_timeout(300);sh(12)
    pg.click('nav [data-v=prog]');sh(13,True);pg.click('[data-a=seg][data-v=baldy]');sh(14);pg.click('[data-a=seg][data-v=hist]');sh(15);pg.click('nav [data-v=cele]');pg.wait_for_timeout(200);sh(16);pg.click('nav [data-v=timer]');sh(17);pg.click('[data-a=tcfg] >> nth=5');pg.click('[data-a=tgo]');pg.clock.run_for(10400);sh(18);pg.click('#rx')
    pg.click('nav [data-v=dzis]');pg.click('[data-a=planb]');sh(19);pg.click('[data-a=pb] >> nth=4');sh(20);pg.click('[data-a=pbgo]');print('plan B:',pg.evaluate('rec(cur).stan'))
    pg.click('[data-a=ask]');pg.click('[data-v="Za ciężko"]');pg.click('[data-a=askcopy]');pg.wait_for_timeout(200);print(pg.evaluate('navigator.clipboard.readText()')[:330]);pg.click('[data-a=shx]')
    print('img wstrzyknięte',pg.locator('main b >> text=x').count())
    w=[]
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':700})
      for s in pg.evaluate('Object.keys(S.plan.sesje)'):
        n=pg.evaluate("s=>{tab='dzis';cur=today();delete S.days[cur];setDay(cur,s);render();return view(cur).ex.length}",s)
        if pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append((vp,s))
        for k in range(n):
          pg.evaluate("k=>{openPL(k)}",k)
          if pg.evaluate("$('#pl .bd').scrollWidth>$('#pl .bd').clientWidth+1||$('#pl .ft').scrollWidth>innerWidth"):w.append((vp,s,k))
        pg.evaluate("closePL()")
      for t,sg in(('plan','tydz'),('plan','sezon'),('prog','forma'),('prog','baldy'),('prog','hist'),('cele',''),('timer','')):
        pg.evaluate("([t,s])=>{tab=t;if(s)seg[t]=s;render()}",[t,sg]);
        if pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append((vp,t,sg))
    print('wylewa się',w);print('błędy',err)
finally:srv.kill()
