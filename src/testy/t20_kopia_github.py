import subprocess,time,datetime,json,base64
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8145','-d',R],stdout=-3,stderr=-3);time.sleep(1)
TOK='github_pat_'+'A'*40;ST={'files':{},'priv':True,'mode':'ok','log':[]};bad=0
def ok(n,c):
    global bad;bad+=not c;print('ok ' if c else 'ŹLE',n)
H={'access-control-allow-origin':'*','access-control-allow-headers':'Authorization, Accept, Content-Type','access-control-allow-methods':'GET, PUT'}
def api(r):
    q=r.request;path=q.url.split('trening-dane',1)[1];ST['log'].append((q.method,path))
    f=lambda s,b='{}':r.fulfill(status=s,headers=H,body=b if isinstance(b,str) else json.dumps(b),content_type='application/json')
    if q.method=='OPTIONS':return f(204,'')
    if ST['mode']=='net':return r.abort()
    if q.headers.get('authorization')!='Bearer '+TOK or ST['mode']=='401':return f(401)
    if path=='':return f(404) if ST['mode']=='404' else f(200,{'private':ST['priv']})
    p=path.replace('/contents/','',1)
    if q.method=='PUT':
        if ST['mode']=='403':return f(403)
        b=json.loads(q.post_data);cur=ST['files'].get(p)
        if ST['mode']=='409':ST['mode']='ok';return f(409)
        if cur is not None and b.get('sha')!=str(hash(cur)):return f(422)
        ST['files'][p]=base64.b64decode(b['content']).decode();return f(200,{})
    if p=='kopie':
        l=[{'name':k[6:]} for k in ST['files'] if k.startswith('kopie/')]+[{'name':'"><img src=x onerror=alert(1)>.json'}];return f(200,l)
    if p in ST['files']:return f(200,ST['files'][p]) if 'raw' in q.headers['accept'] else f(200,{'sha':str(hash(ST['files'][p]))})
    f(404)
