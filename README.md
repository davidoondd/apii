# RPS CRM - Plateforme de Gestion des Risques Psychosociaux

## 🎯 Objectif

Premier CRM marocain spécialisé dans la gestion des Risques Psychosociaux (RPS) pour entreprises, intégrant :

- **CRM Commercial** complet
- **Gestion RH** avancée  
- **Coordination Psychologues & Prestataires**
- **Mesure d'impact & bien-être**
- **Reporting anonymisé et sécurisé**
- **Moteur d'alertes RPS**
- **Sécurité avancée + conformité CNDP/RGPD**

## 🏗️ Architecture

### Backend (Django + DRF)
- **Framework**: Django 4.2 + Django Rest Framework
- **Base de données**: PostgreSQL (multi-databases)
- **Authentification**: JWT + MFA (TOTP)
- **Sécurité**: Chiffrement, logs, audit complet
- **Cache**: Redis
- **Tâches asynchrones**: Celery

### Frontend (React)
- **Framework**: React 18
- **UI**: Material-UI / TailwindCSS
- **State Management**: Redux Toolkit
- **Charts**: Chart.js / D3.js

### 🗄️ Séparation des Données

4 bases de données isolées pour une sécurité maximale :

1. **`rps_crm_main`** - Utilisateurs, configuration, authentification
2. **`rps_commercial`** - Données CRM, clients, ventes
3. **`rps_hr`** - Données RH, collaborateurs
4. **`rps_anonymous`** - Données RPS anonymisées
5. **`rps_clinical`** - Notes cliniques chiffrées

## 🧑‍💼 Rôles & Permissions

8 rôles avec permissions strictes :

| Rôle | Accès | Données |
|------|-------|---------|
| **Administrateur Technique** | Système complet | Toutes |
| **Administrateur Fonctionnel** | Gestion métier | Non-cliniques |
| **CEO / Direction** | Dashboard stratégique | Agrégées uniquement |
| **RH** | Gestion RH | Non-cliniques |
| **Psychologue** | Interventions | Cliniques |
| **Prestataire** | Interventions | Limitées |
| **Client Entreprise** | Portail client | Propres données |
| **Collaborateur** | Espace personnel | Propres données |

## 📦 Modules

### 🔧 Module 1 - CRM Clients & Contacts
- ✅ Base clients + prospects
- ✅ Fiches clients personnalisables
- ✅ Historique interactions non modifiable
- ✅ Segmentation avancée
- ✅ Contrats + documents
- ✅ Leads + opportunités

### 💼 Module 2 - Ventes & Pipeline
- Pipeline configurable
- Probabilité conversion
- Alertes automatiques
- Dashboards commerciaux

### 📅 Module 3 - Agenda & Interventions
- Agenda personnel isolé (psychologues)
- Interventions
- Notes cliniques chiffrées
- Confidentialité totale
- Portail prise de RDV (clients)
- Emails & SMS auto
- Feedback anonyme

### 📊 Module 4 - Mesure Impact RPS
- Surveys anonymes avant/après
- Parcours bien-être
- Graphiques + évolutions
- Comparatif temporel

### 👥 Module 5 - RH & Wellbeing
- Base collaborateurs (sans clinique)
- Historique RH
- Formation & ateliers
- Dashboards RH anonymisés

### 📈 Module 6 - Reporting
- Tableaux de bord globaux
- Rapports anonymisés
- Export sécurisé
- KPIs RPS

### 📚 Module 7 - Contenu Prévention
- Bibliothèque sécurisée
- Vidéos / PDF / Articles
- Suivi consultation

### 🚨 Module 8 - Alertes & Risques
- Détection seuil critique
- Incidents
- Notifications RH + Psychologues
- Historisation obligatoire

## 🔐 Sécurité

### Chiffrement
- ✅ Données en transit (HTTPS/TLS)
- ✅ Données au repos (PostgreSQL)
- ✅ Notes cliniques chiffrées (AES-256)
- ✅ Mots de passe (bcrypt)

