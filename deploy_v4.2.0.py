#!/usr/bin/env python3
"""
deploy_v4.2.0.py — KadoLink v4.2.0
Fixes:
  1. PWA: enregistrement Service Worker dans index.html
  2. PWA: manifest.json amélioré (icônes, shortcuts, description)
  3. PWA: sw.js auto-versionné + meta apple-touch-icon
  4. Responsive landing: navbar mobile menu, hero full-mobile,
     stats 2x2, features 1-col mobile, pricing scroll horizontal,
     contact cards 1-col, footer 2-col mobile
  5. Version → v4.2.0
"""
import re, shutil, json
from datetime import datetime

SRC      = "/home/serge_angora/kadolink/index.html"
SW       = "/home/serge_angora/kadolink/sw.js"
MANIFEST = "/home/serge_angora/kadolink/manifest.json"
BAK      = f"/home/serge_angora/kadolink/index_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

shutil.copy2(SRC, BAK)
print(f"✅ Backup: {BAK}")

with open(SRC, "r", encoding="utf-8") as f:
    content = f.read()

patches = []

# P1 — SW registration + apple-touch-icon
OLD_HEAD = "  </style>\n</head>"
NEW_HEAD = """  </style>
  <link rel="apple-touch-icon" href="/icon-192.png" />
  <script>
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
          .then(r => console.log('[KadoLink] SW enregistré', r.scope))
          .catch(e => console.warn('[KadoLink] SW erreur', e));
      });
    }
  </script>
</head>"""
if OLD_HEAD in content:
    content = content.replace(OLD_HEAD, NEW_HEAD, 1)
    patches.append("P1: SW registration + apple-touch-icon ✅")
else:
    patches.append("P1: </head> pattern — NON TROUVÉ ❌")

# P2 — Navbar hamburger mobile
OLD_NAV = """      <nav className="fixed top-0 left-0 right-0 z-50 bg-white/95 backdrop-blur-sm border-b border-gray-100 shadow-sm">
        <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <span className="text-2xl">🎁</span>
            <span className="font-black text-xl" style={{color:'#21396D'}}>Kado<span style={{color:'#35A8E0'}}>Link</span></span>
          </div>
          <div className="hidden md:flex items-center gap-6 text-sm font-medium text-gray-600">
            <a href="#features" className="hover:text-blue-600 transition">Fonctionnalités</a>
            <a href="#plans" className="hover:text-blue-600 transition">Tarifs</a>
            <a href="#faq" className="hover:text-blue-600 transition">FAQ</a>
            <a href="#contact" className="hover:text-blue-600 transition">Contact</a>
          </div>
          <div className="flex items-center gap-2">
            <button onClick={onLogin} className="text-sm font-semibold text-gray-700 px-3 py-1.5 rounded-lg hover:bg-gray-100 transition">Se connecter</button>
            <button onClick={onSignup} className="text-sm font-bold text-white px-4 py-1.5 rounded-lg shadow transition hover:opacity-90" style={{background:'linear-gradient(135deg,#21396D,#35A8E0)'}}>Essai gratuit →</button>
          </div>
        </div>
      </nav>"""

