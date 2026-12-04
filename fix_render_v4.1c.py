#!/usr/bin/env python3
"""
KadoLink v4.1c — Fix render public pages (showCGU/showLanding manquants)
"""
import sys

FILE = '/home/serge_angora/kadolink/index.html'

try:
    with open(FILE, 'r', encoding='utf-8') as f:
        html = f.read()
    print(f'[OK] {len(html)} chars')
except Exception as e:
    print(f'[ERR] {e}'); sys.exit(1)

# Vérifier l'état actuel
if 'if (showCGU)' in html:
    print('[INFO] showCGU déjà présent dans le render — rien à faire')
    sys.exit(0)

print('[INFO] showCGU absent du render — application du fix...')

# Pattern : l'ancien render public pages (sans showCGU/showLanding)
# On cherche le bloc if (showSignup && !user) return SignupPage
OLD = """  if (showSignup && !user) return (
    <SignupPage onSignupDone={(u) => {
      setShowSignup(false); cleanUrl(); handleLogin(u);
    }} />
  );

  if (!user) return (
    <div className="relative">
      <LoginPage onLogin={handleLogin} />
    </div>
  );"""

NEW = """  if (showCGU) return <CGUPage onBack={() => { setShowCGU(false); cleanUrl(); setShowLanding(true); }} />;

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
  );"""

if OLD in html:
    html = html.replace(OLD, NEW, 1)
    print('  ✅ fix_render_public_pages')
else:
    # Essai avec version sans cleanUrl
    OLD2 = """  if (showSignup && !user) return (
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
  );"""

    if OLD2 in html:
        html = html.replace(OLD2, NEW, 1)
        print('  ✅ fix_render_public_pages (variante v2)')
    else:
        print('  ❌ Pattern non trouvé — dump contexte pour debug:')
        idx = html.find('if (showSignup && !user)')
        if idx != -1:
            print(repr(html[idx:idx+400]))
        else:
            print('  [ERR] showSignup render introuvable')
        sys.exit(1)

with open(FILE, 'w', encoding='utf-8') as f:
    f.write(html)
print(f'\n[OK] {FILE} mis à jour ({len(html)} chars)')
print('\n[NEXT] firebase deploy --only hosting')
