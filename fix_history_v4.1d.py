#!/usr/bin/env python3
import re, shutil
from datetime import datetime

SRC = "/home/serge_angora/kadolink/index.html"
BAK = f"/home/serge_angora/kadolink/index_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
shutil.copy2(SRC, BAK)
print(f"✅ Backup: {BAK}")

with open(SRC, "r", encoding="utf-8") as f:
    content = f.read()

patches = []

# PATCH 1: cleanUrl() → ajout option pushToHistory
OLD1 = "  const cleanUrl = () => {"
NEW1 = "  const cleanUrl = (pushToHistory = false) => {"
if OLD1 in content:
    content = content.replace(OLD1, NEW1, 1)
    patches.append("P1: cleanUrl signature ✅")
else:
    patches.append("P1: cleanUrl signature — NON TROUVÉ ❌")

# Ajouter pushState dans le corps de cleanUrl
OLD1b = "    window.history.replaceState({}, '', url.toString());\n  };"
NEW1b = """    if (pushToHistory) {
      window.history.pushState({ kadolink: true }, '', url.toString());
    } else {
      window.history.replaceState({}, '', url.toString());
    }
  };"""
if OLD1b in content:
    content = content.replace(OLD1b, NEW1b, 1)
    patches.append("P1b: cleanUrl body pushState ✅")
else:
    patches.append("P1b: cleanUrl body — NON TROUVÉ ❌")

# PATCH 2: LandingPage transitions → cleanUrl(true)
OLD2a = "      onLogin={() => { setShowLanding(false); cleanUrl(); }}"
NEW2a = "      onLogin={() => { setShowLanding(false); cleanUrl(true); }}"
if OLD2a in content:
    content = content.replace(OLD2a, NEW2a, 1)
    patches.append("P2a: onLogin cleanUrl(true) ✅")
else:
    patches.append("P2a: onLogin — NON TROUVÉ ❌")

OLD2b = "      onSignup={() => { setShowLanding(false); setShowSignup(true); cleanUrl(); }}"
NEW2b = "      onSignup={() => { setShowLanding(false); setShowSignup(true); cleanUrl(true); }}"
if OLD2b in content:
    content = content.replace(OLD2b, NEW2b, 1)
    patches.append("P2b: onSignup cleanUrl(true) ✅")
else:
    patches.append("P2b: onSignup — NON TROUVÉ ❌")

# PATCH 3: popstate listener — insérer après le useState showLanding
# La ligne 4927 contient le useState, on insère un useEffect après
OLD3 = "  const cleanUrl = (pushToHistory = false) => {"
NEW3 = """  React.useEffect(() => {
    const handlePopState = () => {
      if (!localStorage.getItem('kado_session')) {
        setShowSignup(false); setShowCGU(false); setShowPrivacy(false); setShowLanding(true);
      }
    };
    window.addEventListener('popstate', handlePopState);
    return () => window.removeEventListener('popstate', handlePopState);
  }, []);

  const cleanUrl = (pushToHistory = false) => {"""
if "popstate" in content:
    patches.append("P3: popstate déjà présent — SKIP ✅")
elif OLD3 in content:
    content = content.replace(OLD3, NEW3, 1)
    patches.append("P3: popstate listener ✅")
else:
    patches.append("P3: popstate — NON TROUVÉ ❌")

# PATCH 4: version
content = re.sub(r'KadoLink v4\.1[a-c]?', 'KadoLink v4.1d', content)
patches.append("P4: version → v4.1d ✅")

with open(SRC, "w", encoding="utf-8") as f:
    f.write(content)

print("\n📋 Résultats:")
for p in patches: print(f"  {p}")
fails = [p for p in patches if "❌" in p]
print(f"\n{'✅ OK — firebase deploy --only hosting' if not fails else '⚠️  PATCHES ÉCHOUÉS'}")
print(f"📏 {len(content)} chars")
