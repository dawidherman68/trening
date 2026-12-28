const KEY='trening.v1',WOLNE='wolne',DN=['ND','PN','WT','ŚR','CZW','PT','SOB'];
const STANY=['Dobry dzień','Średni dzień','Zły dzień','Brak sił','Mało czasu','Boli palec','Boli łokieć lub bark','Chory','Deload','Po przerwie'];
const PLANOWO='Według planu';
let S={plan:null,days:{},backup:0,timers:[],goals:{},baldy:[],lzej:{},cele:{}};
try{const r=localStorage.getItem(KEY);if(r)S=Object.assign(S,JSON.parse(r))}catch(e){}
let saveBad=false;
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));saveBad=false;return true}catch(e){if(!saveBad)toast('Uwaga: zapis nie działa. Zrób kopię.');saveBad=true;return false}}
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* daty: zawsze lokalne południe, żeby zmiana czasu nic nie przesunęła */
const D=i=>{const[a,b,c]=i.split('-').map(Number);return new Date(a,b-1,c,12)};
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const add=(i,n)=>{const d=D(i);d.setDate(d.getDate()+n);return iso(d)};
let DZIS=null;const today=()=>DZIS||iso(new Date());
const dm=i=>i.slice(8)+'.'+i.slice(5,7);
const dayName=i=>DN[D(i).getDay()];
const rec=i=>S.days[i]||{};
const mut=i=>S.days[i]||(S.days[i]={});
/* ---- logika planu, taka sama jak w arkuszu ---- */
const planned=i=>S.plan.zmiany[i]||S.plan.dni[i]||WOLNE;
const session=i=>rec(i).zmiana||planned(i);
const week=i=>{let w=null;for(const x of S.plan.tygodnie)if(x.start<=i)w=x;return w&&add(w.start,6)>=i?w:null};
/* krok dawki: 1, 2, 3 = coraz więcej, 4 = lżej. Lżejszy tydzień można też włączyć ręcznie */
const mondayOf=i=>add(i,-((D(i).getDay()+6)%7));
const krokT=i=>{const w=week(i);return w?(S.lzej[mondayOf(i)]?4:w.krok):1};
function half(d){const k=d.indexOf('#');if(k<0)return d;const n=+d.slice(0,k),r=d.slice(k+1);return(r.startsWith('min')?5*Math.ceil(n/10):Math.ceil(n/2))+' '+r}
function calc(ses,krok,stan,subs){
  return(S.plan.sesje[ses]||[]).map((row,nr)=>{
    const name=row[0],raw=row[krok]||'',c=S.plan.cwiczenia[name]||{},full=raw.replace('#',' ');
    let g='CALE';
    if(stan==='Zły dzień'||stan==='Po przerwie')g=c.stale==='T'?'CALE':'POL';
    else if(stan==='Deload')g=c.stale==='T'||krok===4?'CALE':'POL';
    else if(['Brak sił','Mało czasu','Boli palec','Boli łokieć lub bark','Chory'].includes(stan))g=c[stan]||'CALE';
    let dose=g==='CALE'?full:g==='POL'?half(raw):g==='X'?'ODPUŚĆ':/^[0-9]/.test(g)?g:full+'. '+g;
    const opts=S.plan.zamienniki.filter(z=>z[0]===c.grupa&&(stan!=='Boli palec'||z[6]==='T')&&(stan!=='Boli łokieć lub bark'||z[7]==='T'));
    const z=opts.find(o=>o[1]===(subs||{})[nr]);
    const skip=!z&&dose==='ODPUŚĆ';
    let how=c.jak||'',src=c.zrodlo||'',rest=c.przerwa||'';
    if(z){const p=g==='POL'||stan==='Brak sił';dose=z[3]==='jak w planie'?(p?half(raw):full):(p?'Połowa z: ':'')+z[3];how=z[4];src=z[5];rest=''}
    else if(skip){how='Dziś nie robisz. Chcesz coś w to miejsce? Wybierz zamiennik.';src='';rest=''}
    else if(c.grupa==='Rozgrzewka'&&stan.startsWith('Boli'))how='1. 100 pajacyków albo skakanka 5 min. 2. Krążenia ramion 10 w każdą stronę, guma na barki 10–12. 3. Strzepywanie palców 30 razy, tendon glides 10 na rękę. 4. Lekkie serie pierwszego ćwiczenia. Bez listwy i ściany, nic nie ma boleć.';
    return{nr,name,grupa:c.grupa||'',dose,how,src,rest,skip,sub:z?z[1]:'',opts,ref:z?'':c.odniesienie||''};
  });
}
function rule(ses,stan){
  if(stan==='Dobry dzień'&&ses.startsWith('ATAK'))return'Dajesz ognia, ale długie przerwy. Dwie słabsze próby z rzędu = koniec na dziś.';
  if(stan==='Dobry dzień'&&ses.includes('TEST'))return'Testujesz tylko na świeżo. Coś boli = kończysz.';
  return S.plan.zasady[stan]||'';
}
function nSets(d){let h=false;if(d.startsWith('Połowa z: ')){h=true;d=d.slice(10)}const m=d.match(/^(\d+)(?:–\d+)? ×/);const n=m?+m[1]:1;return h?Math.ceil(n/2):n}
function restSec(r){const m=r.match(/(\d+)(?:–(\d+))? (min|s)\b/);return m?(+(m[2]||m[1]))*(m[3]==='min'?60:1):0}
function interval(e){if(e.sub||e.skip)return null;
  if(e.name==='Zrywanie listwy')return{t:'5 s / 5 s',work:5,rest:5,n:5,l:'CIĄGNIJ'};
  if(e.name==='Interwały 10:10'||e.name==='Symulacja 4 części'){const m=e.dose.match(/× (\d+)/);return{t:'co minutę',work:60,rest:0,n:m?+m[1]:10,l:'Wstawka'}}
  return null}
const sub=i=>{const r=rec(i);return(r.dane||{})[session(i)]||{}};
const subM=i=>{const r=mut(i);r.dane=r.dane||{};return r.dane[session(i)]=r.dane[session(i)]||{}};
function view(i){const w=week(i),x=sub(i);return{w,ses:session(i),stan:rec(i).stan||'Dobry dzień',ex:calc(session(i),krokT(i),rec(i).stan||'Dobry dzień',x.subs)}}
const isLight=s=>s===WOLNE||s==='Mobility'||s.startsWith('Lekko:');
function warnings(i){const out=[],s=session(i);
  if(s.startsWith('Palce')&&!isLight(session(add(i,-1))))out.push('Sesja palców ma być po dniu wolnym, a dzień wcześniej masz sesję.');
  let a=i,b=i;if(!isLight(s)){while(!isLight(session(add(a,-1))))a=add(a,-1);while(!isLight(session(add(b,1))))b=add(b,1);if(a<add(b,-1))out.push('Masz więcej niż 2 dni treningu z rzędu. Plan mówi: maks. 2.')}
  return out}
const doneDays=()=>Object.keys(S.days).filter(i=>S.days[i].koniec).sort();
function lastVal(name,before){for(const i of doneDays().reverse()){if(i>=before)continue;const e=S.days[i].koniec.cw.find(c=>c.n===name&&!c.z&&c.v);if(e)return e.v+' ('+dm(i)+')'}return''}
