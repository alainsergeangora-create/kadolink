#!/bin/bash
# ============================================================
# KadoLink — Déploiement Firebase Hosting (RECOMMANDÉ)
# HTTPS automatique + CDN mondial + domaine custom gratuit
# Quota gratuit : 10 GB stockage, 360 MB/jour transfer
# ============================================================

set -e

PROJECT_ID="${1:-votre-project-id}"

echo "🚀 Déploiement KadoLink sur Firebase Hosting"
echo "   Projet : $PROJECT_ID"
echo ""

# 1. Vérifier Firebase CLI
if ! command -v firebase &> /dev/null; then
  echo "📦 Installation Firebase CLI..."
  npm install -g firebase-tools
fi

# 2. Authentification
echo "🔑 Connexion Firebase..."
firebase login

# 3. Configurer le projet
echo "⚙️  Configuration du projet..."
sed -i "s/VOTRE-PROJECT-ID/$PROJECT_ID/g" .firebaserc

# 4. Déployer
echo "⬆️  Déploiement en cours..."
firebase deploy --project "$PROJECT_ID" --only hosting

echo ""
echo "✅ Déploiement Firebase réussi !"
echo ""
echo "🌍 URL : https://${PROJECT_ID}.web.app"
echo "🌍 URL : https://${PROJECT_ID}.firebaseapp.com"
echo ""
echo "🔒 Pour domaine custom (kadolink.ci) :"
echo "   firebase hosting:channel:deploy production"
echo "   Puis : Console Firebase > Hosting > Ajouter un domaine personnalisé"
echo ""
echo "📊 Console : https://console.firebase.google.com/project/$PROJECT_ID/hosting"
