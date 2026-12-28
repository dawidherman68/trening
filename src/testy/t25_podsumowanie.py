import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8150','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));E=pg.evaluate
    ok=lambda n,a,w=True:print('OK ' if a==w else 'ŹLE',n,'' if a==w else (a,w))
    pg.clock.install(time=datetime.datetime(2027,2,10,20));pg.goto('http://localhost:8150/');pg.wait_for_selector('.hero');pg.wait_for_timeout(700)
    E("""()=>{const c=(n,v,p,z='')=>({n,z,s:false,p,t:3,d:3,v,cz:'ok'}),K=(i,cw,pal=0)=>S.days[i]={koniec:{szlo:4,rpe:7,bol:pal,gdz:pal?['palec']:[],palec:pal,energia:4,min:90,at:1,notatka:'',sesja:session(i),stan:'Dobry dzień',tydz:'',cw}};
      K('2026-12-28',[c('Test: waga i rozkrok','5 s, 100 cm','max')]);
      K('2027-01-09',[c('Palce z pinem','L 10 / P 12 kg','3 × 8 na rękę'),c('Szmata płynnie','L 9 / P 9 kg pomocy','4 × 1 na rękę'),c('Martwy ciąg','90 kg','3 × 5')]);
      K('2027-01-16',[c('Palce z pinem','L 20 / P 22 kg','3 × 5 na rękę'),c('Szmata płynnie','L 8 / P 8 kg pomocy','4 × 1 na rękę'),c('Martwy ciąg','90 kg','3 × 5')]);
      K('2027-01-23',[c('Palce z pinem','L 22 / P 24,5 kg','3 × 5 na rękę'),c('Szmata płynnie','L 6 / P 7 kg pomocy','4 × 1 na rękę'),c('Martwy ciąg','90 kg','3 × 5')]);
      K('2027-01-30',[c('Martwy ciąg','60 kg','2 × 5')]);S.baldy=[{id:1,d:'2027-01-12',n:'<img src=x onerror=alert(1)>',w:'7C',r:'top',p:2,g:'Kilter',st:[],o:''},{id:2,d:'2027-02-05',n:'y',w:'8A',r:'top',p:2,g:'Kilter',st:[],o:''}];save();tab='prog';seg.prog='forma';render()}""")
    pg.click('[data-a=pods]');ok('etapy',E("etapy().map(e=>[e.id,e.od,e.do])"),[['6','2027-01-04','2027-02-10'],['Siła','2027-01-04','2027-01-31'],['Moc','2027-02-01','2027-02-10'],['all','2026-12-28','2027-02-10']])
    q="n=>{const x=zmiany(etapy()[1]).find(x=>x.n===n);return x?[x.x,x.y,x.d,x.dobrze,x.j,x.ile]:null}"
    ok('palce: tylko ta sama liczba powtórzeń',E(q,'Palce z pinem'),[21,23.25,2.3,2.3,'kg',2]);ok('szmata: mniej pomocy = lepiej',E(q,'Szmata płynnie'),[9,6.5,-2.5,2.5,'kg pomocy',3]);ok('deload pominięty, ciąg stoi',E(q,'Martwy ciąg'),[90,90,0,0,'kg',3])
    ok('baldy tylko z bloku',E("etap(etapy()[1]).t.length"),1);ok('sesje w bloku',E("(e=>[e.z,e.p])(etap(etapy()[1]))"),[4,16]);ok('przyszłych dni nie liczy',E("etap(etapy()[2]).p"),5)
    ok('najpierw regularność',E("etap(etapy()[1]).w[2]").startswith('Zrobione 4 z 16'))
    E("()=>{for(const i of['2027-01-09','2027-01-16','2027-01-23'])S.days[i].koniec.palec=2}");ok('palec ważniejszy niż wszystko',E("etap(etapy()[1]).w[0]"),'hand')
    pg.click('[data-a=podz][data-v="Siła"]');t=E('podsText()');ok('tekst do analizy','Palce z pinem: 21 → 23,3 kg (+2,3 kg, pomiarów 2)' in t);print('błędy',err)
    pg.clock.set_fixed_time(datetime.datetime(2026,12,28,20));E("()=>{S.days={'2026-12-28':S.days['2026-12-28']};S.baldy=[];shX();render()}");pg.click('[data-a=pods]');ok('dziś, po jednym teście',pg.locator('#sheet .light p').inner_text(),'Za mało treningów, żeby wyciągać wnioski.');print('błędy',err)
finally:srv.kill()
