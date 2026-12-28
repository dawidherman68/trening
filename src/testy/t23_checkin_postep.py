import subprocess,time,datetime,json
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8148','-d',R],stdout=-3,stderr=-3);time.sleep(1);bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('ok ' if c else 'ŹLE',n,x if not c else '')
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':320,'height':720},timezone_id='Europe/Warsaw',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.clock.install(time=datetime.datetime(2027,1,12,17));pg.goto('http://localhost:8148/');pg.wait_for_selector('.hero');E=pg.evaluate
    shot=lambda n,f=False:pg.screenshot(path=TMP+f'f{n}.png',full_page=f)
    OLD=STARY_WPIS
    ok('wpis w starym formacie przechodzi',E("d=>okDays(d)",OLD));E("d=>{S.days=d;tab='prog';seg.prog='forma';render()}",OLD);shot(1,True);ok('stary wpis nie psuje wykresów','Szmata' in pg.inner_text('#app').title() or 'szmata' in pg.inner_text('#app'))
    ok('stary check-in dalej czytelny',E("ciTxt(S.days['2026-12-28'].ci)").startswith('sen słaby'))
    E("()=>{S.days={};tab='dzis';cur=today();render()}")
    def ci(**k):
        E("()=>{A.ci0()}")
        for q,v in k.items():
            if q!='gdz':pg.click(f'[data-a=ci][data-k={q}][data-v="{v}"]')
        for g in k.get('gdz',[]):pg.click(f'[data-a=cig][data-v={g}]')
        if k.get('gdz'):pg.click('[data-a=ciok]')
        return E("rec(cur).stan")
    ok('świetny dzień',ci(g=4,str=0,je=2,en=2,bol=0,czas=0)=='Dobry dzień')
    ok('słaby sen',ci(g=0,str=1,je=1,en=1,bol=0,czas=0)=='Zły dzień');ok('sen i energia',ci(g=0,str=1,je=1,en=0,bol=0,czas=0)=='Brak sił')
    ok('palec czuć',ci(g=4,str=0,je=2,en=2,czas=0,bol=1,gdz=['palec'])=='Boli palec' and E("rec(cur).ci.pal")==1)
    ok('łokieć',ci(g=4,str=0,je=2,en=2,czas=0,bol=1,gdz=['lokiec'])=='Boli łokieć lub bark' and E("rec(cur).ci.pal")==0)
    ok('kark ostrzega o ręce',ci(g=4,str=0,je=2,en=2,czas=0,bol=1,gdz=['kark'])=='Boli łokieć lub bark' and 'Mrowienie' in pg.inner_text('#app'))
    ok('palec i bark: rada wolne',ci(g=4,str=0,je=2,en=2,czas=0,bol=1,gdz=['palec','bark'])=='Boli palec' and 'naraz' in pg.inner_text('#app'));shot(2)
    E("A.lipa()");ok('palec i bark: tylko mobility i wolne',E("[...document.querySelectorAll('[data-a=lipgo]')].map(x=>x.dataset.v).join()")=='mob');E("shX()")
    ci(g=4,str=0,je=2,en=2,czas=0,bol=2,gdz=['palec']);E("A.lipa()");o=E("[...document.querySelectorAll('[data-a=lipgo]')].map(x=>x.dataset.v).join()");ok('palec: bez ściany i drążka',set(o.split(','))=={'kudziu','mob'},o)
    pg.click('[data-a=lipgo][data-v=kudziu]');ok('Kudziu wchodzi, ból zostaje włączony',E("session(cur)+rec(cur).stan")=='Szybka: krótki KudziuBoli palec' and E("view(cur).ex.filter(e=>!e.skip).length")==5,E("session(cur)+rec(cur).stan"))
    E("()=>{S.days={};S.days['2027-01-09']={koniec:{szlo:2,rpe:9,palec:0,bol:0,gdz:[],energia:2,min:100,at:1,notatka:'',sesja:'x',cw:[{n:'Palce z pinem',z:'',s:false,p:'3 × 5 na rękę',t:3,d:3,v:'L 30 / P 32 kg',cz:'ok'}]}};render()}")
    ci(g=0,str=2,je=0,en=1,bol=0,czas=0);E("A.lipa()");pg.wait_for_timeout(300);shot(3);T=pg.inner_text('#sheet');ok('log: sen, stres, mocne palce, następna sesja',all(x in T for x in('<5 h','Duży','Mocne palce','Następny mocny')),T)
    pg.click('[data-a=lipgo][data-v=baldy]');ok('łatwe baldy, pełna dawka',E("view(cur).ex[1].dose")=='30 min')
    E("()=>{S.days={};cur='2027-01-12';render()}");pg.wait_for_timeout(300);E("A.finish()");pg.wait_for_timeout(200);E("A.savef()");ok('nie zapisze bez odpowiedzi',not E("!!rec(cur).koniec"))
    pg.click('[data-a=f][data-k=szlo][data-v="5"]');pg.click('[data-a=f][data-k=rpe][data-v="8"]');pg.click('[data-a=f][data-k=energia][data-v="5"]');pg.click('[data-a=f][data-k=bol][data-v="3"]');pg.click('[data-a=savef]');ok('ból bez miejsca nie przejdzie',not E("!!rec(cur).koniec"))
    pg.click('[data-a=fg][data-v=kolano]');shot(4);ok('formularz nie wylewa',E("$('#sheet').scrollWidth<=$('#sheet').clientWidth"));pg.click('[data-a=savef]');ok('zapis: kolano to nie palec',E("[rec(cur).koniec.palec,rec(cur).koniec.bol,rec(cur).koniec.gdz.join()].join()")=='0,3,kolano')
    E("()=>{A.finx();S.days['2027-01-12'].koniec.szlo=5}");pg.clock.set_system_time(datetime.datetime(2027,1,13,9));E("()=>{cur=today();tab='dzis';render()}");ok('rano pyta o ciało','Ciało po wczoraj' in pg.inner_text('#app'))
    pg.click('[data-a=po][data-v="1"]');pg.click('[data-a=pog][data-v=palec]');pg.click('[data-a=pook]');ok('rano palec blokuje mocne opcje',E("lastFinger('2027-01-14')")==['2027-01-13','czuć rano'],E("lastFinger('2027-01-14')"))
    # 16 sesji z ukrytą zależnością od snu
    E("""()=>{S.days={};const ses=['Limit + siłka A','Statyka + biodra','Palce z pinem + siłka B','Interwały + ACT'];for(let k=0;k<16;k++){const w=Math.floor(k/4),i=add('2027-01-05',w*7+[0,2,4,5][k%4]),d=k%2===0;S.days[i]={start:new Date(2027,0,5+w*7,d?10:18).getTime(),ci:przelicz({g:d?4:1,str:k%3,je:k%3,en:d?2:0,bol:0,gdz:[],czas:0}),koniec:{szlo:d?5:1,rpe:8,palec:k===6?2:0,bol:k===6?2:k===9?4:0,gdz:k===6?['palec']:k===9?['lokiec']:[],energia:4,min:100,at:1,notatka:'',sesja:ses[k%4],stan:'Dobry dzień',tydz:'T'+(w+1),cw:calc(ses[k%4],1,'Dobry dzień',{}).map(e=>({n:e.name,z:'',s:false,p:e.dose,t:nSets(e.dose),d:nSets(e.dose),v:e.name==='Palce z pinem'?`L ${30+w*2} / P ${32+w*2} kg`:e.name==='Szmata płynnie'?`L ${10-w} / P ${12-w} kg pomocy`:e.name==='Martwy ciąg'?'80 kg':e.name==='Podciąganie z ciężarem'?`${35-w*4} kg`:'',cz:'ok'}))}}}}""")
    pg.clock.set_system_time(datetime.datetime(2027,2,1,12));w=lambda n:E("n=>werdykt(n,seria(n).te)[2]",n)
    ok('rośnie',w('Palce z pinem')=='rośnie');ok('mniej pomocy = rośnie',w('Szmata płynnie')=='rośnie',w('Szmata płynnie'));ok('spada',w('Podciąganie z ciężarem')=='spada',w('Podciąganie z ciężarem'));ok('stoi',w('Martwy ciąg')=='stoi',w('Martwy ciąg'))
    W=E("wniosek()");ok('wniosek wykrywa sen na górze',W['g']==8 and any(r['n'].startswith('Sen') and r['a']==8 and r['b']==0 for r in W['R']),W);ok('stres i jedzenie nie wychodzą jako duże',all(abs(r['r'])<.4 for r in W['R'] if r['n'] in('Mały stres','Dobrze zjedzone')),W)
    E("()=>{tab='prog';seg.prog='forma';render()}");shot(5,True);ok('postęp nie wylewa na 320 px',E("document.documentElement.scrollWidth<=innerWidth"))
    print('braki:',E('brakuje().map(b=>b.n+" "+b.z+"/"+b.p+" "+b.o[0])'));print('czasy:',E("['2027-01-05','2027-01-07','2027-01-09','2027-01-19','2027-01-21','2027-01-23'].map(d=>d.slice(5)+' '+Math.round(planMin(d,'Dobry dzień')))"))
    pg.click('[data-a=wyk][data-v="Palce z pinem"]');ok('rozwija wykres','L 36 / P 38 kg' in pg.inner_text('#app'));[pg.click(f'[data-a=rob][data-v={k}]') for k in('sciana','silka')];print(E("robota('2027-01-11')"))
    ok('kopia z nowymi polami wraca',E("okDays(JSON.parse(JSON.stringify(S.days)))"));ok('zepsute pole odrzucone',not E("okDays({'2027-01-05':{po:{b:1,g:['<b>']}}})"))
    t=E("przegText('2027-01-18')");ok('przegląd dla Claude ma robotę i dziennik','Mocna robota' in t and 'sen' in t and 'Szło:' in t,t[:900]);print(t[:900])
    ok('bez błędów JS',not err,err[:3])
finally:srv.kill()
print('RAZEM ŹLE:',bad)
