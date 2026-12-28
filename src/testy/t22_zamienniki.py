import subprocess,time,datetime
from playwright.sync_api import sync_playwright
from wspolne import *
srv=subprocess.Popen(['python3','-m','http.server','8147','-d',R],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Europe/Warsaw',service_workers='block');pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    pg.clock.install(time=datetime.datetime(2027,1,16,17));pg.goto('http://localhost:8147/');pg.wait_for_selector('.hero')
    G="(()=>{const k=view(cur).ex.findIndex(e=>e.grupa==='Palce');openPL(k);const r=altGr(view(cur).ex[k]).map(g=>g[0]+': '+g[1].map(o=>o[1]).join(', '));shAlt();return r})()"
    print(*pg.evaluate(G),sep='\n');pg.wait_for_timeout(300);pg.screenshot(path=TMP+'alt.png')
    print(pg.evaluate("""['Krótkie maksy z pinem','Repeaters 7:3 na siłę','Abrahangi (lekkie palce)'].map(n=>{const e=view(cur).ex.find(e=>e.grupa==='Palce'),x=sub(cur);const o=e.opts.find(o=>o[1]===n);const q={...e,sub:n,dose:o[3]};const c=exTimer(q,nSets(o[3]));return n+' serie '+nSets(o[3])+' pracy '+phases(c).filter(f=>f.k==='work').length+' razem '+total(c)+'s'})"""))
    pg.evaluate("()=>{shX();closePL();S.days['2027-01-14']={koniec:{rpe:7,palec:3,energia:3,min:60,at:Date.now()-2*864e5,notatka:'',sesja:'x',stan:'Dobry',tydz:'T2',cw:[]}}}");print('czuły palec:',pg.evaluate(G))
    print(pg.evaluate("(()=>{const k=view(cur).ex.findIndex(e=>e.grupa==='Podciąganie');return altGr(view(cur).ex[k]).map(g=>g[0]+g[1].length)})()"),'błędy',err)
finally:srv.kill()