NEW_NAV = """      {/* Navbar responsive v4.2 */}
      {(() => {
        const [mobileOpen, setMobileOpen] = React.useState(false);
        return (
          <nav className="fixed top-0 left-0 right-0 z-50 bg-white/95 backdrop-blur-sm border-b border-gray-100 shadow-sm">
            <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
              <div className="flex items-center gap-2">
                <span className="text-2xl">🎁</span>
                <span className="font-black text-xl" style={{color:'#21396D'}}>Kado<span style={{color:'#35A8E0'}}>Link</span></span>
              </div>
              <div className="hidden md:flex items-center gap-6 text-sm font-medium text-gray-600">
                <a href="#features" className="hover:text-blue-600 transition">Fonctionnalités</a>
                <a href="#plans" className="hover:text-blue-600 transition">Tarifs</a>
                <a href="#faq" className="hover:text-blue-600 transition">FAQ</a>
                <a href="#contact" className="hover:text-blue-600 transition">Contact</a>
              </div>
              <div className="flex items-center gap-2">
                <button onClick={onLogin} className="hidden sm:block text-sm font-semibold text-gray-700 px-3 py-1.5 rounded-lg hover:bg-gray-100 transition">Se connecter</button>
                <button onClick={onSignup} className="hidden sm:block text-sm font-bold text-white px-4 py-1.5 rounded-lg shadow transition hover:opacity-90" style={{background:'linear-gradient(135deg,#21396D,#35A8E0)'}}>Essai gratuit →</button>
                <button onClick={() => setMobileOpen(o => !o)} className="md:hidden w-9 h-9 flex flex-col items-center justify-center gap-1.5 rounded-lg hover:bg-gray-100 transition">
                  <span className={`block w-5 h-0.5 bg-gray-700 transition-transform ${mobileOpen ? 'rotate-45 translate-y-2' : ''}`}/>
                  <span className={`block w-5 h-0.5 bg-gray-700 transition-opacity ${mobileOpen ? 'opacity-0' : ''}`}/>
                  <span className={`block w-5 h-0.5 bg-gray-700 transition-transform ${mobileOpen ? '-rotate-45 -translate-y-2' : ''}`}/>
                </button>
              </div>
            </div>
            {mobileOpen && (
              <div className="md:hidden bg-white border-t border-gray-100 px-4 py-4 flex flex-col gap-3 shadow-lg">
                <a href="#features" onClick={() => setMobileOpen(false)} className="text-sm font-medium text-gray-700 py-2 hover:text-blue-600 transition">Fonctionnalités</a>
                <a href="#plans" onClick={() => setMobileOpen(false)} className="text-sm font-medium text-gray-700 py-2 hover:text-blue-600 transition">Tarifs</a>
                <a href="#faq" onClick={() => setMobileOpen(false)} className="text-sm font-medium text-gray-700 py-2 hover:text-blue-600 transition">FAQ</a>
                <a href="#contact" onClick={() => setMobileOpen(false)} className="text-sm font-medium text-gray-700 py-2 hover:text-blue-600 transition">Contact</a>
                <div className="flex gap-2 pt-2 border-t border-gray-100">
                  <button onClick={() => { setMobileOpen(false); onLogin(); }} className="flex-1 text-sm font-semibold text-gray-700 px-3 py-2.5 rounded-lg border border-gray-200 hover:bg-gray-50 transition">Se connecter</button>
                  <button onClick={() => { setMobileOpen(false); onSignup(); }} className="flex-1 text-sm font-bold text-white px-3 py-2.5 rounded-lg transition hover:opacity-90" style={{background:'linear-gradient(135deg,#21396D,#35A8E0)'}}>Essai gratuit →</button>
                </div>
              </div>
            )}
          </nav>
        );
      })()}"""

if OLD_NAV in content:
    content = content.replace(OLD_NAV, NEW_NAV, 1)
    patches.append("P2: Navbar hamburger mobile ✅")
else:
    patches.append("P2: Navbar — PATTERN NON TROUVÉ ❌")

# P3 — Hero responsive mobile
OLD_HERO = """      <section className="pt-24 pb-20 px-4 text-center" style={{background:'linear-gradient(160deg,#21396D 0%,#35A8E0 55%,#4FC3F7 100%)'}}>
        <div className="max-w-4xl mx-auto">
          <div className="inline-flex items-center gap-2 bg-white/15 text-white text-xs font-semibold px-4 py-2 rounded-full mb-6 backdrop-blur-sm">🚀 Plateforme SaaS · Prêt en 60 secondes</div>
          <h1 className="text-4xl md:text-6xl font-black text-white leading-tight mb-6">Gérez vos cartes cadeaux<br/><span style={{color:'#F7D98D'}}>comme un pro</span></h1>
          <p className="text-blue-100 text-lg md:text-xl max-w-2xl mx-auto mb-8 leading-relaxed">Créez, émettez et validez des cartes cadeaux sécurisées par QR code. Solution multi-boutiques, zéro installation, 100 % en ligne.</p>
          <div className="flex flex-col sm:flex-row gap-3 justify-center">
            <button onClick={onSignup} className="inline-flex items-center justify-center gap-2 bg-white font-black text-lg px-8 py-4 rounded-2xl shadow-xl hover:shadow-2xl transition transform hover:-translate-y-0.5" style={{color:'#21396D'}}>✨ Créer ma boutique gratuitement</button>
            <button onClick={onLogin} className="inline-flex items-center justify-center gap-2 bg-white/15 hover:bg-white/25 text-white font-semibold text-lg px-8 py-4 rounded-2xl backdrop-blur-sm transition">🚀 Se connecter</button>
          </div>
          <p className="text-blue-200/70 text-sm mt-4">Aucune carte bancaire requise · Plan gratuit disponible</p>
        </div>
      </section>"""

