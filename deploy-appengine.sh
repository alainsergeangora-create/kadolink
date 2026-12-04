#!/bin/bash
# ============================================================
# KadoLink — Déploiement Google App Engine (Standard)
# HTTPS automatique + domaine custom + CDN mondial
# Gratuit : 28h d'instance/jour (quota F1)
# ============================================================

set -e

PROJECT_ID="${1:-votre-project-id}"
REGION="${2:-europe-west}"

echo "🚀 Déploiement KadoLink sur Google App Engine"
echo "   Projet : $PROJECT_ID"
echo "   Région : $REGION"
echo ""

# 1. Vérifier gcloud
echo "📋 Vérification des prérequis..."
command -v gcloud >/dev/null 2>&1 || { echo "❌ gcloud CLI requis : https://cloud.google.com/sdk/docs/install"; exit 1; }

# 2. Configurer le projet
gcloud config set project "$PROJECT_ID"

# 3. Activer App Engine si pas encore fait
echo "🔧 Activation App Engine..."
gcloud app create --region="$REGION" 2>/dev/null || echo "  App Engine déjà initialisé."

# 4. Déployer
echo "⬆️  Déploiement en cours..."
gcloud app deploy app.yaml --quiet

# 5. URL
APP_URL="https://${PROJECT_ID}.appspot.com"
echo ""
echo "✅ Déploiement réussi !"
echo ""
echo "🌍 URL : $APP_URL"
echo ""
echo "👉 Ouvrir dans le navigateur :"
gcloud app browse

echo ""
echo "📊 Logs en temps réel :"
echo "   gcloud app logs tail -s default"
echo ""
echo "🔒 Pour domaine custom (kadolink.ci) :"
echo "   gcloud app domain-mappings create kadolink.ci"
