const C='trening-v26',F=['./','index.html','manifest.webmanifest','icon.png','font/archivo.woff2','font/archivo-ext.woff2','font/courier.woff2','font/courier-ext.woff2','img/start.webp','img/sila.webp','img/moc.webp','img/symulacje.webp','img/taper.webp','img/forma.webp'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('trening-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// najpierw pamięć (działa bez zasięgu), w tle pobiera nowszą wersję strony
self.addEventListener('fetch',e=>{
  // plan zawsze świeży z sieci, bez zasięgu appka ma swoją kopię
  if(e.request.url.includes('moj-plan.json')||e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;
  e.respondWith(caches.open(C).then(async c=>{
    const hit=await c.match(e.request,{ignoreSearch:true});
    if(hit&&/\/(img|font)\//.test(e.request.url))return hit;
    const net=fetch(e.request).then(r=>{if(r.ok)c.put(e.request,r.clone());return r});
    if(hit){e.waitUntil(net.catch(()=>{}));return hit}
    return net;
  }));
});