DAY={'koniec':{'rpe':8,'palec':2,'energia':3,'min':50,'at':1,'notatka':'żółć 💪','sesja':'S','stan':'Dobry','tydz':'T1','cw':[]}}
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':320,'height':700},timezone_id='Europe/Warsaw',service_workers='block');cx.route('https://api.github.com/**',api);pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:d.accept());csp=[];pg.on('console',lambda m:csp.append(m.text) if 'Content Security' in m.text else None)
    pg.clock.install(time=datetime.datetime(2027,1,5,17));pg.goto('http://localhost:8145/');pg.wait_for_selector('.hero')
    hist=lambda:pg.evaluate("()=>{shX();tab='prog';seg.prog='hist';render()}")
    toast=lambda:pg.inner_text('#toast')
    def conn(t):hist();pg.click('[data-a=ghon]');pg.fill('#ght',t);pg.click('[data-a=ghgo]');pg.wait_for_timeout(500);return toast()
    ok('bez tokena zero zapytań',not ST['log'])
    ok('stary token odrzucony','stary typ' in conn('ghp_'+'a'*36));ok('śmieć odrzucony','nie wygląda' in conn('abc'));ok('odrzucone bez sieci',not ST['log'])
    ok('zły token','nie zna' in conn('github_pat_'+'B'*40))
    ST['priv']=False;ok('publiczne repo zablokowane','publiczne' in conn(TOK) and not ST['files']);ST['priv']=True
    for m,w in(('403','Contents'),('404','nie widzi'),('net','zasięg')):ST['mode']=m;ok('błąd '+m,w in conn(TOK))
    ST['mode']='ok';ok('nieudane = brak zapisanego tokena',pg.evaluate("localStorage.getItem('trening.gh')") is None)
    pg.screenshot(path=TMP+'gh1.png') if 0 else None
    hist();pg.click('[data-a=ghon]');pg.wait_for_timeout(200);pg.screenshot(path=TMP+'gh1.png');ok('arkusz mieści się',pg.evaluate("$('#sheet').scrollWidth<=$('#sheet').clientWidth"))
    ok('połączone',conn(TOK) and 'polaczenie.txt' in ST['files']);ok('pusty telefon nie wysyła kopii',len(ST['files'])==1)
    pg.evaluate("d=>{S.days['2027-01-05']=d;save();ghWyslij()}",DAY);pg.wait_for_timeout(400);K='kopie/trening-kopia-2027-01-05.json'
    ok('kopia poszła, polskie znaki i emoji całe',json.loads(ST['files'].get(K,'{"days":{"2027-01-05":{"koniec":{"notatka":""}}}}'))['days']['2027-01-05']['koniec']['notatka']=='żółć 💪')
    ok('token nie w kopii ani w danych dla Claude',TOK not in ST['files'].get(K,'') and not pg.evaluate("t=>{ask={t:[],txt:''};return (askText()+przegText('2027-01-04')+localStorage.getItem('trening.v1')).includes(t)}",TOK))
    n=len(ST['log']);pg.evaluate("ghWyslij()");pg.wait_for_timeout(200);ok('bez zmian nie wysyła',len(ST['log'])==n)
    ST['mode']='409';pg.evaluate("S.days['2027-01-05'].koniec.min=60;save();ghWyslij()");pg.wait_for_timeout(500);ok('konflikt ponowiony, nadpisanie dnia',json.loads(ST['files'][K])['days']['2027-01-05']['koniec']['min']==60)
    ST['mode']='net';pg.evaluate("S.days['2027-01-05'].koniec.min=70;save();ghWyslij()");pg.wait_for_timeout(300);hist();ok('offline: info, wpis zostaje','Brak zasięgu' in pg.inner_text('#app'));pg.screenshot(path=TMP+'gh2.png')
    ST['mode']='ok';pg.reload();pg.wait_for_selector('.hero');pg.wait_for_timeout(500);ok('po otwarciu dosyła',json.loads(ST['files'][K])['days']['2027-01-05']['koniec']['min']==70)
    ST['priv']=False;pg.evaluate("S.days['2027-01-05'].koniec.min=80;save();ghWyslij()");pg.wait_for_timeout(300);ok('repo zmienione na publiczne: stop',json.loads(ST['files'][K])['days']['2027-01-05']['koniec']['min']==70);ST['priv']=True
    # prawdziwe zakończenie treningu przez formularz
    pg.evaluate("()=>{delete S.days['2027-01-05'];save();tab='dzis';cur=today();render();A.finish();form={...form,szlo:4,rpe:7,bol:1,gdz:['palec'],energia:4};A.savef()}");pg.wait_for_timeout(600);ok('koniec treningu wysyła sam',json.loads(ST['files'][K])['days']['2027-01-05']['koniec']['rpe']==7)
    pg.evaluate("()=>{A.finx();S.days={};S.baldy=[];save()}");hist();pg.click('[data-a=ghlist]');pg.wait_for_timeout(400);ok('lista kopii bez śmieci',pg.locator('[data-a=ghget]').count()==1);pg.click('[data-a=ghget]');pg.wait_for_timeout(500)
    ok('przywrócone',pg.evaluate("S.days['2027-01-05'].koniec.rpe")==7)
    ok('CSP: inne repo i GitHub API zablokowane',pg.evaluate("Promise.all(['https://api.github.com/user','https://api.github.com/repos/zly/repo/contents/x','https://api.github.com/repos/dawidherman68/trening/contents/index.html'].map(u=>fetch(u).then(()=>0,()=>1))).then(a=>a.join()==='1,1,1')"))
    hist();pg.screenshot(path=TMP+'gh3.png');ok('nic nie wylewa',pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    pg.click('[data-a=ghoff]');ok('odłączenie kasuje token',pg.evaluate("localStorage.getItem('trening.gh')") is None)
    ok('brak błędów JS '+str(err[:2]),not err)
finally:srv.kill()
print('RAZEM ŹLE:',bad)
