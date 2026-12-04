#!/usr/bin/env python3
"""
KadoLink — Landing Page Pro + CGU + Confidentialité + FAQ + Fix console — v4.1
Patches universels appliqués sur Cloud Shell.
"""
import sys

FILE = '/home/serge_angora/kadolink/index.html'

try:
    with open(FILE, 'r', encoding='utf-8') as f:
        html = f.read()
    print(f'[OK] Fichier chargé — {len(html)} chars')
except Exception as e:
    print(f'[ERR] Lecture: {e}'); sys.exit(1)

ok_list = []
fail_list = []

def apply(label, old, new):
    global html
    if old in html:
        html = html.replace(old, new, 1)
        ok_list.append(label)
        print(f'  ✅ {label}')
    else:
        fail_list.append(label)
        print(f'  ❌ {label} — PATTERN NON TROUVÉ')

# ─────────────────────────────────────────────────────────────────
# P1 — Mise à jour APP_FOOTER avec liens CGU et Confidentialité
# ─────────────────────────────────────────────────────────────────
apply('app_footer',
"""const APP_FOOTER = '© 2026 KadoLink v3.9.2 · Powered by Africa Smart Access (ASA)';""",
"""const APP_FOOTER = '© 2026 KadoLink v4.0 · Powered by Africa Smart Access (ASA)';
const APP_FOOTER_JSX = () => (
  <div className="text-center text-xs text-blue-200/50 space-y-1">
    <div>{APP_FOOTER}</div>
    <div className="flex items-center justify-center gap-3">
      <a href="?page=cgu" className="hover:text-white/70 underline underline-offset-2 transition">CGU</a>
      <span>·</span>
      <a href="?page=privacy" className="hover:text-white/70 underline underline-offset-2 transition">Politique de confidentialité</a>
    </div>
  </div>
);""")

