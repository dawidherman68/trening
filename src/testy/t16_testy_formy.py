import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8141','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',reduced_motion='reduce',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    pg.clock.install(time=datetime.datetime(2026,12,28,17));pg.goto('http://localhost:8141/');pg.wait_for_selector('.hero');pg.wait_for_timeout(500)
    print(pg.evaluate("['2026-12-28','2026-12-29','2027-01-02','2027-01-03','2027-02-27'].map(d=>session(d)+': '+view(d).ex.map(e=>e.name).join(', ')+' ~'+Math.round(planMin(d)))"))
    J="(L)=>{S.days={};L.forEach(([n,v],k)=>S.days[add('2026-12-28',k)]={koniec:{palec:0,energia:4,rpe:8,min:40,at:1,cw:[{n,z:'',s:false,p:'max',t:1,d:1,v,cz:''}]}});return (magnus().match(/font-size:24px\">([^<]*)/)||[])[1]||''}"
    A,B,C,D='Test: waga i rozkrok','Test: L-sit','Test: podciąganie 3RM','Test: zwis na drążku'
    for ch,L in[('6 z 10 pkt',[[A,'2 s, 160 cm'],[B,'21 s']]),('7 z 10 pkt',[[A,'5 s, 160 cm'],[B,'21 s']]),('0 z 10 pkt',[[A,'2 s, 160 cm']]),('7 z 10 pkt',[[C,'35 kg, 77 kg']]),('6 z 10 pkt',[[C,'34 kg, 77 kg']]),('',[[C,'35 kg']]),('4 z 10 pkt',[[D,'149 s']]),('17 z 30 pkt',[[A,'2 s'],[B,'21 s'],[C,'35 kg, 77 kg'],[D,'149 s']]),('',[])]:
      g=pg.evaluate(J,L);print('OK ' if g==ch else 'ŹLE',ch,'|',g)
    pg.evaluate(J,[[A,'2 s, 160 cm'],[B,'21 s'],[C,'35 kg, 77 kg'],[D,'149 s']]);pg.clock.set_fixed_time(datetime.datetime(2027,1,3,12));pg.evaluate("tab='prog';render()");pg.screenshot(path=TMP+'s40.png',full_page=True)
    pg.evaluate("S.days={};cur='2027-01-02';tab='dzis';render();openPL(2)");print(pg.locator('.flds label').all_inner_texts());pg.fill('#f2_0','35');pg.fill('#f2_1','77');print(pg.evaluate("JSON.stringify(sub(cur).vals)"),'błędy',err)
finally:srv.kill()