NEW_HERO = """      <section className="pt-20 sm:pt-24 pb-16 sm:pb-20 px-4 text-center" style={{background:'linear-gradient(160deg,#21396D 0%,#35A8E0 55%,#4FC3F7 100%)'}}>
        <div className="max-w-4xl mx-auto">
          <div className="inline-flex items-center gap-2 bg-white/15 text-white text-xs font-semibold px-3 sm:px-4 py-2 rounded-full mb-5 sm:mb-6 backdrop-blur-sm">🚀 Plateforme SaaS · Prêt en 60 secondes</div>
          <h1 className="text-3xl sm:text-4xl md:text-6xl font-black text-white leading-tight mb-4 sm:mb-6">Gérez vos cartes cadeaux<br/><span style={{color:'#F7D98D'}}>comme un pro</span></h1>
          <p className="text-blue-100 text-base sm:text-lg md:text-xl max-w-2xl mx-auto mb-7 sm:mb-8 leading-relaxed">Créez, émettez et validez des cartes cadeaux sécurisées par QR code. Solution multi-boutiques, zéro installation, 100 % en ligne.</p>
          <div className="flex flex-col sm:flex-row gap-3 justify-center px-2 sm:px-0">
            <button onClick={onSignup} className="inline-flex items-center justify-center gap-2 bg-white font-black text-base sm:text-lg px-6 sm:px-8 py-3.5 sm:py-4 rounded-2xl shadow-xl hover:shadow-2xl transition transform hover:-translate-y-0.5 active:scale-95" style={{color:'#21396D'}}>✨ Créer ma boutique gratuitement</button>
            <button onClick={onLogin} className="inline-flex items-center justify-center gap-2 bg-white/15 hover:bg-white/25 text-white font-semibold text-base sm:text-lg px-6 sm:px-8 py-3.5 sm:py-4 rounded-2xl backdrop-blur-sm transition active:scale-95">🚀 Se connecter</button>
          </div>
          <p className="text-blue-200/70 text-xs sm:text-sm mt-4">Aucune carte bancaire requise · Plan gratuit disponible</p>
        </div>
      </section>"""

if OLD_HERO in content:
    content = content.replace(OLD_HERO, NEW_HERO, 1)
    patches.append("P3: Hero responsive mobile ✅")
else:
    patches.append("P3: Hero — PATTERN NON TROUVÉ ❌")

# P4 — Features grid
OLD_FEAT_GRID = '          <div className="grid md:grid-cols-3 gap-6">'
NEW_FEAT_GRID = '          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-4 sm:gap-6">'
if OLD_FEAT_GRID in content:
    content = content.replace(OLD_FEAT_GRID, NEW_FEAT_GRID, 1)
    patches.append("P4: Features grid responsive ✅")
else:
    patches.append("P4: Features grid — PATTERN NON TROUVÉ ❌")

# P5 — Pricing scroll mobile
OLD_PRICING = '          <div className="grid md:grid-cols-4 gap-4">'
NEW_PRICING = '          <div className="flex overflow-x-auto gap-4 pb-2 md:grid md:grid-cols-4 md:overflow-visible snap-x snap-mandatory">'
if OLD_PRICING in content:
    content = content.replace(OLD_PRICING, NEW_PRICING, 1)
    patches.append("P5: Pricing scroll mobile ✅")
else:
    patches.append("P5: Pricing grid — PATTERN NON TROUVÉ ❌")

OLD_PRICE_CARD = "                <div key={key} className={'rounded-2xl p-5 border-2 flex flex-col ' + (isPro ? 'border-blue-500 shadow-xl relative' : 'border-gray-200')}>"
NEW_PRICE_CARD = "                <div key={key} className={'rounded-2xl p-5 border-2 flex flex-col flex-shrink-0 w-64 md:w-auto snap-start ' + (isPro ? 'border-blue-500 shadow-xl relative' : 'border-gray-200')}>"
if OLD_PRICE_CARD in content:
    content = content.replace(OLD_PRICE_CARD, NEW_PRICE_CARD, 1)
    patches.append("P5b: Pricing card w-64 mobile snap ✅")
