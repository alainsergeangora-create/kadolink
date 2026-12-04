# KadoLink — Guide de déploiement Google Cloud

## Prérequis

- Un compte Google Cloud (google.com/cloud) avec un projet créé
- gcloud CLI installé sur votre machine (déjà disponible dans cet environnement)
- Node.js installé (pour Firebase uniquement)

---

## Option 1 — Firebase Hosting ⭐ RECOMMANDÉ

**Avantages :** HTTPS gratuit, CDN mondial, domaine `.web.app` immédiat, support SPA natif

### Étapes :

```bash
# 1. Installer Firebase CLI
npm install -g firebase-tools

# 2. Se connecter à Firebase
firebase login

# 3. Lier votre projet Firebase
# Remplacer VOTRE-PROJECT-ID par l'ID de votre projet GCP
sed -i 's/VOTRE-PROJECT-ID/mon-projet-kadolink/g' .firebaserc

# 4. Déployer
firebase deploy --only hosting

# ✅ URL : https://mon-projet-kadolink.web.app
```

**Ou utiliser le script automatique :**
```bash
chmod +x deploy-firebase.sh
./deploy-firebase.sh mon-projet-kadolink
```

---

## Option 2 — Google App Engine

**Avantages :** 28h d'instance gratuite/jour, HTTPS automatique, domaine `.appspot.com`

### Étapes :

```bash
# 1. S'authentifier
gcloud auth login

# 2. Configurer le projet
gcloud config set project VOTRE-PROJECT-ID

# 3. Créer l'application App Engine (une seule fois)
gcloud app create --region=europe-west

# 4. Déployer
gcloud app deploy app.yaml --quiet

# ✅ URL : https://VOTRE-PROJECT-ID.appspot.com
```

**Ou utiliser le script automatique :**
```bash
chmod +x deploy-appengine.sh
./deploy-appengine.sh VOTRE-PROJECT-ID europe-west
```

---

## Option 3 — Cloud Storage (site statique)

**Avantages :** Le moins cher, simple, bucket public

```bash
chmod +x deploy-gcs.sh
./deploy-gcs.sh VOTRE-PROJECT-ID kadolink-app europe-west1
```

---

## Option 4 — Cloud Run (conteneur nginx)

**Avantages :** Scaling automatique, monitoring avancé, production-grade

```bash
chmod +x deploy-cloudrun.sh
./deploy-cloudrun.sh VOTRE-PROJECT-ID europe-west1
```

---

## Domaine personnalisé (kadolink.ci)

Après déploiement, pour connecter votre domaine :

### Firebase :
1. Console Firebase > Hosting > Ajouter un domaine personnalisé
2. Ajouter le DNS TXT pour vérification
3. Ajouter les enregistrements A/AAAA fournis

### App Engine :
```bash
gcloud app domain-mappings create kadolink.ci
```

---

## Identifiants de démo (seed data)

| Rôle | Matricule | PIN |
|------|-----------|-----|
| Super Admin | SA-0001 | 123456 |
| Admin (Parfums Élite) | PE-0001 | admin123 |
| Agent | PE-0042 | 1234 |
| Partenaire | PE-0100 | 5678 |

---

## Structure des fichiers

```
kadolink/
├── index.html          # Application complète (PWA, single-file)
├── app.yaml            # Config Google App Engine
├── firebase.json       # Config Firebase Hosting
├── .firebaserc         # Référence projet Firebase
├── deploy-firebase.sh  # Script déploiement Firebase
├── deploy-appengine.sh # Script déploiement App Engine
├── deploy-gcs.sh       # Script déploiement Cloud Storage
├── deploy-cloudrun.sh  # Script déploiement Cloud Run
└── README-deploy.md    # Ce guide
```
