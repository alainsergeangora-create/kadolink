#!/usr/bin/env python3
import re, sys

path = 'index.html'
with open(path, 'r', encoding='utf-8') as f:
    src = f.read()

# P1: Patch universel — remplacer le JSON.parse non sécurisé dans le force-sync init()
# Pattern exact trouvé dans le fichier Cloud Shell
old = "          const firestoreVal = snap.exists ? JSON.parse(snap.data().value || '[]') : [];"
new = "          const _fv = snap.exists ? snap.data().value : []; const firestoreVal = Array.isArray(_fv) ? _fv : (typeof _fv === 'string' ? JSON.parse(_fv || '[]') : []);"

count = src.count(old)
print(f'P1 fix force-sync JSON.parse universel: {count} occurrence(s)')
if count >= 1:
    src = src.replace(old, new)
    print(f'  → {count} patché(s) ✅')
else:
    print('  → SKIP ❌'); sys.exit(1)

# P2: version
old_v = "© 2026 KadoLink v4.4.2 · Powered by Africa Smart Access (ASA)"
new_v = "© 2026 KadoLink v4.4.3 · Powered by Africa Smart Access (ASA)"
count_v = src.count(old_v)
print(f'P2 version: {count_v}')
if count_v >= 1:
    src = src.replace(old_v, new_v)
    print('  → OK ✅')

with open(path, 'w', encoding='utf-8') as f:
    f.write(src)
print('Fichier écrit ✅')
