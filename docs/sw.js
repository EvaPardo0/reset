// Newest version when there is network, the saved one when there isn't
const C='vida-v2',F=['./','manifest.webmanifest','manifest.es.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('vida-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
const key=r.mode==='navigate'?'./':r;
e.respondWith((async()=>{const c=await caches.open(C),old=await c.match(key);
const net=fetch(r.mode==='navigate'?new Request('./',{cache:'no-cache'}):r).then(async x=>{if(x.ok)await c.put(key,x.clone());return x});
if(!old)return net;net.catch(()=>{});
return Promise.race([net.catch(()=>old),new Promise(k=>setTimeout(()=>k(old),2500))])})())});