### Authentification
- ✅ JWT tokens avec rotation
- ✅ MFA obligatoire (Admins, CEO, Psychologues)
- ✅ Session sécurisée
- ✅ Politique de mots de passe robuste

### Audit & Conformité
- ✅ Logs complets non supprimables
- ✅ Audit trail détaillé
- ✅ Conformité RGPD
- ✅ Conformité CNDP (Maroc)
- ✅ Mécanisme anonymisation automatique
- ✅ Blocage export données non anonymisées

## 🚀 Installation

### Prérequis
- Python 3.11+
- PostgreSQL 14+
- Redis 6+
- Node.js 18+

### Backend

1. **Cloner le projet**
```bash
git clone <repository-url>
cd rps-crm
```

2. **Environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Dépendances**
```bash
pip install -r requirements.txt
```

4. **Configuration**
```bash
cp .env.example .env
# Éditer .env avec vos configurations
```

5. **Base de données**
```bash
# Créer les 5 bases de données PostgreSQL
createdb rps_crm_main
createdb rps_commercial
createdb rps_hr
createdb rps_anonymous
createdb rps_clinical
```

6. **Migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

7. **Superutilisateur**
```bash
python manage.py createsuperuser
```

8. **Démarrer**
```bash
python manage.py runserver
```

### Frontend

1. **Installation**
```bash
cd frontend
npm install
```

2. **Configuration**
```bash
cp .env.example .env.local
# Éditer avec l'URL de l'API
```

3. **Démarrer**
```bash
npm start
```

## 📡 API Documentation

Une fois le serveur démarré, accédez à :

- **Swagger UI**: `http://localhost:8000/api/docs/`
- **ReDoc**: `http://localhost:8000/api/redoc/`
- **Schema**: `http://localhost:8000/api/schema/`

## 🧪 Tests

### Backend
```bash
python manage.py test
```

### Frontend
```bash
cd frontend
npm test
```

## 🚀 Déploiement

### Production

1. **Variables d'environnement**
```bash
export DEBUG=False
export SECRET_KEY=votre-clé-secrète
export DATABASE_URL=postgresql://user:pass@host/db
```

2. **Build**
```bash
python manage.py collectstatic --noinput
python manage.py migrate
```

3. **Serveur**
```bash
gunicorn rps_crm.wsgi:application
```

### Docker

```bash
# Build
docker-compose build

# Démarrer
docker-compose up -d
```

## 📊 Monitoring

- **Health Check**: `GET /health/`
- **Metrics**: Intégration Prometheus possible
- **Logs**: Structurés avec niveaux
- **Alertes**: Email/SMS sur incidents critiques

## 🤝 Contribution

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amazing-feature`)
3. Commit (`git commit -m 'Add amazing feature'`)
4. Push (`git push origin feature/amazing-feature`)
5. Pull Request

## 📄 Licence

Ce projet est sous licence propriétaire. Contactez-nous pour plus d'informations.

## 📞 Support

- **Email**: support@rpscrm.ma
- **Téléphone**: +212 5XX XXX XXX
- **Documentation**: [Wiki interne]

## 🌟 Fonctionnalités Clés

### ✨ Sécurité Maximale
- Architecture multi-databases
- Chiffrement de bout en bout
- Audit complet et immuable
- Conformité RGPD/CNDP

### 🎯 UX Professionnelle
- Interface moderne et responsive
- Dashboard CEO exemplaire
- Navigation intuitive
- Accessibilité WCAG 2.1

### ⚡ Performance
- Cache Redis avancé
- Requêtes optimisées
- Pagination intelligente
- Compression automatique

### 🔧 Extensibilité
- Architecture modulaire
- API REST complète
- Webhooks personnalisables
- Intégrations tierces

---

**RPS CRM** - La solution complète pour la gestion des Risques Psychosociaux au Maroc 🇲🇦
