import subprocess,time,datetime,json
from playwright.sync_api import sync_playwright
from wspolne import *
P=json.load(open(R+'moj-plan.json'))
D=datetime.datetime;T=R;Q=TMP+'site/trening/'
os.makedirs(Q);tar=subprocess.run(['git','-C',R,'archive',STARA],capture_output=True,check=True).stdout;subprocess.run(['tar','x','-C',Q],input=tar,check=True)
srv=subprocess.Popen(['python3','-m','http.server','8131','-d',TMP+'site'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Europe/Warsaw',accept_downloads=True);pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.clock.set_fixed_time(D(2027,2,4,18,0));u='http://localhost:8131/trening/';pg.goto(u);pg.wait_for_selector('.hero');pg.wait_for_timeout(1200)
    pg.evaluate("""()=>{S.days['2026-12-28']={koniec:{rpe:7,palec:1,energia:4,min:50,at:1,notatka:'x',sesja:'TEST 1: waga, rozkrok, szmata',stan:'Dobry dzień',tydz:'Testy',cw:[{n:'Test: waga i rozkrok',z:'',s:false,p:'max',t:1,d:1,v:'3 s, 160 cm',cz:''}]}};
      S.days['2027-02-04']={dane:{'Statyka + biodra':{sets:{0:1,1:1}}},ci:{sen:2,en:2,pal:0,czas:0},stan:'Dobry dzień'};S.goals.dist={s:'próbuję'};save()}""")
    old=pg.evaluate("JSON.stringify([S.days,S.goals])");json.dump({'typ':'trening-kopia','wersja':2,**pg.evaluate("({plan:S.plan,days:S.days,timers:S.timers,goals:S.goals,baldy:S.baldy})")},open(TMP+'stara.json','w'))
    subprocess.run(['cp','-r']+[T+x for x in('index.html','sw.js','moj-plan.json','img','font','icon.png','manifest.webmanifest')]+[Q],check=True)
    n=1;pg.goto(u);pg.wait_for_timeout(1500)
    while pg.evaluate("typeof vDziennik==='function'?1:0")!=1 and n<5:n+=1;pg.goto(u);pg.wait_for_timeout(1500)
    print('nowa wersja po otwarciach',n+0,'| wpisy te same:',pg.evaluate("JSON.stringify([S.days,S.goals])")==old,'| plan nowy:',pg.evaluate("!!S.plan.cele.minusy[0].b"),'| dziś:',pg.evaluate('session(today())'))
    pg.wait_for_timeout(1500);pg.evaluate("tab='cele';seg.cele='slabe';render()");print('słabe strony:',pg.locator('section.ch').count(),'sekcje; rozkrok widać:', '160 cm' in pg.inner_text('main'))
    bad=[(s,k,t) for s in P['sesje'] for k in(1,2,3,4) for t in P['zasady'] if pg.evaluate('([s,k,t])=>calc(s,k,t,{}).map(e=>e.dose)',[s,k,t])!=exp(s,k,t)];print('dawki',len(P['sesje'])*4*len(P['zasady']),'rozjazdy',len(bad))
    print('niebezpieczne zamienniki',pg.evaluate("Object.keys(S.plan.sesje).flatMap(s=>calc(s,1,'Boli palec',{}).flatMap(e=>e.opts)).filter(z=>z[6]!=='T').length"),'| Boli palec, statyka moc:',pg.evaluate("calc('Statyka + biodra (moc)',1,'Boli palec',{}).map(e=>e.name+': '+e.dose)"))
    pg.evaluate("tab='prog';seg.prog='hist';render()")
    with pg.expect_file_chooser() as c:pg.click('[data-a=pick]')
    c.value.set_files(TMP+'stara.json');pg.wait_for_timeout(500);print('stara kopia:',pg.evaluate("JSON.stringify([S.days,S.goals])")==old,pg.evaluate("JSON.stringify(S.lzej)"))
    srv.terminate();srv.wait();cx.set_offline(True);pg.reload();pg.wait_for_timeout(700);print('offline:',pg.inner_text('h1'));print('offline obraz, bajty:',pg.evaluate("fetch('img/moc.webp').then(r=>r.blob()).then(b=>b.size)"),'font:',pg.evaluate("document.fonts.check('700 20px Maszyna')"));print('błędy',err)
finally:srv.kill()
