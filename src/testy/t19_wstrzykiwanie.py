import subprocess,time,datetime,json,copy
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8144','-d',R],stdout=-3,stderr=-3);time.sleep(1)
X='"><img src=x onerror="window.PWN=1"><script>window.PWN=1</script>\'`${window.PWN=1}'
def zatruj(o,k=None):
    if isinstance(o,dict):return {a:zatruj(b,a) for a,b in o.items()}
    if isinstance(o,list):return [zatruj(v,k) for v in o]
    if isinstance(o,str) and k in('jak','zrodlo','przerwa','odniesienie','cel','blok','o','n','co','kiedy','g','j','opis','zr','teraz','potem','uwaga','miara','w','t8','t17','test','mocne','lista','ile','notatka','v','p','cz','sesja','stan','tydz','z','nazwa'):return o+X
    return o
try:
  with sync_playwright() as p:
    b=p.chromium.launch();P=json.load(open(R+'moj-plan.json'))
    for csp in(True,False):
      cx=b.new_context(bypass_csp=not csp,viewport={'width':390,'height':844},timezone_id='Europe/Warsaw',service_workers='block');pg=cx.new_page();out=[];pg.on('request',lambda r:out.append(r.url) if not r.url.startswith(('http://localhost','data:','blob:')) else None);pg.on('dialog',lambda d:d.accept())
      pg.clock.install(time=datetime.datetime(2027,1,12,17));pg.goto('http://localhost:8144/');pg.wait_for_selector('.hero');pg.wait_for_timeout(500)
      zp=zatruj(copy.deepcopy(P));zp['zamienniki']=[[z[0]]+[x+X for x in z[1:6]]+z[6:] for z in P['zamienniki']]
      days={'2027-01-05':{'koniec':zatruj({'rpe':8,'palec':2,'energia':3,'min':50,'at':1,'notatka':'a','sesja':'S','stan':'Dobry','tydz':'T1','cw':[{'n':'Test: L-sit','z':'','s':False,'p':'3 × 5','t':1,'d':1,'v':'20 s','cz':'ok'},{'n':'Test: podciąganie 3RM','z':'','s':False,'p':'m','t':1,'d':1,'v':'35 kg, 77 kg','cz':'ok'}]})},'2027-01-12':{'zmiana':X}}
      st={'plan':zp,'days':days,'goals':{'ali':{'s':X}},'baldy':[{'id':1,'d':'2027-01-05','n':X,'w':'8A','r':'top','p':1,'g':'Panel','st':['statyka'],'o':X}],'timers':[],'lzej':{},'cele':{'ali':{'n':X,'w':X,'kiedy':X,'o':X},'u1':{'n':X,'p':'k','t8':X}},'backup':0}
      e=pg.evaluate("""async(st)=>{Object.assign(S,st);S.goals=okGoals(S.goals);S.cele=okCele(S.cele);S.baldy=okBaldy(S.baldy);const err=[];const go=async(n,f)=>{try{f()}catch(e){err.push(n+': '+e.message)}await new Promise(r=>setTimeout(r,15))};
        for(const[t,s]of[['dzis',''],['plan','tydz'],['plan','kal'],['plan','sezon'],['timer',''],['prog','forma'],['prog','baldy'],['prog','hist'],['cele','cele'],['cele','slabe']])await go(t+s,()=>{tab=t;if(s)seg[t]=s;render()});
        tab='dzis';for(const d of['2027-01-05','2027-01-07','2027-01-09','2027-02-06','2027-02-27','2026-12-28']){await go(d,()=>{cur=d;render()});const n=view(d).ex.length;for(let k=0;k<n;k++)await go(d+k,()=>openPL(k));await go('c',closePL)}
        await go('przeg',()=>shPrzeg('2027-01-04'));await go('planb',()=>shPlanB());await go('cel',()=>{gf={...celeL()[0]};shCel()});await go('ask',()=>{ask={t:[],txt:X=>X};ask.txt='';shAsk()});return err}""",st)
      pg.wait_for_timeout(300);print('CSP włączone' if csp else 'CSP WYŁĄCZONE (sam kod)','| kod wykonany:',pg.evaluate('window.PWN||0'),'| wstrzyknięte img:',pg.locator('img[src=x]').count(),'| żądania na zewnątrz:',out,'| błędy:',e[:3])
      print('zatrucie dotarło na ekran:',pg.evaluate("(()=>{shX();closePL();tab='cele';seg.cele='cele';render();return document.body.innerText.includes('onerror')})()"),'| próba kontrolna, wstrzyknięty kod działa:',pg.evaluate("(async()=>{const d=document.createElement('div');d.innerHTML='<img src=y onerror=\"window.KON=1\">';document.body.append(d);await new Promise(r=>setTimeout(r,400));return !!window.KON})()"))
      if csp:print('import śmieci:',pg.evaluate("""[okPlan({}),okPlan({cel:1}),okDays({'2027-01-05':{koniec:{palec:'<b>'}}}),okDays({'__proto__x':{}}),JSON.stringify(okCele(JSON.parse('{"__proto__":{"n":"a"}}'))),({}).n===undefined]"""),'| wyciek przez sieć zablokowany:',pg.evaluate("fetch('https://example.com').then(()=>false).catch(()=>true)"))
finally:srv.kill()
