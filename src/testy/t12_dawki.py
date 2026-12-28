import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
D=datetime.datetime;O=TMP+'z'
srv=subprocess.Popen(['python3','-m','http.server','8136','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,timezone_id='Europe/Warsaw',locale='pl-PL',reduced_motion='reduce',service_workers='block')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.clock.install(time=D(2027,1,7,17,0));pg.goto('http://localhost:8136/');pg.wait_for_selector('.hero');pg.clock.run_for(5000)
    for d in('2027-01-05','2027-01-07','2027-01-14','2027-01-21','2027-01-28','2027-02-04','2027-02-18','2027-02-25'):print(d,pg.evaluate("d=>[session(d),Math.round(planMin(d)),view(d).ex.map(e=>e.name.slice(0,18)+' '+e.dose+' ~'+Math.round(mins(e,nSets(e.dose)))).join(' | ')]",d))
    for st in('Zły dzień','Mało czasu','Boli palec','Brak sił'):print(st,pg.evaluate("s=>calc('Statyka + biodra',3,s,{}).slice(1,3).map(e=>e.dose)",st))
    print([pg.evaluate("d=>slownie(view(d).ex[1])",d) for d in('2027-01-05','2027-01-07','2027-01-21','2027-01-28','2027-02-04','2027-02-25')])
    pg.evaluate("openPL(1)");pg.clock.run_for(500);pg.screenshot(path=O+'1.png');pg.evaluate("$('#pl .bd').scrollTop=9999");pg.screenshot(path=O+'2.png')
    pg.evaluate("$('#pl .bd').scrollTop=0");pg.locator('.sx [data-a=prz]').first.click();print('przerwa',pg.inner_text('#timer').replace('\n',' '),pg.evaluate("prog(view(cur).ex[1])"));pg.evaluate("stopT();closePL();cur='2027-02-04';render();openPL(1)");pg.screenshot(path=O+'3.png');
    for k,(d,q) in enumerate((('2027-01-05','Roof lever-ups'),('2027-01-05','Heel hook: trzymanie pięty'),('2027-03-02','Toe hook w dachu'))):
      pg.evaluate("([d,q])=>{closePL();cur=d;render();openPL(view(d).ex.findIndex(e=>e.name===q))}",[d,q]);pg.screenshot(path=O+str(4+k)+'.png')
    print('wtorek:',pg.evaluate("['2027-01-05','2027-01-19','2027-01-26','2027-02-16','2027-03-02','2027-03-18'].map(d=>session(d)+' '+Math.round(planMin(d))+' min: '+view(d).ex.slice(1).map(e=>e.name.slice(0,14)+' '+e.dose).join(' | '))"))
    print('boli palec, zamienniki haczeń:',pg.evaluate("calc('Limit + siłka A',1,'Boli palec',{}).filter(e=>e.grupa==='Haczenia').map(e=>[e.dose,e.opts.map(z=>z[1])])[0]"))
    print('błędy',err)
finally:srv.kill()