# ─────────────────────────────────────────────────────────────────
# P2 — LandingPage + CGUPage + PrivacyPage (avant LoginPage)
# ─────────────────────────────────────────────────────────────────
apply('landing_cgu_privacy',
"""// ════════════════════════════════════════════════════════════════
// LOGIN PAGE
// ════════════════════════════════════════════════════════════════
const LoginPage = ({ onLogin }) => {""",
"""// ════════════════════════════════════════════════════════════════
// LANDING PAGE PROFESSIONNELLE
// ════════════════════════════════════════════════════════════════
const LandingPage = ({ onLogin, onSignup }) => {
  const plans = Object.entries(PLANS).filter(([k]) => k !== 'Enterprise');
  const faq = [
    { q: "Comment créer ma boutique ?", a: "Cliquez sur « Créer une boutique gratuite », remplissez votre nom de boutique, email et PIN. En moins de 60 secondes votre espace est actif." },
    { q: "Puis-je essayer gratuitement ?", a: "Oui. Le plan Free est sans limite de durée. Il vous permet de créer jusqu'à 50 cartes et 2 lots pour tester la plateforme sans engagement." },
    { q: "Comment fonctionne la validation des cartes ?", a: "Chaque carte porte un QR code unique signé cryptographiquement. Vos agents scannent la carte sur smartphone — même sans connexion — et la transaction est enregistrée dès que le réseau est disponible." },
    { q: "Mes données sont-elles sécurisées ?", a: "Oui. Les données sont hébergées sur Firebase (Google Cloud), isolées par tenant, et les QR codes sont protégés par HMAC-SHA256. Aucun accès croisé entre boutiques n'est possible." },
    { q: "Comment passer à un plan supérieur ?", a: "Depuis votre tableau de bord, rendez-vous sur « Mon Plan » et choisissez l'offre souhaitée. Le paiement se fait en ligne via Flutterwave (carte bancaire, Mobile Money)." },
    { q: "Puis-je personnaliser les cartes à mes couleurs ?", a: "Oui. Dans les paramètres de votre boutique vous pouvez uploader votre logo, choisir vos couleurs, et voir un aperçu live de vos cartes avant génération." },
    { q: "Que se passe-t-il si mon plan expire ?", a: "Votre tableau de bord reste accessible et vos cartes déjà émises continuent d'être scannable. Seule la création de nouveaux lots est suspendue jusqu'au renouvellement." },
    { q: "Avez-vous une offre pour les grandes entreprises ?", a: "Oui. L'offre Enterprise est sur mesure : cartes illimitées, utilisateurs illimités, intégration API, accompagnement dédié. Contactez-nous au +225 07 20 76 63 78." },
  ];

  return (
    <div className="min-h-screen bg-white">
      {/* ── NAVBAR ── */}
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
            <button onClick={onLogin} className="text-sm font-semibold text-gray-700 px-3 py-1.5 rounded-lg hover:bg-gray-100 transition">
              Se connecter
            </button>
            <button onClick={onSignup}
              className="text-sm font-bold text-white px-4 py-1.5 rounded-lg shadow transition hover:opacity-90"
              style={{background:'linear-gradient(135deg,#21396D,#35A8E0)'}}>
              Essai gratuit →
            </button>
          </div>
        </div>
      </nav>

      {/* ── HERO ── */}
      <section className="pt-24 pb-20 px-4 text-center"
        style={{background:'linear-gradient(160deg,#21396D 0%,#35A8E0 55%,#4FC3F7 100%)'}}>
        <div className="max-w-4xl mx-auto">
          <div className="inline-flex items-center gap-2 bg-white/15 text-white text-xs font-semibold px-4 py-2 rounded-full mb-6 backdrop-blur-sm">
            🚀 Plateforme SaaS · Prêt en 60 secondes
          </div>
          <h1 className="text-4xl md:text-6xl font-black text-white leading-tight mb-6">
            Gérez vos cartes cadeaux<br/>
            <span style={{color:'#F7D98D'}}>comme un pro</span>
          </h1>
          <p className="text-blue-100 text-lg md:text-xl max-w-2xl mx-auto mb-8 leading-relaxed">
            Créez, émettez et validez des cartes cadeaux sécurisées par QR code.
            Solution multi-boutiques, zéro installation, 100 % en ligne.
          </p>
          <div className="flex flex-col sm:flex-row gap-3 justify-center">
            <button onClick={onSignup}
              className="inline-flex items-center justify-center gap-2 bg-white font-black text-lg px-8 py-4 rounded-2xl shadow-xl hover:shadow-2xl transition transform hover:-translate-y-0.5"
              style={{color:'#21396D'}}>
              ✨ Créer ma boutique gratuitement
            </button>
            <button onClick={onLogin}
              className="inline-flex items-center justify-center gap-2 bg-white/15 hover:bg-white/25 text-white font-semibold text-lg px-8 py-4 rounded-2xl backdrop-blur-sm transition">
              🚀 Se connecter
            </button>
          </div>
          <p className="text-blue-200/70 text-sm mt-4">Aucune carte bancaire requise · Plan gratuit disponible</p>
        </div>
      </section>

      {/* ── CHIFFRES CLÉS ── */}
      <section className="py-10 bg-white border-b border-gray-100">
        <div className="max-w-5xl mx-auto px-4 grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
          {[
            { n: "50k+", l: "Cartes émises" },
            { n: "< 60s", l: "Activation boutique" },
            { n: "99.9%", l: "Disponibilité" },
            { n: "5 plans", l: "Du Free à l'Enterprise" },
          ].map(({n,l}) => (
            <div key={l}>
              <div className="text-3xl font-black" style={{color:'#21396D'}}>{n}</div>
              <div className="text-sm text-gray-500 mt-1">{l}</div>
            </div>
          ))}
        </div>
      </section>

      {/* ── FONCTIONNALITÉS ── */}
      <section id="features" className="py-20 px-4 bg-gray-50">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-black text-gray-900 mb-4">Tout ce dont vous avez besoin</h2>
            <p className="text-gray-500 text-lg max-w-xl mx-auto">Une plateforme complète pour émettre, suivre et valider vos cartes cadeaux en toute sécurité.</p>
          </div>
          <div className="grid md:grid-cols-3 gap-6">
            {[
              { emoji:"🎁", title:"Génération de lots", desc:"Créez des lots numérotés de cartes cadeaux en quelques clics. Export PDF/PNG/JPEG instantané pour impression." },
              { emoji:"📱", title:"Scan QR hors-ligne", desc:"Vos agents valident les cartes même sans connexion. Synchronisation automatique dès que le réseau revient." },
              { emoji:"🔐", title:"Sécurité HMAC-SHA256", desc:"Chaque QR code est signé cryptographiquement. Zéro risque de contrefaçon ou de double utilisation." },
              { emoji:"📊", title:"Dashboard en temps réel", desc:"Suivez les stocks, les scans, les alertes de seuil et les statistiques par lot depuis un seul tableau de bord." },
              { emoji:"🎨", title:"Branding personnalisé", desc:"Uploadez votre logo, choisissez vos couleurs. Vos cartes sont à l'image de votre boutique." },
              { emoji:"👥", title:"Multi-utilisateurs", desc:"Créez des comptes Admin, Agent terrain et Partenaire commercial avec des droits distincts." },
              { emoji:"💳", title:"Paiement intégré", desc:"Flutterwave intégré pour activer ou renouveler votre abonnement directement depuis la plateforme." },
              { emoji:"🌍", title:"Multi-boutiques", desc:"Gérez plusieurs enseignes depuis un seul compte Super Admin. Données strictement isolées." },
              { emoji:"📅", title:"Expiration gérée", desc:"Définissez des dates d'expiration par lot. Rappels automatiques avant la fin de validité." },
            ].map(({emoji,title,desc}) => (
              <div key={title} className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100 hover:shadow-md transition">
                <div className="text-3xl mb-3">{emoji}</div>
                <h3 className="font-bold text-gray-900 mb-2">{title}</h3>
                <p className="text-gray-500 text-sm leading-relaxed">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── PLANS ── */}
      <section id="plans" className="py-20 px-4 bg-white">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-black text-gray-900 mb-4">Des offres pour chaque besoin</h2>
            <p className="text-gray-500 text-lg">Commencez gratuitement, évoluez sans contrainte.</p>
          </div>
          <div className="grid md:grid-cols-4 gap-4">
            {plans.map(([key, p]) => {
              const isPro = key === 'Pro';
              return (
                <div key={key}
                  className={'rounded-2xl p-5 border-2 flex flex-col ' + (isPro ? 'border-blue-500 shadow-xl relative' : 'border-gray-200')}>
                  {isPro && <div className="absolute -top-3 left-1/2 -translate-x-1/2 bg-blue-500 text-white text-xs font-bold px-3 py-1 rounded-full whitespace-nowrap">⭐ Populaire</div>}
                  <div className="text-3xl mb-2">{p.emoji}</div>
                  <div className="font-black text-lg text-gray-900">{p.label}</div>
                  <div className="text-2xl font-black mt-2 mb-1" style={{color:'#21396D'}}>
                    {p.price === 0 ? 'Gratuit' : (p.price/1000).toFixed(0) + 'k'}
                    {p.price > 0 && <span className="text-sm font-normal text-gray-400"> FCFA/mois</span>}
                  </div>
                  <ul className="text-xs text-gray-500 space-y-1 mt-3 mb-5 flex-1">
                    <li>✓ {p.maxCards ? p.maxCards.toLocaleString() + ' cartes max' : 'Cartes illimitées'}</li>
                    <li>✓ {p.maxLots ? p.maxLots + ' lots max' : 'Lots illimités'}</li>
                    <li>✓ {p.maxUsers ? p.maxUsers + ' utilisateurs' : 'Utilisateurs illimités'}</li>
                    {p.stats && <li>✓ Statistiques avancées</li>}
                  </ul>
                  <button onClick={onSignup}
                    className={'w-full py-2 rounded-xl font-bold text-sm transition ' + (isPro ? 'text-white hover:opacity-90' : 'border-2 border-gray-200 text-gray-700 hover:border-blue-400 hover:text-blue-600')}
                    style={isPro ? {background:'linear-gradient(135deg,#21396D,#35A8E0)'} : {}}>
                    {p.price === 0 ? 'Commencer' : 'Choisir ce plan'}
                  </button>
                </div>
              );
            })}
          </div>
          <p className="text-center text-sm text-gray-400 mt-6">
            Besoin d'une offre Enterprise sur mesure ? <button onClick={() => { window.location.href='#contact'; }} className="text-blue-600 font-semibold hover:underline">Contactez-nous</button>
          </p>
        </div>
      </section>

      {/* ── FAQ ── */}
      <section id="faq" className="py-20 px-4 bg-gray-50">
        <div className="max-w-3xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-black text-gray-900 mb-4">Questions fréquentes</h2>
          </div>
          <div className="space-y-3">
            {faq.map(({q,a}, i) => (
              <details key={i} className="bg-white rounded-2xl border border-gray-100 shadow-sm group">
                <summary className="px-6 py-4 font-semibold text-gray-800 cursor-pointer list-none flex items-center justify-between gap-3 hover:text-blue-600 transition">
                  <span>{q}</span>
                  <span className="text-gray-400 group-open:rotate-180 transition-transform text-lg flex-shrink-0">▾</span>
                </summary>
                <div className="px-6 pb-4 text-sm text-gray-600 leading-relaxed border-t border-gray-50 pt-3">{a}</div>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ── CONTACT ── */}
      <section id="contact" className="py-20 px-4"
        style={{background:'linear-gradient(135deg,#21396D 0%,#35A8E0 100%)'}}>
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-3xl md:text-4xl font-black text-white mb-4">Parlons de votre projet</h2>
          <p className="text-blue-200 text-lg mb-10 max-w-xl mx-auto">Notre équipe est disponible pour vous accompagner dans la mise en place de votre solution cartes cadeaux.</p>
          <div className="grid md:grid-cols-3 gap-4 mb-10">
            {[
              { emoji:"📞", label:"Téléphone", val:"+225 07 20 76 63 78", href:"tel:+2250720766378" },
              { emoji:"📧", label:"Commercial", val:"infos@kadolink.shop", href:"mailto:infos@kadolink.shop" },
              { emoji:"💬", label:"Support", val:"support@kadolink.shop", href:"mailto:support@kadolink.shop" },
            ].map(({emoji,label,val,href}) => (
              <a key={label} href={href}
                className="bg-white/15 hover:bg-white/25 backdrop-blur-sm rounded-2xl p-5 text-white transition group">
                <div className="text-3xl mb-2">{emoji}</div>
                <div className="text-xs text-blue-200 uppercase tracking-wide font-semibold mb-1">{label}</div>
                <div className="font-bold group-hover:underline">{val}</div>
              </a>
            ))}
          </div>
          <button onClick={onSignup}
            className="inline-flex items-center gap-2 bg-white font-black text-lg px-10 py-4 rounded-2xl shadow-xl hover:shadow-2xl transition transform hover:-translate-y-0.5"
            style={{color:'#21396D'}}>
            ✨ Créer ma boutique gratuitement
          </button>
        </div>
      </section>

      {/* ── FOOTER ── */}
      <footer className="bg-gray-900 text-gray-400 py-10 px-4">
        <div className="max-w-6xl mx-auto">
          <div className="grid md:grid-cols-4 gap-8 mb-8">
            <div>
              <div className="flex items-center gap-2 mb-3">
                <span className="text-xl">🎁</span>
                <span className="font-black text-white text-lg">Kado<span style={{color:'#35A8E0'}}>Link</span></span>
              </div>
              <p className="text-xs leading-relaxed">Plateforme SaaS de gestion de cartes cadeaux sécurisées. Propulsé par Africa Smart Access (ASA).</p>
            </div>
            <div>
              <h4 className="text-white font-bold mb-3 text-sm">Produit</h4>
              <ul className="text-xs space-y-2">
                <li><a href="#features" className="hover:text-white transition">Fonctionnalités</a></li>
                <li><a href="#plans" className="hover:text-white transition">Tarifs</a></li>
                <li><a href="#faq" className="hover:text-white transition">FAQ</a></li>
              </ul>
            </div>
            <div>
              <h4 className="text-white font-bold mb-3 text-sm">Légal</h4>
              <ul className="text-xs space-y-2">
                <li><a href="?page=cgu" className="hover:text-white transition">CGU</a></li>
                <li><a href="?page=privacy" className="hover:text-white transition">Politique de confidentialité</a></li>
              </ul>
            </div>
            <div>
              <h4 className="text-white font-bold mb-3 text-sm">Contact</h4>
              <ul className="text-xs space-y-2">
                <li><a href="tel:+2250720766378" className="hover:text-white transition">+225 07 20 76 63 78</a></li>
                <li><a href="mailto:infos@kadolink.shop" className="hover:text-white transition">infos@kadolink.shop</a></li>
                <li><a href="mailto:contact@kadolink.shop" className="hover:text-white transition">contact@kadolink.shop</a></li>
                <li><a href="mailto:support@kadolink.shop" className="hover:text-white transition">support@kadolink.shop</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-800 pt-6 flex flex-col md:flex-row items-center justify-between gap-3 text-xs">
            <span>© 2026 KadoLink v4.0 · Powered by Africa Smart Access (ASA)</span>
            <div className="flex gap-4">
              <a href="?page=cgu" className="hover:text-white transition">CGU</a>
              <a href="?page=privacy" className="hover:text-white transition">Confidentialité</a>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
};

// ════════════════════════════════════════════════════════════════
// CGU PAGE
// ════════════════════════════════════════════════════════════════
const CGUPage = ({ onBack }) => (
  <div className="min-h-screen bg-gray-50">
    <div className="sticky top-0 z-10 bg-white border-b border-gray-100 shadow-sm px-4 py-3 flex items-center gap-3">
      <button onClick={onBack} className="text-blue-600 font-semibold text-sm hover:underline">← Retour</button>
      <span className="font-bold text-gray-800">Conditions Générales d'Utilisation</span>
    </div>
    <div className="max-w-3xl mx-auto px-4 py-10 prose prose-sm text-gray-700 space-y-6">
      <h1 className="text-2xl font-black text-gray-900">Conditions Générales d'Utilisation — KadoLink</h1>
      <p className="text-sm text-gray-500">Dernière mise à jour : Décembre 2026</p>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">1. Objet</h2>
        <p>Les présentes Conditions Générales d'Utilisation (CGU) définissent les modalités d'accès et d'utilisation de la plateforme KadoLink, service SaaS de gestion de cartes cadeaux édité par Africa Smart Access (ASA), société domiciliée à Abidjan, Côte d'Ivoire.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">2. Accès au service</h2>
        <p>L'accès à KadoLink est réservé aux professionnels (commerçants, enseignes, réseaux de distribution) disposant d'un compte actif. Chaque tenant (boutique) est identifié par un identifiant unique et dispose d'un espace de données strictement isolé.</p>
        <p className="mt-2">L'inscription est possible via le formulaire disponible sur <strong>kadolink.shop/?page=signup</strong>. L'utilisateur s'engage à fournir des informations exactes et à maintenir ses identifiants de connexion confidentiels.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">3. Plans d'abonnement</h2>
        <p>KadoLink propose plusieurs formules d'abonnement mensuel (Free, Access, Regular, Pro, Enterprise). Les tarifs sont affichés en FCFA et peuvent évoluer avec un préavis de 30 jours. Le plan Free est sans engagement et sans limite de durée dans les limites de quotas définis.</p>
        <p className="mt-2">Les paiements sont effectués via la passerelle Flutterwave. Tout abonnement payé est non remboursable sauf disposition contraire de la réglementation applicable.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">4. Utilisation des cartes cadeaux</h2>
        <p>Les cartes cadeaux générées sur KadoLink sont à usage unique. Toute tentative de duplication, de falsification ou de réutilisation frauduleuse d'un QR code est strictement interdite et peut donner lieu à des poursuites judiciaires.</p>
        <p className="mt-2">ASA ne saurait être tenu responsable d'une mauvaise utilisation des cartes par les bénéficiaires finaux ou des agents de validation.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">5. Disponibilité et maintenance</h2>
        <p>ASA s'engage à maintenir la disponibilité de KadoLink à hauteur de 99,5 % par mois. Des interruptions planifiées de maintenance peuvent survenir, annoncées avec un préavis de 24 h minimum sauf urgence.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">6. Propriété intellectuelle</h2>
        <p>L'ensemble des éléments constituant KadoLink (interface, code source, marque, logo) est la propriété exclusive d'Africa Smart Access. Toute reproduction, copie ou exploitation sans autorisation préalable est interdite.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">7. Responsabilités</h2>
        <p>ASA ne peut être tenu responsable des dommages directs ou indirects résultant d'une utilisation incorrecte du service, d'une perte de connexion, ou d'une interruption imprévue du service. L'utilisateur est seul responsable de la gestion de ses lots de cartes et de la formation de ses agents.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">8. Résiliation</h2>
        <p>L'utilisateur peut résilier son compte à tout moment depuis les paramètres de son espace. ASA se réserve le droit de suspendre ou supprimer tout compte en cas de violation des présentes CGU.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">9. Droit applicable</h2>
        <p>Les présentes CGU sont soumises au droit ivoirien. En cas de litige, les parties rechercheront une solution amiable avant tout recours judiciaire. À défaut, les tribunaux compétents d'Abidjan seront saisis.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">10. Contact</h2>
        <p>Pour toute question relative aux présentes CGU : <a href="mailto:contact@kadolink.shop" className="text-blue-600 hover:underline">contact@kadolink.shop</a> · +225 07 20 76 63 78</p>
      </section>
    </div>
    <div className="text-center py-6 text-xs text-gray-400">© 2026 KadoLink · Powered by Africa Smart Access (ASA)</div>
  </div>
);

// ════════════════════════════════════════════════════════════════
// POLITIQUE DE CONFIDENTIALITÉ
// ════════════════════════════════════════════════════════════════
const PrivacyPage = ({ onBack }) => (
  <div className="min-h-screen bg-gray-50">
    <div className="sticky top-0 z-10 bg-white border-b border-gray-100 shadow-sm px-4 py-3 flex items-center gap-3">
      <button onClick={onBack} className="text-blue-600 font-semibold text-sm hover:underline">← Retour</button>
      <span className="font-bold text-gray-800">Politique de Confidentialité</span>
    </div>
    <div className="max-w-3xl mx-auto px-4 py-10 text-gray-700 space-y-6">
      <h1 className="text-2xl font-black text-gray-900">Politique de Confidentialité — KadoLink</h1>
      <p className="text-sm text-gray-500">Dernière mise à jour : Décembre 2026</p>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">1. Responsable du traitement</h2>
        <p>Africa Smart Access (ASA) — Abidjan, Côte d'Ivoire — est responsable du traitement des données collectées via la plateforme KadoLink.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">2. Données collectées</h2>
        <p>Lors de la création de votre compte, nous collectons :</p>
        <ul className="list-disc list-inside mt-2 space-y-1 text-sm">
          <li>Nom de la boutique et identifiant unique tenant</li>
          <li>Adresse email de l'administrateur</li>
          <li>Données d'utilisation (lots créés, scans effectués, statistiques d'activité)</li>
          <li>Informations de paiement (traitées exclusivement par Flutterwave — ASA ne stocke aucune donnée bancaire)</li>
        </ul>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">3. Finalités du traitement</h2>
        <ul className="list-disc list-inside space-y-1 text-sm">
          <li>Fourniture et amélioration du service KadoLink</li>
          <li>Gestion des abonnements et de la facturation</li>
          <li>Support client et résolution d'incidents</li>
          <li>Envoi de communications liées au service (alertes, renouvellements)</li>
        </ul>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">4. Hébergement et sécurité</h2>
        <p>Les données sont hébergées sur <strong>Firebase / Google Cloud Platform</strong> (serveurs Europe). L'accès aux données est strictement isolé par tenant (espace boutique). Les QR codes sont protégés par une signature HMAC-SHA256.</p>
        <p className="mt-2">Nous appliquons des mesures techniques et organisationnelles appropriées pour protéger vos données contre tout accès non autorisé, perte ou destruction.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">5. Conservation des données</h2>
        <p>Les données sont conservées pendant la durée de vie du compte, plus 12 mois après résiliation. Les logs de scan sont conservés 24 mois pour des raisons d'audit.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">6. Partage de données</h2>
        <p>Nous ne vendons jamais vos données. Elles peuvent être partagées uniquement avec :</p>
        <ul className="list-disc list-inside mt-2 space-y-1 text-sm">
          <li><strong>Flutterwave</strong> : pour le traitement des paiements</li>
          <li><strong>Google Firebase</strong> : pour l'hébergement et l'authentification</li>
          <li>Les autorités compétentes si la loi l'exige</li>
        </ul>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">7. Vos droits</h2>
        <p>Conformément à la réglementation applicable, vous disposez des droits suivants :</p>
        <ul className="list-disc list-inside mt-2 space-y-1 text-sm">
          <li>Droit d'accès à vos données personnelles</li>
          <li>Droit de rectification des informations inexactes</li>
          <li>Droit à l'effacement (« droit à l'oubli »)</li>
          <li>Droit à la portabilité de vos données</li>
          <li>Droit d'opposition au traitement</li>
        </ul>
        <p className="mt-2">Pour exercer ces droits : <a href="mailto:privacy@kadolink.shop" className="text-blue-600 hover:underline">contact@kadolink.shop</a></p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">8. Cookies</h2>
        <p>KadoLink utilise le stockage local (<code>localStorage</code>) uniquement pour maintenir votre session de connexion. Aucun cookie publicitaire ou de tracking tiers n'est utilisé.</p>
      </section>

      <section>
        <h2 className="text-lg font-bold text-gray-800 mt-6 mb-2">9. Contact</h2>
        <p>Pour toute question relative à la présente politique : <a href="mailto:contact@kadolink.shop" className="text-blue-600 hover:underline">contact@kadolink.shop</a> · +225 07 20 76 63 78</p>
      </section>
    </div>
    <div className="text-center py-6 text-xs text-gray-400">© 2026 KadoLink · Powered by Africa Smart Access (ASA)</div>
  </div>
);

// ════════════════════════════════════════════════════════════════
// LOGIN PAGE
// ════════════════════════════════════════════════════════════════
const LoginPage = ({ onLogin }) => {""")

