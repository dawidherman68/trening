# Składa index.html z src/. Uruchom: python3 src/build.py (potem podbij numer cache w sw.js)
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
core=open('core.js').read()
js=open('demo.js').read()+open('app.js').read();css=open('app.css').read()
names=sorted(set(re.findall(r"ic\('([a-z0-9-]+)'\)",js))|set(re.findall(r"'(flame|calendar-days|timer|chart-no-axes-column|target|gauge|mountain|hand-grab|dumbbell|repeat|leaf|moon|check|battery-medium|clock|hand|triangle-alert|bed|undo-2|plus|minus|flag|play|sunrise)'",js)))
sym=''
for n in names:
    s=open(f'ikony/{n}.svg').read();s=re.sub(r'<!--.*?-->','',s,flags=re.S);inner=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1)
    sym+=f'<symbol id="i-{n}" viewBox="0 0 24 24">{re.sub(chr(92)+"s+"," ",inner).strip()}</symbol>'
head='''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://api.github.com/repos/dawidherman68/trening-dane https://api.github.com/repos/dawidherman68/trening-dane/; manifest-src 'self'; worker-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#000000">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Trening">
<link rel="apple-touch-icon" href="icon.png">
<link rel="icon" href="icon.png">
<link rel="manifest" href="manifest.webmanifest">
<title>Trening</title>
'''
body=f'''</head>
<body data-m="sila">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><!-- ikony: Lucide, licencja ISC -->{sym}</svg>
<main id="app"></main>
<div id="timer" hidden><svg viewBox="0 0 54 54" aria-hidden="true"><circle cx="27" cy="27" r="23"/><circle id="tr" class="p" cx="27" cy="27" r="23" stroke-dasharray="144.51"/></svg><div class="x"><div id="tt" role="timer"></div><div id="tl"></div></div><button id="tm" aria-label="30 sekund mniej">−30</button><button id="tp" aria-label="30 sekund więcej">+30</button><button id="ts" aria-label="Pomiń przerwę"><svg class="i"><use href="#i-x"/></svg></button></div>
<nav aria-label="Główna"></nav>
<div id="pl" class="full" role="dialog" aria-label="Trening" hidden></div>
<div id="run" class="full" role="dialog" aria-label="Timer" hidden><div class="t"><span id="rs"></span><span id="ra"></span></div><div class="mid"><svg class="big" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46"/><circle id="rb" class="p" cx="50" cy="50" r="46" stroke-dasharray="289.03"/></svg><div><div id="rl"></div><div id="rt" role="timer"></div><div id="rn"></div></div></div><div class="row"><button id="rx">Zakończ</button><button id="rp">Pauza</button><button id="rk">Dalej</button></div></div>
<div id="fin" class="full" role="dialog" aria-label="Koniec treningu" hidden></div>
<dialog id="sheet"></dialog>
<div id="toast" role="status" popover="manual" hidden></div>
<script>
"use strict";
'''
out='../'
# CSP: przeglądarka uruchomi tylko ten jeden skrypt, rozpoznany po odcisku
import hashlib,base64
html=head+'<style>'+css+'</style>\n'+body+core+js+'</script>\n</body>\n</html>\n'
skr=re.findall(r'<script>(.*?)</script>',html,re.S);assert len(skr)==1,'ma być dokładnie jeden skrypt'
assert not re.search(r'<[^>]+\son[a-z]+=',html),'zdarzenia w HTML nie zadziałają z tym CSP'
assert html.count("script-src 'unsafe-inline'")==1
html=html.replace("script-src 'unsafe-inline'","script-src 'sha256-"+base64.b64encode(hashlib.sha256(skr[0].encode()).digest()).decode()+"'")
open(out+'index.html','w').write(html)
print(len(names),'ikon',os.path.getsize(out+'index.html')//1024,'KB')
