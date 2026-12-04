#!/usr/bin/env python3
"""Diagnostic — vérifier la logique showLanding dans le fichier déployé"""
import sys

FILE = '/home/serge_angora/kadolink/index.html'

try:
    with open(FILE, 'r', encoding='utf-8') as f:
        html = f.read()
    print(f'[OK] {len(html)} chars')
except Exception as e:
    print(f'[ERR] {e}'); sys.exit(1)

# Chercher le bloc showLanding
idx = html.find('showLanding')
if idx == -1:
    print('[ERR] showLanding introuvable')
else:
    print(f'\n=== showLanding (context 600 chars) ===')
    print(repr(html[idx-20:idx+580]))

# Chercher showSignup pour comparer
idx2 = html.find('showSignup, setShowSignup')
if idx2 != -1:
    print(f'\n=== showSignup state init ===')
    print(repr(html[idx2:idx2+300]))

# Chercher le render public pages
idx3 = html.find('if (showCGU)')
if idx3 != -1:
    print(f'\n=== render public pages ===')
    print(repr(html[idx3:idx3+500]))
else:
    print('\n[WARN] "if (showCGU)" introuvable')