else:
    patches.append("P5b: Pricing card — PATTERN NON TROUVÉ ❌")

# P6 — Contact cards
OLD_CONTACT = '          <div className="grid md:grid-cols-3 gap-4 mb-10">'
NEW_CONTACT = '          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-10">'
if OLD_CONTACT in content:
    content = content.replace(OLD_CONTACT, NEW_CONTACT, 1)
    patches.append("P6: Contact cards 1-col mobile ✅")
else:
    patches.append("P6: Contact cards — PATTERN NON TROUVÉ ❌")

# P7 — Footer 2-col mobile
OLD_FOOTER_GRID = '          <div className="grid md:grid-cols-4 gap-8 mb-8">'
NEW_FOOTER_GRID = '          <div className="grid grid-cols-2 md:grid-cols-4 gap-6 md:gap-8 mb-8">'
if OLD_FOOTER_GRID in content:
    content = content.replace(OLD_FOOTER_GRID, NEW_FOOTER_GRID, 1)
    patches.append("P7: Footer 2-col mobile ✅")
else:
    patches.append("P7: Footer grid — PATTERN NON TROUVÉ ❌")

# P8 — Version v4.2.0
content = re.sub(r'KadoLink v4\.\d+[a-z]?', 'KadoLink v4.2.0', content)
patches.append("P8: version → v4.2.0 ✅")

# Écriture index.html
with open(SRC, "w", encoding="utf-8") as f:
    f.write(content)

# P9 — manifest.json
manifest = {
    "name": "KadoLink — Cartes Cadeaux",
    "short_name": "KadoLink",
    "description": "Plateforme SaaS de gestion de cartes cadeaux sécurisées par QR code",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "orientation": "portrait-primary",
    "theme_color": "#21396D",
    "background_color": "#21396D",
    "lang": "fr",
    "icons": [
        {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}
    ],
    "shortcuts": [
        {"name": "Créer une boutique", "url": "/?page=signup", "description": "Créer un nouveau compte boutique"},
        {"name": "Se connecter", "url": "/?page=login", "description": "Connexion à la plateforme"}
    ],
    "categories": ["business", "finance", "productivity"]
}
with open(MANIFEST, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
patches.append("P9: manifest.json amélioré ✅")

# P10 — sw.js auto-versionné
ts = datetime.now().strftime("%Y%m%d%H%M")
sw_content = f"""// KadoLink Service Worker — v4.2.0 ({ts})
const CACHE = 'kadolink-v4.2.0-{ts}';
const OFFLINE_URL = '/';

const ASSETS = [
  '/',
  '/index.html',
  '/manifest.json',
  'https://unpkg.com/react@18/umd/react.production.min.js',
  'https://unpkg.com/react-dom@18/umd/react-dom.production.min.js',
  'https://unpkg.com/@babel/standalone/babel.min.js',
  'https://cdn.tailwindcss.com',
];

self.addEventListener('install', e => {{
  e.waitUntil(
    caches.open(CACHE).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting())
  );
}});

self.addEventListener('activate', e => {{
  e.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
}});

self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  if (e.request.url.includes('firestore') || e.request.url.includes('firebase') ||
      e.request.url.includes('googleapis')) return;
  e.respondWith(
    caches.match(e.request).then(cached => {{
      if (cached) return cached;
      return fetch(e.request).then(response => {{
        if (response && response.status === 200 && response.type === 'basic') {{
          const clone = response.clone();
          caches.open(CACHE).then(cache => cache.put(e.request, clone));
        }}
        return response;
      }}).catch(() => {{
        if (e.request.destination === 'document') return caches.match(OFFLINE_URL);
      }});
    }})
  );
}});
"""
with open(SW, "w", encoding="utf-8") as f:
    f.write(sw_content)
patches.append("P10: sw.js auto-versionné ✅")

# Résultats
print("\n📋 Résultats patches:")
for p in patches:
    print(f"  {p}")
fails = [p for p in patches if "❌" in p]
print(f"\n{'✅ TOUS OK' if not fails else f'⚠️  {len(fails)} ÉCHEC(S)'}")
print(f"📏 index.html: {len(content)} chars")
if not fails:
    print("\n🚀 firebase deploy --only hosting --project kadolink-b8023")
