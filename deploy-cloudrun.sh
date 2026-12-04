#!/bin/bash
# ============================================================
# KadoLink — Déploiement Cloud Run (conteneur nginx)
# Pour production sérieuse : scaling auto, monitoring complet
# Coût : ~0.00002$ par requête (très économique)
# ============================================================

set -e

PROJECT_ID="${1:-votre-project-id}"
REGION="${2:-europe-west1}"
SERVICE_NAME="kadolink"
IMAGE_NAME="gcr.io/$PROJECT_ID/$SERVICE_NAME"

echo "🚀 Déploiement KadoLink sur Cloud Run"
echo "   Projet  : $PROJECT_ID"
echo "   Région  : $REGION"
echo "   Image   : $IMAGE_NAME"
echo ""

# Créer le Dockerfile
cat > Dockerfile << 'EOF'
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 8080
EOF

# Créer la config nginx
cat > nginx.conf << 'EOF'
server {
    listen 8080;
    root /usr/share/nginx/html;
    index index.html;

    gzip on;
    gzip_types text/html text/css application/javascript;

    location / {
        try_files $uri $uri/ /index.html;
        add_header X-Frame-Options SAMEORIGIN;
        add_header X-Content-Type-Options nosniff;
    }

    location ~* \.(html|js|css)$ {
        expires 1h;
        add_header Cache-Control "public, max-age=3600";
    }
}
EOF

# 1. Config projet
echo "📋 Configuration du projet..."
gcloud config set project "$PROJECT_ID"

# 2. Activer les APIs nécessaires
echo "🔧 Activation des APIs GCP..."
gcloud services enable cloudbuild.googleapis.com run.googleapis.com containerregistry.googleapis.com --project="$PROJECT_ID"

# 3. Build l'image Docker
echo "🐳 Build de l'image Docker..."
gcloud builds submit --tag "$IMAGE_NAME" .

# 4. Déployer sur Cloud Run
echo "🚀 Déploiement sur Cloud Run..."
gcloud run deploy "$SERVICE_NAME" \
  --image "$IMAGE_NAME" \
  --platform managed \
  --region "$REGION" \
  --allow-unauthenticated \
  --port 8080 \
  --memory 128Mi \
  --max-instances 10 \
  --project "$PROJECT_ID"

# 5. Récupérer l'URL
SERVICE_URL=$(gcloud run services describe "$SERVICE_NAME" \
  --platform managed \
  --region "$REGION" \
  --format "value(status.url)" \
  --project "$PROJECT_ID")

# Nettoyage
rm -f Dockerfile nginx.conf

echo ""
echo "✅ Déploiement Cloud Run réussi !"
echo ""
echo "🌍 URL : $SERVICE_URL"
echo ""
echo "🔒 Pour domaine custom :"
echo "   gcloud run domain-mappings create --service=$SERVICE_NAME --domain=kadolink.ci --region=$REGION"
echo ""
echo "📊 Monitoring : https://console.cloud.google.com/run/detail/$REGION/$SERVICE_NAME/metrics?project=$PROJECT_ID"
