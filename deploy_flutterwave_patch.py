#!/usr/bin/env python3
"""
Script de déploiement du patch KadoLink dans la Cloud Function flutterwaveRouter
Projet source : docupme-62abb
Projet cible  : kadolink-b8023

Usage: python3 deploy_flutterwave_patch.py
"""

import subprocess
import os
import sys
import shutil

# ── Config ──────────────────────────────────────────────────────────────────
DOCUPME_PROJECT  = "docupme-62abb"
KADOLINK_PROJECT = "kadolink-b8023"
FUNCTIONS_DIR    = os.path.expanduser("/home/serge_angora/docupme/functions")
INDEX_JS         = os.path.join(FUNCTIONS_DIR, "index.js")
BACKUP_JS        = os.path.join(FUNCTIONS_DIR, "index.js.bak")

# ── Helpers ──────────────────────────────────────────────────────────────────
def run(cmd, cwd=None, check=True):
    print(f"\n$ {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=False, text=True)
    if check and result.returncode != 0:
        print(f"❌ Erreur (code {result.returncode})")
        sys.exit(result.returncode)
    return result

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# ── Vérifications ────────────────────────────────────────────────────────────
print("=" * 60)
print("  PATCH KadoLink → Cloud Function flutterwaveRouter")
print("=" * 60)

if not os.path.isdir(FUNCTIONS_DIR):
    print(f"❌ Dossier functions introuvable : {FUNCTIONS_DIR}")
    print("   Clone d'abord le repo docupme ou ajuste FUNCTIONS_DIR")
    sys.exit(1)

if not os.path.isfile(INDEX_JS):
    print(f"❌ index.js introuvable : {INDEX_JS}")
    sys.exit(1)

# Backup
shutil.copy2(INDEX_JS, BACKUP_JS)
print(f"✅ Backup créé : {BACKUP_JS}")

# ── Lire index.js ────────────────────────────────────────────────────────────
content = read_file(INDEX_JS)
print(f"✅ index.js lu ({len(content)} caractères)")

# ── Vérifier si déjà patché ──────────────────────────────────────────────────
if "KADOLINK-" in content and "handleKadolinkPayment" in content:
    print("⚠️  Le patch semble déjà appliqué (KADOLINK trouvé dans index.js)")
    print("   Continue quand même pour vérifier l'initialisation de l'app secondaire.")

# ── Bloc 1 : App secondaire KadoLink ────────────────────────────────────────
# À insérer après l'initialisation de l'app principale Firebase Admin

KADOLINK_APP_INIT = """
// ── App secondaire KadoLink (kadolink-b8023) ─────────────────────────────
// Le service account docupme-62abb doit avoir le rôle Firestore Editor
// sur le projet kadolink-b8023 (IAM cross-project)
if (!admin.apps.find(a => a.name === 'kadolink')) {
  admin.initializeApp({
    credential: admin.credential.applicationDefault(),
    projectId:  'kadolink-b8023',
  }, 'kadolink');
}
// ─────────────────────────────────────────────────────────────────────────
"""

# ── Bloc 2 : Fonction handleKadolinkPayment ──────────────────────────────────
HANDLE_KADOLINK_FN = """
// ════════════════════════════════════════════════════════════════
// KadoLink — gestion des paiements
// tx_ref format : KADOLINK-{tenantId}-{planKey}-{timestamp}
// ════════════════════════════════════════════════════════════════
async function handleKadolinkPayment(txRef, data) {
  const parts    = txRef.split('-');
  const tenantId = parts[1];
  const planKey  = parts[2];

  if (!tenantId || !planKey) {
    console.error('[KadoLink] txRef invalide:', txRef);
    return;
  }

  const kadolinkDb = getFirestore(admin.app('kadolink'));

  const now       = new Date();
  const nextMonth = new Date(now);
  nextMonth.setMonth(nextMonth.getMonth() + 1);

  const planPrices = {
    Free: 0, Access: 9900, Regular: 24900, Pro: 49900, Enterprise: null,
  };

  const tenantRef = kadolinkDb.collection('tenants').doc(tenantId);
  await tenantRef.set({
    plan:            planKey,
    planActivatedAt: now.toISOString(),
    planRenewAt:     nextMonth.toISOString(),
    lastTxRef:       txRef,
    updatedAt:       now.toISOString(),
  }, { merge: true });

  const invoiceId = `INV-KL-${tenantId}-${Date.now()}`;
  await kadolinkDb.collection('invoices').doc(invoiceId).set({
    id:          invoiceId,
    tenantId,
    planKey,
    amount:      planPrices[planKey] || 0,
    currency:    'XOF',
    txRef,
    status:      'paid',
    createdAt:   now.toISOString(),
    periodStart: now.toISOString(),
    periodEnd:   nextMonth.toISOString(),
    webhookData: data || null,
  });

  console.log(`[KadoLink] ✅ Plan ${planKey} activé pour tenant ${tenantId} — facture ${invoiceId}`);
}
"""

# ── Bloc 3 : Routage KADOLINK dans le switch/if ──────────────────────────────
KADOLINK_ROUTE = """  } else if (txRef.startsWith('KADOLINK-')) {
    await handleKadolinkPayment(txRef, data);
    return res.status(200).json({ status: 'ok', project: 'kadolink' });
"""

# ── Appliquer le patch ───────────────────────────────────────────────────────
patched = content
errors  = []

# 1. App secondaire — après admin.initializeApp() principale
# On cherche le premier initializeApp() sans nom (app principale)
import re

# Cherche la ligne d'init principale et insère après
init_pattern = r"(admin\.initializeApp\(\)[;,]?\s*\n)"
if re.search(init_pattern, patched):
    if "kadolink" not in patched:
        patched = re.sub(init_pattern, r"\1" + KADOLINK_APP_INIT, patched, count=1)
        print("✅ App secondaire KadoLink injectée")
    else:
        print("ℹ️  App secondaire KadoLink déjà présente")
else:
    # Essai alternatif : cherche admin.initializeApp({...})
    init_pattern2 = r"(admin\.initializeApp\(\{[^}]+\}\)[;,]?\s*\n)"
    if re.search(init_pattern2, patched):
        if "kadolink" not in patched:
            patched = re.sub(init_pattern2, r"\1" + KADOLINK_APP_INIT, patched, count=1)
            print("✅ App secondaire KadoLink injectée (pattern alternatif)")
        else:
            print("ℹ️  App secondaire KadoLink déjà présente")
    else:
        errors.append("⚠️  Impossible de localiser admin.initializeApp() — insertion app secondaire manuelle requise")
        print(errors[-1])

# 2. Fonction handleKadolinkPayment — avant module.exports ou à la fin
if "handleKadolinkPayment" not in patched:
    if "module.exports" in patched:
        patched = patched.replace("module.exports", HANDLE_KADOLINK_FN + "\nmodule.exports", 1)
    else:
        patched = patched + HANDLE_KADOLINK_FN
    print("✅ Fonction handleKadolinkPayment injectée")
else:
    print("ℹ️  handleKadolinkPayment déjà présente")

# 3. Route KADOLINK dans le if/else chain
if "txRef.startsWith('KADOLINK-')" not in patched:
    # Cherche le bloc PRESIO pour insérer après
    presio_pattern = r"(} else if \(txRef\.startsWith\('PRESIO-'\)\) \{[^}]*(?:\{[^}]*\}[^}]*)*\})"
    if re.search(presio_pattern, patched, re.DOTALL):
        patched = re.sub(presio_pattern, r"\1" + "\n" + KADOLINK_ROUTE, patched, count=1)
        print("✅ Route KADOLINK injectée après le bloc PRESIO")
    else:
        # Cherche le else final inconnu
        unknown_pattern = r"(} else \{[^}]*unknown[^}]*\})"
        if re.search(unknown_pattern, patched, re.DOTALL):
            patched = re.sub(unknown_pattern, KADOLINK_ROUTE + r"\1", patched, count=1)
            print("✅ Route KADOLINK injectée avant le else final")
        else:
            errors.append("⚠️  Impossible de localiser le bloc PRESIO ou else final — insertion route manuelle requise")
            print(errors[-1])
else:
    print("ℹ️  Route KADOLINK déjà présente")

# ── Écrire le fichier patché ─────────────────────────────────────────────────
write_file(INDEX_JS, patched)
print(f"\n✅ index.js mis à jour ({len(patched)} caractères)")

# ── Vérification rapide ──────────────────────────────────────────────────────
checks = [
    ("handleKadolinkPayment", "Fonction handleKadolinkPayment"),
    ("KADOLINK-",             "Route KADOLINK"),
    ("kadolink-b8023",        "Référence projet kadolink-b8023"),
]
print("\n── Vérification du patch ───────────────────────────────")
all_ok = True
for token, label in checks:
    ok = token in patched
    print(f"  {'✅' if ok else '❌'} {label}")
    if not ok:
        all_ok = False

if errors:
    print("\n── Avertissements ──────────────────────────────────────")
    for e in errors:
        print(f"  {e}")

# ── Déploiement ──────────────────────────────────────────────────────────────
if not all_ok:
    print("\n❌ Patch incomplet — déploiement annulé. Vérifie index.js manuellement.")
    sys.exit(1)

print("\n── Déploiement de la Cloud Function ────────────────────")
run(f"gcloud config set project {DOCUPME_PROJECT}")
run(
    "firebase deploy --only functions:flutterwaveRouter",
    cwd=os.path.dirname(FUNCTIONS_DIR)  # dossier parent du functions/
)

print("\n" + "=" * 60)
print("  ✅ PATCH DÉPLOYÉ AVEC SUCCÈS")
print(f"  Projet  : {DOCUPME_PROJECT}")
print(f"  Fonction: flutterwaveRouter")
print(f"  Cible   : {KADOLINK_PROJECT}")
print("=" * 60)
print("\n⚠️  N'oublie pas d'accorder le rôle IAM cross-project :")
print(f"  Service account de {DOCUPME_PROJECT} → Rôle 'Cloud Datastore User'")
print(f"  sur le projet {KADOLINK_PROJECT}")
print("\nCommande IAM (si pas encore fait) :")
print(f"  gcloud iam service-accounts list --project={DOCUPME_PROJECT} --format='value(email)' --filter='displayName:firebase-adminsdk'")
print(f"  # Copie l'email du SA ci-dessus, puis :")
print(f"  gcloud projects add-iam-policy-binding {KADOLINK_PROJECT} \\")
print(f"    --member='serviceAccount:<SA_EMAIL>' \\")
print(f"    --role='roles/datastore.user'")