# ─────────────────────────────────────────────────────────────────
# P3 — Remplacer APP_FOOTER simple par APP_FOOTER_JSX dans LoginPage footer
# ─────────────────────────────────────────────────────────────────
apply('login_footer_jsx',
"""      <p className="text-blue-200/50 text-xs mt-6">{APP_FOOTER}</p>
    </div>
  );
};

// ════════════════════════════════════════════════════════════════
// CHANGE PIN PAGE""",
"""      <APP_FOOTER_JSX />
    </div>
  );
};

// ════════════════════════════════════════════════════════════════
// CHANGE PIN PAGE""")

# ─────────────────────────────────────────────────────────────────
# P4 — Bouton "Créer une boutique gratuite" + lien landing dans LoginPage hero
#      Remplace la version sans landing
# ─────────────────────────────────────────────────────────────────
apply('login_hero_buttons',
"""        <p className="text-blue-200 text-sm mt-2">Plateforme de gestion des cartes cadeaux</p>
        {!FB_READY && (""",
"""        <p className="text-blue-200 text-sm mt-2">Plateforme de gestion des cartes cadeaux</p>
        <div className="mt-3 flex flex-col sm:flex-row items-center justify-center gap-2">
          <a href="?page=landing" className="inline-block bg-white/15 hover:bg-white/25 text-white text-xs font-semibold px-4 py-2 rounded-full transition">
            🌐 Découvrir KadoLink
          </a>
          <a href="?page=signup" className="inline-block bg-white/20 hover:bg-white/30 text-white text-xs font-semibold px-4 py-2 rounded-full transition">
            ✨ Créer une boutique gratuite
          </a>
        </div>
        {!FB_READY && (""")

