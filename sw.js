// KadoLink Service Worker — v4.4.6 (202612041708)
const CACHE = 'kadolink-v4.4.6-202612041708';
const OFFLINE_URL = '/';
const ASSETS = ['/manifest.json','https://unpkg.com/react@18/umd/react.production.min.js','https://unpkg.com/react-dom@18/umd/react-dom.production.min.js','https://unpkg.com/@babel/standalone/babel.min.js'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (e.request.url.includes('firestore')||e.request.url.includes('firebase')||e.request.url.includes('googleapis')) return;
  const p = new URL(e.request.url).pathname;
  if (p==='/'||p==='/index.html') {
    e.respondWith(fetch(e.request).then(r => { if(r&&r.status===200){const cl=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cl));} return r; }).catch(()=>caches.match(e.request).then(c=>c||caches.match(OFFLINE_URL))));
    return;
  }
  e.respondWith(caches.match(e.request).then(cached => { if(cached) return cached; return fetch(e.request).then(r => { if(r&&r.status===200&&r.type==='basic'){const cl=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cl));} return r; }).catch(()=>{ if(e.request.destination==='document') return caches.match(OFFLINE_URL); }); }));
});
