"""Bezpiecznik planu. Claude układa, ten skrypt liczy i odrzuca. Uruchom przed każdym wrzuceniem:
   python3 src/sprawdz_plan.py            sprawdza moj-plan.json
   python3 src/sprawdz_plan.py stary.json pokazuje też, co się zmieniło względem starego planu"""
import json,sys,os,re,datetime as dt
A=os.path.dirname(os.path.abspath(__file__));P=json.load(open(sys.argv[2] if len(sys.argv)>2 and sys.argv[1]=='--plan' else A+'/../moj-plan.json'))
S,C=P['sesje'],P['cwiczenia'];err,info=[],[]
E=err.append
MOCNE=('Test: pin 20 mm','Limit: 3 stałe baldy','Palce z pinem','Zrywanie listwy','Limit: 2 trudne baldy','Kilter 1–4 prób','Próby w skale')
LEKKIE=lambda s:s in('wolne','Mobility') or s.startswith('Lekko:')
d=lambda i:dt.date.fromisoformat(i)
ses=lambda x:P['zmiany'].get(str(x)) or P['dni'].get(str(x)) or 'wolne'
serie=lambda t:int(m[1]) if (m:=re.match(r'(\d+)(?:–\d+)?#(?:×|min|raz)',t)) else None
# 1. dane kompletne
for n,w in S.items():
    for r in w:
        if len(r)!=5:E(f'{n}: {r[0]} nie ma 4 wersji dawki')
        c=C.get(r[0])
        if not c:E(f'{n}: nieznane ćwiczenie {r[0]}');continue
        if not c.get('zrodlo'):E(f'{r[0]}: brak źródła')
        if not c.get('jak'):E(f'{r[0]}: brak opisu')
        a=[serie(x) for x in r[1:]]
        if None not in a:
            if a[3]>max(a[:3]):E(f'{n}: {r[0]} w deloadzie jest więcej niż normalnie')
            for x,y in zip(a,a[1:3]):
                if y>x and '#min' in r[1] and y>x*1.35:E(f'{n}: {r[0]} skacze z {x} na {y} min')
                if y>x and '#×' in r[1] and y-x>1:E(f'{n}: {r[0]} skacze o więcej niż 1 serię')
for n,w in S.items():
    x=[r[0] for r in w]
    if 'TEST' not in n and any(q.startswith(('Palce z pinem','Zrywanie')) for q in x) and any(q.startswith(('Limit','Kilter','Baldy statycznie','Izometria')) for q in x):E(f'{n}: ciężkie palce i ciężka ściana w jednej sesji')
for n in S:
    if not all(P['opisy'].get(n,{}).get(k) for k in 'gj'):E(f'{n}: kalendarz nie wie, gdzie albo jak')
for i in list(P['dni'])+list(P['zmiany']):
    if ses(i)!='wolne' and ses(i) not in S:E(f'{i}: nieznana sesja {ses(i)}')
for n,c in C.items():
    if c['grupa'] in('Statyka','Limit','Haczenia','Interwały','Symulacja','Blok') and not c.get('ile'):E(f'{n}: ściana bez liczby ruchów, prób i przerw')
R=P.get('rano')
if not R or not R.get('zr') or not R.get('lista'):E('Mobilka rano bez listy albo źródła')
for k in 'ab':
    R=P.get('wieczor',{}).get(k)
    if not R or not R.get('zr') or not R.get('lista') or not R.get('dni'):E(f'Mobilka wieczór {k}: brak listy, dni albo źródła')
for n,x in P.get('rdzen',{}).items():
    for q in x:
        if n not in S or q not in [r[0] for r in S[n]]:E(f'{n}: najważniejsze ćwiczenie {q} nie jest w sesji')
    if len(x)>3:E(f'{n}: więcej niż 3 najważniejsze ćwiczenia')
# 2. tydzień, odpoczynek, deload
bez=0
for w in P['tygodnie']:
    m=d(w['start']);dni=[m+dt.timedelta(k) for k in range(7)];tr=[x for x in dni if not LEKKIE(ses(x))]
    if m.weekday():E(f"{w['nazwa']}: tydzień nie zaczyna się w poniedziałek")
    if len(tr)>4:E(f"{w['nazwa']}: {len(tr)} dni treningu, limit 4")
    lekko=w['krok']==4 or w['blok'].startswith(('TAPER','FORMA'));bez=0 if lekko else bez+1
    if bez>4:E(f"{w['nazwa']}: {bez}. ciężki tydzień z rzędu bez lżejszego")
    if ('deload' in w['blok'])!=(w['krok']==4 and w['nazwa'].startswith('T') and w['nazwa'][1:].isdigit()):E(f"{w['nazwa']}: opis bloku i krok 4 się nie zgadzają")
    info.append(f"{w['nazwa']:7}{w['blok']:22}{len(tr)} dni{'  LŻEJ' if w['krok']==4 or w['blok'].startswith('TAPER') else ''}")
