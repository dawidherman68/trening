import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'w'
srv=subprocess.Popen(['python3','-m','http.server','8133','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',permissions=['clipboard-read','clipboard-write'],reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None);pg.on('dialog',lambda d:d.accept())
    pg.clock.install(time=D(2027,1,26,17,0));pg.goto('http://localhost:8133/');pg.wait_for_selector('.hero');pg.wait_for_timeout(500)
    def sh(n,full=False):pg.wait_for_timeout(150);pg.screenshot(path=f'{O}{n}.png',full_page=full)
    print('dni w tekście:', 'dni do' in pg.inner_text('body'));sh(1)
    add="""(L)=>{S.days={};for(const [i,pal,cw] of L)S.days[i]={koniec:{rpe:8,palec:pal,energia:3,min:120,at:1,notatka:'',sesja:session(i),stan:'Dobry dzień',tydz:'T',cw:cw.map(([n,v,d,p])=>({n,z:'',s:false,p,t:d,d,v,cz:'ok'}))}};save();render()}"""
    st=lambda n,L,ref:(pg.evaluate(add,[[i,q,[[n,v,d,p]]] for i,q,v,d,p in L]),pg.evaluate("([n,r])=>stoi(n,r)",[n,ref]))[1]
    a,b_,c,R='2027-01-05','2027-01-12','2027-01-19','2027-01-24';K='2027-02-21'
    for opis,chce,n,L,ref in [
     ('waga wg planu, rosną powt.',False,'Pełna waga',[(a,0,'2 s',3,'3 × 2 po 2 s'),(b_,0,'2 s',3,'3 × 3 po 2 s'),(c,0,'2 s',3,'3 × 4 po 2 s')],R),
     ('waga stoi',True,'Pełna waga',[(a,0,'2 s',3,'3 × 2 po 2 s'),(b_,0,'2 s',3,'3 × 2 po 2 s'),(c,0,'2 s',2,'3 × 2 po 2 s')],R),
     ('szmata mniej pomocy = postęp',False,'Szmata płynnie',[(a,0,'L 10 / P 8 kg pomocy',4,'4 × 1 na rękę'),(b_,0,'L 8 / P 6 kg pomocy',4,'4 × 1 na rękę'),(c,0,'L 8 / P 6 kg pomocy',4,'4 × 1 na rękę')],R),
     ('szmata coraz więcej pomocy',True,'Szmata płynnie',[(a,0,'L 5 / P 5 kg',4,'4 × 1 na rękę'),(b_,0,'L 8 / P 6 kg',4,'4 × 1 na rękę'),(c,0,'L 8 / P 6 kg',4,'4 × 1 na rękę')],R),
     ('palce stoją, palec czysty',True,'Palce z pinem',[('2027-02-06',0,'L 30 / P 30 kg',3,'3 × 5'),('2027-02-13',0,'L 30 / P 30 kg',3,'3 × 5'),('2027-02-20',0,'L 30 / P 30 kg',3,'3 × 5')],K),
     ('palce trzymane, bo palec czuć',False,'Palce z pinem',[('2027-02-06',0,'L 30 / P 30 kg',3,'3 × 5'),('2027-02-13',2,'L 30 / P 30 kg',3,'3 × 5'),('2027-02-20',0,'L 30 / P 30 kg',3,'3 × 5')],K),
     ('nowa krawądka od T5',False,'Palce z pinem',[('2027-01-16',0,'L 40 / P 40 kg',3,'3 × 5'),('2027-01-23',0,'L 40 / P 40 kg',3,'3 × 5'),('2027-02-06',0,'L 25 / P 25 kg',3,'3 × 5')],'2027-02-07'),
     ('interwały na suficie',False,'Interwały 10:10',[(a,0,'10 bald.',2,'2 × 10 baldów')]*1+[(b_,0,'10 bald.',2,'2 × 10 baldów'),(c,0,'10 bald.',2,'2 × 10 baldów')],R)]:
      g=st(n,L,ref);print('OK ' if g==chce else 'ŹLE',opis,g)
    pg.evaluate(add,[['2026-12-28',0,[['Test: waga i rozkrok','2 s, 150 cm',1,'max']]],['2026-12-30',0,[['Test: przyblok','L 6 / P 8 s',1,'max']]],['2027-01-05',0,[['Pełna waga','2 s',3,'3 × 2']]],['2027-01-09',0,[['Palce z pinem','L 25 / P 26 kg',3,'3 × 8']]],['2027-01-12',0,[['Pełna waga','2 s',3,'3 × 2']]],['2027-01-16',1,[['Palce z pinem','L 32 / P 34 kg',3,'3 × 5']]],['2027-01-19',0,[['Pełna waga','2 s',3,'3 × 2']]],['2027-01-23',1,[['Palce z pinem','L 32 / P 34 kg',3,'3 × 5']]]])
    pg.click('nav [data-v=cele]');sh(2,True);pg.click('[data-a=seg][data-v=slabe]');sh(3,True)
    pg.click('nav [data-v=plan]');sh(4,True);pg.click('[data-a=seg][data-v=sezon]');sh(5,True)
    pg.evaluate("tab='plan';seg.plan='tydz';render()")
    print('przegląd bólu:',pg.evaluate("(()=>{const o=[];const z=structuredClone(S.days);S.days['2027-01-21']={stan:'Boli palec'};o.push(sygnaly('2027-01-18').o.map(x=>x[2]));S.days=z;o.push(sygnaly('2027-01-18').o.map(x=>x[2]));o.push(sygnaly('2027-01-11').o.map(x=>x[2]));return o})()"))
    pg.evaluate("shPrzeg('2027-01-18')");sh(6);pg.click('[data-a=przegc]');pg.wait_for_timeout(200);print(pg.evaluate('navigator.clipboard.readText()'))
    pg.click('[data-a=shx]') if pg.locator('[data-a=shx]').count() and pg.is_visible('[data-a=shx]') else None
    # ręczny deload T6
    q="[lekki('2027-02-09'),krokT('2027-02-09'),view('2027-02-09').ex.map(e=>e.dose)]"
    print('T6 przed',pg.evaluate(q));pg.evaluate("S.lzej['2027-02-08']=1;save();render()");print('T6 lżej ',pg.evaluate(q));pg.reload();pg.wait_for_selector('.hero');print('po odświeżeniu',pg.evaluate("lekki('2027-02-09')"),'| zła kopia',pg.evaluate("okLzej({'<b>':1,'2027-02-08':'x'})"))
    print('deloady',pg.evaluate("S.plan.tygodnie.filter(w=>lekki(w.start)).map(w=>w.nazwa+' '+lekki(w.start))"))
    w=[]
    for vp in(320,390):
      pg.set_viewport_size({'width':vp,'height':700})
      for t,sg in(('dzis',''),('plan','tydz'),('plan','sezon'),('prog','forma'),('cele','cele'),('cele','slabe')):
        pg.evaluate("([t,s])=>{tab=t;if(s)seg[t]=s;render()}",[t,sg])
        if pg.evaluate('document.documentElement.scrollWidth>innerWidth'):w.append((vp,t,sg))
    print('wylewa',w,'błędy',err)
finally:srv.kill()
