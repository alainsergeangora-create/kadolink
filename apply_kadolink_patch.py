#!/usr/bin/env python3
"""
Patch direct sur lib/webhook/router.js (fichier compilé)
Ajoute handleKadolink() et le case KADOLINK- dans le routeur.
"""
import os, sys, re

ROUTER_JS = os.path.expanduser("~/docupme/functions/lib/webhook/router.js")

if not os.path.exists(ROUTER_JS):
    print(f"ERREUR: fichier introuvable : {ROUTER_JS}")
    sys.exit(1)

with open(ROUTER_JS, "r", encoding="utf-8") as f:
    content = f.read()

# Vérifier si déjà patché
if "KADOLINK-" in content:
    print("Déjà patché — rien à faire.")
    sys.exit(0)

# ── 1. Fonction handleKadolink à ajouter ─────────────────────────────
HANDLER = """
async function handleKadolink(data) {
    const txRef = data.tx_ref || '';
    const parts = txRef.split('-');
    if (parts.length < 4) return 'KadoLink — tx_ref invalide';
    const tenantId = parts[1];
    const planKey  = parts[2];
    const admin = require('firebase-admin');
    if (!admin.apps.find(a => a.name === 'kadolink')) {
        admin.initializeApp({
            credential: admin.credential.applicationDefault(),
            projectId: 'kadolink-b8023'
        }, 'kadolink');
    }
    const kadoDb = (0, firestore_1.getFirestore)(admin.app('kadolink'));
    if (data.status !== 'successful') {
        await kadoDb.collection('tenants').doc(tenantId).set(
            { lastFailedTx: txRef, updatedAt: new Date().toISOString() },
            { merge: true }
        );
        return 'KadoLink — paiement echoue';
    }
    const now = new Date();
    const nextMonth = new Date(now);
    nextMonth.setMonth(nextMonth.getMonth() + 1);
    await kadoDb.collection('tenants').doc(tenantId).set({
        plan: planKey,
        planActivatedAt: now.toISOString(),
        planRenewAt: nextMonth.toISOString(),
        lastTxRef: txRef,
        updatedAt: now.toISOString()
    }, { merge: true });
    const invoiceId = 'INV-KL-' + tenantId + '-' + Date.now();
    await kadoDb.collection('invoices').doc(invoiceId).set({
        tenantId,
        plan: planKey,
        amount: data.amount,
        currency: data.currency,
        txRef,
        flwId: data.id,
        status: 'paid',
        createdAt: now.toISOString(),
        customerEmail: (data.customer && data.customer.email) ? data.customer.email : ''
    });
    await (0, firestore_1.getFirestore)().collection('auditLogs').add({
        type: 'payment_received',
        platform: 'kadolink',
        tenantId,
        planKey,
        txRef,
        amount: data.amount,
        createdAt: firestore_1.FieldValue.serverTimestamp()
    });
    return 'OK KadoLink plan=' + planKey + ' tenant=' + tenantId;
}
"""

# ── 2. Insérer handleKadolink avant exports.flutterwaveRouter ─────────
marker = "exports.flutterwaveRouter ="
if marker not in content:
    print("ERREUR: marqueur 'exports.flutterwaveRouter =' introuvable")
    sys.exit(1)

content = content.replace(marker, HANDLER + "\n" + marker, 1)
print("OK: handleKadolink insere")

# ── 3. Ajouter le case KADOLINK- dans le routeur ─────────────────────
# Chercher le bloc "else {" qui contient unknownWebhooks
old_else = "else {\n            await (0, firestore_1.getFirestore)().collection('unknownWebhooks')"
new_case = (
    "else if (txRef.startsWith('KADOLINK-'))\n"
    "            result = await handleKadolink(data);\n"
    "        else {\n"
    "            await (0, firestore_1.getFirestore)().collection('unknownWebhooks')"
)

if old_else in content:
    content = content.replace(old_else, new_case, 1)
    print("OK: case KADOLINK- ajoute")
else:
    # Essai avec espaces variables
    pattern = r"else \{\s*\n\s*await \(0, firestore_1\.getFirestore\)\(\)\.collection\('unknownWebhooks'\)"
    replacement = (
        "else if (txRef.startsWith('KADOLINK-'))\n"
        "            result = await handleKadolink(data);\n"
        "        else {\n"
        "            await (0, firestore_1.getFirestore)().collection('unknownWebhooks')"
    )
    new_content, n = re.subn(pattern, replacement, content)
    if n > 0:
        content = new_content
        print("OK: case KADOLINK- ajoute (regex)")
    else:
        print("ATTENTION: case KADOLINK- non trouve — a ajouter manuellement")

# ── 4. Écrire le fichier patché ───────────────────────────────────────
with open(ROUTER_JS, "w", encoding="utf-8") as f:
    f.write(content)

print("Fichier router.js patche avec succes!")
print("")
print("Lance maintenant:")
print("  firebase deploy --only functions:flutterwaveRouter --project docupme-62abb")