x=d(P['tygodnie'][0]['start']);kon=d(P['tygodnie'][-1]['start'])+dt.timedelta(6);ost=None;ciag=0
while x<=kon:
    s=ses(x);ciag=0 if LEKKIE(s) else ciag+1
    if ciag>2:E(f'{x}: {ciag}. dzień treningu z rzędu')
    if any(r[0] in MOCNE for r in S.get(s,[])):
        if ost and (x-ost).days<2:E(f'{x}: mocne palce dzień po dniu')
        ost=x
    x+=dt.timedelta(1)
# z tygodnia na tydzień rosną najwyżej 2 z 3 głównych obciążeń: limit, statyka, wytrzymałość
def praca(w,naz):
    s=0
    for k in range(7):
        for r in S.get(ses(d(w['start'])+dt.timedelta(k)),[]):
            m=re.match(r'(\d+)#× (\d+)',r[w['krok']])
            if r[0].startswith(naz) and m:s+=int(m[1])*int(m[2])
    return s
for a,b in zip(P['tygodnie'][2:9],P['tygodnie'][3:10]):
    if a['krok']==4 or b['krok']==4:continue
    up=[n for n in(('Limit:',),('Baldy statycznie','Izometria'),('Interwały','Symulacja')) if praca(b,n)>praca(a,n)]
    if len(up)>2:E(f"{b['nazwa']}: naraz rośnie limit, statyka i wytrzymałość")
# 3. słabe strony i zamienniki
T=P['tygodnie'];gr={c['grupa'] for c in C.values()}
for m in P['cele']['minusy']:
    for a,b in zip(m['b'],m['b'][1:]):
        if b['od']!=a['do']+1:E(f"{m['n']}: dziura między bodźcami")
    for b in m['b']:
        if b['do']>=len(T):E(f"{m['n']}: bodziec poza kalendarzem")
    for n in m['cw']+[m['test']]:
        if n not in C:E(f"{m['n']}: nieznane ćwiczenie {n}")
    for w in T[2:10]:
        if 'retest' in w['blok']:continue
        if not any(r[0] in m['cw'] for k in range(7) for r in S.get(ses(d(w['start'])+dt.timedelta(k)),[])):E(f"{w['nazwa']}: brak pracy nad {m['n']}")
for z in P['zamienniki']:
    if z[0] not in gr or len(z)!=8 or z[6] not in 'TN' or z[7] not in 'TN':E(f'zły zamiennik {z[:2]}')
    if z[6]=='T' and re.search('^(?!bez ).*(krawądk|listw|campus)',z[1],re.I):E(f'zamiennik {z[1]} oznaczony jako bezpieczny dla palca')
for g,l in P.get('bodzce',{}).items():
    naz=[n for _,x in l for n in x]
    for z in P['zamienniki']:
        if z[0]==g and naz.count(z[1])!=1:E(f'zamiennik {z[1]}: ma mieć dokładnie jeden bodziec')
for x in P.get('szybkie',[]):
    if x.get('sesja') and x['sesja'] not in S:E(f"szybka {x['n']}: nieznana sesja")
    if not x.get('sesja') and not x.get('stan'):E(f"szybka {x['n']}: nic nie robi")
# 4. co się zmieniło
if len(sys.argv)==2:
    O=json.load(open(sys.argv[1]))
    for n in sorted(set(S)|set(O['sesje'])):
        if S.get(n)!=O['sesje'].get(n):
            print('ZMIANA',n)
            a,b=O['sesje'].get(n,[]),S.get(n,[])
            for r in a:
                if r not in b:print('   było ',r)
            for r in b:
                if r not in a:print('   jest ',r)
    for i in sorted(set(P['dni'])|set(P['zmiany'])):
        o=O['zmiany'].get(i) or O['dni'].get(i)
        if o!=ses(i):print('ZMIANA',i,o,'->',ses(i))
print('\n'.join(info));print('\nBŁĘDY:' if err else '\nPlan przechodzi.');print('\n'.join(err));sys.exit(bool(err))
