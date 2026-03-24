Markdown
# 🛡️ Sentinel-ML : Infrastructure de Monitoring & IA

![Status](https://img.shields.io/badge/Status-Operational-success?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue?style=for-the-badge&logo=docker)
![ML](https://img.shields.io/badge/Model-FastAPI_ML-orange?style=for-the-badge&logo=python)

**Sentinel-ML** est un écosystème complet de mise en production d'une IA, conçu pour être robuste, auto-surveillé et économe en ressources (Optimisé pour 8GB RAM).

---

## 🚀 Vue d'ensemble
Ce projet ne se contente pas de faire une prédiction. Il déploie une "Armure de Surveillance" autour d'un modèle de Machine Learning pour garantir sa disponibilité 24/7.

### 🏗️ L'Architecture (The Stack)
* **Intelligence** : `FastAPI` + `Scikit-Learn` (Modèle de prédiction).
* **Interface** : `Streamlit` (Frontend utilisateur intuitif).
* **Collecte** : `Prometheus` (Récolte des constantes vitales du système).
* **Visualisation** : `Grafana` (Tableaux de bord de performance en temps réel).
* **Alerte** : `Uptime Kuma` + `Discord Webhook` (Notification instantanée en cas de panne).

---

## 🛠️ Installation & Démarrage rapide

1. **Préparer le cerveau (Le modèle)** :
   ```bash
   cd fastapi_app
   python train_model.py
Lancer l'armure :
À la racine du projet, exécutez :

Bash
docker compose up -d --build
Accéder aux postes de contrôle :

🖥️ Interface IA : http://localhost:8501

⚙️ API (Docs) : http://localhost:8080/docs

📊 Dashboard Grafana : http://localhost:3000 (Login: admin/admin)

🚨 Uptime Kuma : http://localhost:3001

📊 Monitoring & Observabilité
📈 Métriques suivies
Requêtes HTTP : Nombre total de prédictions effectuées (app_requests_total).

Santé Système : Utilisation CPU et RAM par service via Node Exporter.

Uptime : Disponibilité binaire et latence de réponse.

🔔 Système d'Alerte
Le projet intègre un Webhook Discord. Si l'API devient injoignable, une notification critique est envoyée immédiatement sur le serveur de supervision.

⚙️ Optimisation des ressources
Le projet est configuré avec des limites strictes de ressources (Docker Deploy) pour garantir la stabilité sur des machines avec 8Go de RAM :

API/Streamlit : Limités à 512Mo.

Monitoring : Limité à 256Mo par service.

👤 Auteur
Ton Nom / Prénom - Apprenti Artisan ML & DevOps