# ─────────────────────────────────────────────────────────────────
# P5 — Fix autocomplete sur inputs password du SignupPage
#      (fix erreur console DOM)
# ─────────────────────────────────────────────────────────────────
apply('fix_autocomplete_pin',
"""              <input type="password" value={form.pin} maxLength={8} onChange={e=>setForm({...form,pin:e.target.value})}
                placeholder="4–8 chiffres"
                className="w-full border border-gray-300 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400" />""",
"""              <input type="password" autoComplete="new-password" value={form.pin} maxLength={8} onChange={e=>setForm({...form,pin:e.target.value})}
                placeholder="4–8 chiffres"
                className="w-full border border-gray-300 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400" />""")

apply('fix_autocomplete_pin2',
"""              <input type="password" value={form.pin2} maxLength={8} onChange={e=>setForm({...form,pin2:e.target.value})}
                placeholder="••••••"
                className="w-full border border-gray-300 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400" />""",
"""              <input type="password" autoComplete="new-password" value={form.pin2} maxLength={8} onChange={e=>setForm({...form,pin2:e.target.value})}
                placeholder="••••••"
                className="w-full border border-gray-300 rounded-lg px-3 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400" />""")

# ─────────────────────────────────────────────────────────────────
# P6 — Routing showLanding / showCGU / showPrivacy dans App
#      Ajouté après le showSignup state existant
# ─────────────────────────────────────────────────────────────────
apply('app_routing_states',
"""  const [showSignup, setShowSignup] = React.useState(() => {
    const p = new URLSearchParams(window.location.search);
    return p.get('page') === 'signup' || p.get('signup') === '1';
  });

  // Vérifier URL params pour vérification publique""",
"""  const [showSignup, setShowSignup] = React.useState(() => {
    const p = new URLSearchParams(window.location.search);
    return p.get('page') === 'signup' || p.get('signup') === '1';
  });

  const [showLanding, setShowLanding] = React.useState(() => {
    const p = new URLSearchParams(window.location.search);
    return p.get('page') === 'landing' || (!p.get('page') && !p.get('signup') && !p.get('verify') && !localStorage.getItem('kado_session'));
  });

  const [showCGU, setShowCGU] = React.useState(() => {
    return new URLSearchParams(window.location.search).get('page') === 'cgu';
  });

  const [showPrivacy, setShowPrivacy] = React.useState(() => {
    return new URLSearchParams(window.location.search).get('page') === 'privacy';
  });

  const cleanUrl = () => {
    const url = new URL(window.location.href);
    url.searchParams.delete('page'); url.searchParams.delete('signup');
    window.history.replaceState({}, '', url.toString());
  };

  // Vérifier URL params pour vérification publique""")

