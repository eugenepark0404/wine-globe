// 한 번 연 지도는 인터넷이 끊겨도 열리게 저장합니다. 연결되어 있으면 항상 최신 파일을 씁니다.
const C='wine-globe-v5-29';
const CORE=['./','manifest.webmanifest','icon-180.png','icon-192.png','nodes.json','groups.json','geo-c.json','geo-r.json','wines.json','producers.json','regions.json','wineries.json','base.json','tiles/0-0-0.jpg'];
const CDN=['cdn.jsdelivr.net','fonts.googleapis.com','fonts.gstatic.com'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('wine-globe-')&&x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
const save=async(q,r)=>{if(r.status==200||r.type=='opaque')try{await(await caches.open(C)).put(q,r)}catch{}};
self.addEventListener('fetch',e=>{
 const q=e.request,u=new URL(q.url);if(q.method!='GET')return;
 const own=u.origin==location.origin,cdn=CDN.includes(u.hostname);if(!own&&!cdn)return;
 const net=()=>fetch(q).then(r=>{e.waitUntil(save(q,r.clone()));return r});
 const old=()=>caches.match(q,{ignoreSearch:own});
 if(cdn||u.pathname.includes('/tiles/'))e.respondWith(old().then(r=>r||net()));
 else e.respondWith(net().catch(async()=>await old()||(q.mode=='navigate'&&await caches.match('./'))||Response.error()));
});
