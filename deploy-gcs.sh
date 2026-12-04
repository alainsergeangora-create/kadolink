#!/bin/bash
# ============================================================
# KadoLink — Déploiement Google Cloud Storage (site statique)
# Option la plus simple, gratuit jusqu'à 5 GB
# ============================================================

set -e

PROJECT_ID="${1:-votre-project-id}"
BUCKET_NAME="${2:-kadolink-app}"
REGION="${3:-europe-west1}"

echo "🚀 Déploiement KadoLink sur Google Cloud Storage"
echo "   Projet  : $PROJECT_ID"
echo "   Bucket  : $BUCKET_NAME"
echo "   Région  : $REGION"
echo ""

# 1. Authentification
echo "📋 Étape 1/5 : Vérification authentification..."
gcloud auth login --project="$PROJECT_ID" 2>/dev/null || true
gcloud config set project "$PROJECT_ID"

# 2. Créer le bucket
echo "📦 Étape 2/5 : Création du bucket..."
gsutil mb -p "$PROJECT_ID" -l "$REGION" "gs://$BUCKET_NAME" 2>/dev/null || echo "  Bucket existe déjà, on continue."

# 3. Rendre le bucket public
echo "🌐 Étape 3/5 : Configuration accès public..."
gsutil iam ch allUsers:objectViewer "gs://$BUCKET_NAME"

# 4. Uploader les fichiers
echo "⬆️  Étape 4/5 : Upload des fichiers..."
gsutil -h "Content-Type:text/html" -h "Cache-Control:max-age=3600" \
  cp index.html "gs://$BUCKET_NAME/index.html"

# 5. Configurer comme site web statique
echo "⚙️  Étape 5/5 : Configuration site web statique..."
gsutil web set -m index.html -e index.html "gs://$BUCKET_NAME"

echo ""
echo "✅ Déploiement terminé !"
echo ""
echo "🌍 URL publique : https://storage.googleapis.com/$BUCKET_NAME/index.html"
echo ""
echo "👉 Pour un domaine custom (kadolink.ci), suivez :"
echo "   https://cloud.google.com/storage/docs/hosting-static-website"
echo ""
echo "💡 Pour activer HTTPS avec Load Balancer :"
echo "   gcloud compute backend-buckets create kadolink-backend --gcs-bucket-name=$BUCKET_NAME"
