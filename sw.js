const C='trening-v5',F=['./','index.html','manifest.webmanifest','icon.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('trening-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// najpierw pamięć (działa bez zasięgu), w tle pobiera nowszą wersję
self.addEventListener('fetch',e=>{
  // plan zawsze świeży z sieci, bez zasięgu appka ma swoją kopię
  if(e.request.url.includes('moj-plan.json')||e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;
  e.respondWith(caches.open(C).then(async c=>{
    const hit=await c.match(e.request,{ignoreSearch:true});
    const net=fetch(e.request).then(r=>{if(r.ok)c.put(e.request,r.clone());return r});
    if(hit){e.waitUntil(net.catch(()=>{}));return hit}
    return net;
  }));
});