# ─────────────────────────────────────────────────────────────────
# P7 — Afficher LandingPage / CGUPage / PrivacyPage dans App render
#      Remplace le bloc signup+login existant
# ─────────────────────────────────────────────────────────────────
apply('app_render_public_pages',
"""  if (showSignup && !user) return (
    <SignupPage onSignupDone={(u) => {
      setShowSignup(false);
      const url = new URL(window.location.href);
      url.searchParams.delete('page'); url.searchParams.delete('signup');
      window.history.replaceState({}, '', url.toString());
      handleLogin(u);
    }} />
  );

  if (!user) return (
    <div className="relative">
      <LoginPage onLogin={handleLogin} />
    </div>
  );""",
"""  if (showCGU) return <CGUPage onBack={() => { setShowCGU(false); cleanUrl(); setShowLanding(true); }} />;

  if (showPrivacy) return <PrivacyPage onBack={() => { setShowPrivacy(false); cleanUrl(); setShowLanding(true); }} />;

  if (showSignup && !user) return (
    <SignupPage onSignupDone={(u) => {
      setShowSignup(false); cleanUrl(); handleLogin(u);
    }} />
  );

  if (showLanding && !user) return (
    <LandingPage
      onLogin={() => { setShowLanding(false); cleanUrl(); }}
      onSignup={() => { setShowLanding(false); setShowSignup(true); cleanUrl(); }}
    />
  );

  if (!user) return (
    <div className="relative">
      <LoginPage onLogin={handleLogin} />
    </div>
  );""")

# ─────────────────────────────────────────────────────────────────
# RÉSULTAT
# ─────────────────────────────────────────────────────────────────
print(f'\n=== BILAN ({len(ok_list)} OK / {len(fail_list)} FAIL) ===')
if fail_list:
    print(f'[WARN] Patches échoués: {fail_list}')
    print('[WARN] Le fichier NE sera PAS écrit.')
    sys.exit(1)

with open(FILE, 'w', encoding='utf-8') as f:
    f.write(html)
print(f'\n[OK] {FILE} mis à jour ({len(html)} chars)')
print('\n[NEXT] cd /home/serge_angora/kadolink && firebase deploy --only hosting')
