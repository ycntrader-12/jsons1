# 🏥 Agent d'Analyse des Événements Indésirables Associés aux Soins (EIAS)

[![Langflow](https://img.shields.io/badge/Langflow-1.7.0-blue)](https://docs.langflow.org)
[![Groq](https://img.shields.io/badge/Groq-LLM-orange)](https://groq.com)
[![MongoDB](https://img.shields.io/badge/MongoDB-FusionDB-green)](https://mongodb.com)
[![Notion](https://img.shields.io/badge/Notion-Integration-black)](https://notion.so)

## 📋 Description

Ce projet est un **agent intelligent multi-experts** développé sous [Langflow](https://docs.langflow.org) pour l'analyse automatisée des incidents et événements indésirables en milieu hospitalier (EIAS - Événements Indésirables Associés aux Soins).

L'agent utilise une architecture **Multi-Agent System (MAS)** avec 3 experts spécialisés supervisés par un coordinateur médical senior, permettant une analyse multidimensionnelle des incidents de santé.

---

## 🏗️ Architecture

### Flux de données

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         ANALYSE D'INCIDENT EIAS                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  PHASE 1 : RÉCEPTION & EXTRACTION                                       │
│  ├─ Chat Input (description brute de l'incident)                       │
│  ├─ JigsawStack VOCR (extraction depuis documents PDF)                  │
│  └─ Prompt Template d'analyse initiale                                   │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  PHASE 2 : ANALYSE MULTI-EXPERTS (parallèle)                            │
│  ├─ 🤖 Expert Clinique & Protocoles (Groq/Llama)                       │
│  │   └─ Écarts protocoles, Red Flags cliniques, gravité                │
│  ├─ 🤖 Expert Coordination & Logistique (Groq/Llama)                   │
│  │   └─ Flux patient, transmission infos, ressources                  │
│  └─ 🤖 Expert Éthique & Droits du Patient (Groq/Llama)                 │
│      └─ Consentement, secret médical, contentieux                      │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  PHASE 3 : SYNTHÈSE & ÉVALUATION                                        │
│  ├─ Fusion des 3 analyses dans un Prompt Template                      │
│  └─ Coordinateur Médical Senior (Groq/Llama)                             │
│      └─ Évaluation risque global : BAS | MOYEN | HAUT                   │
│      └─ Validation : VALIDE | REVISION_NECESSAIRE                     │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  PHASE 4 : ROUTAGE INTELLIGENT (Smart Router)                          │
│  ├─ Si Risque BAS ──────▶ MongoDB (stockage archive)                    │
│  └─ Si Risque ÉLEVÉ/MOYEN ──▶ Notion (ticket + alerte)                │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  PHASE 5 : CONFIRMATION                                                 │
│  └─ Message de confirmation à l'utilisateur                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### Composants principaux

| Rôle | Composant | Modèle IA | Description |
|------|-----------|-----------|---------------|
| **Superviseur** | Agent Supervisor | Google Gemini 2.5 Flash Lite | Analyse initiale et distribution |
| **Expert Clinique** | Prise en charge Clinique | Groq (Llama 3.1/3.3) | Protocoles médicaux, HAS |
| **Expert Logistique** | Coordination Médicale | Groq (Llama 3.1/3.3) | Organisation, flux patient |
| **Expert Éthique** | Éthique & Droits | Groq (Llama 3.1/3.3) | Consentement, secret médical |
| **Coordinateur** | Coordinateur Senior | Groq (Llama 3.1/3.3) | Synthèse et évaluation risque |
| **Routeur** | Smart Router | Groq (classificateur) | Décision BAS vs ÉLEVÉ |

---

## 🔧 Prérequis

- **Langflow** >= 1.7.0
- **Clé API Groq** (pour les modèles Llama)
- **Clé API Google** (pour Gemini - Agent Supervisor)
- **Instance MongoDB** (stockage incidents bas risque)
- **Intégration Notion** (tickets haut risque)
- **Clé API JigsawStack** (extraction OCR - optionnel)

---

## 🚀 Installation

### 1. Importer le flow dans Langflow

```bash
# Via l'interface Langflow
1. Ouvrir Langflow (http://localhost:7860)
2. Cliquer sur "Import"
3. Sélectionner le fichier `agent-card-security.json`
4. Configurer les variables d'environnement
```

### 2. Configuration des variables sensibles

Créer un fichier `.env` (ne jamais commiter ce fichier) :

```env
# API Keys
GROQ_API_KEY=your_groq_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
JIGSAWSTACK_API_KEY=your_jigsawstack_key_here
NOTION_SECRET=your_notion_integration_token_here

# MongoDB (utiliser une URI sécurisée)
MONGODB_URI=mongodb+srv://user:password@cluster.mongodb.net/
MONGODB_DATABASE=eias_db
MONGODB_COLLECTION=incidents

# Notion
NOTION_DATABASE_ID=your_notion_database_id
```

### 3. Configuration dans Langflow

Dans l'interface, configurer chaque composant :

| Composant | Paramètre | Source |
|-----------|-----------|--------|
| Groq Models | `api_key` | Variable globale `GROQ_API_KEY` |
| Language Model | `api_key` | Variable globale `GOOGLE_API_KEY` |
| MongoDB Query | `database_uri` | Variable globale `MONGODB_URI` |
| Notion Creator | `notion_secret` | Variable globale `NOTION_SECRET` |
| JigsawStack VOCR | `api_key` | Variable globale `JIGSAWSTACK_API_KEY` |

---

## 📊 Formats de données

### Entrée (Chat Input)

Description textuelle libre de l'incident, exemple :

```text
Patient de 67 ans, admis aux urgences pour douleur thoracique. 
Retard de 45 minutes avant ECG. Dossier incomplet lors de la 
transmission au cardiologue. Le patient n'a pas été informé 
du changement de traitement anticoagulant.
```

### Sortie Expert - JSON structuré

Chaque expert retourne un JSON standardisé :

```json
{
  "specialite": "Prise en charge Clinique & Protocoles",
  "hypotheses": ["Retard de prise en charge STEMI", "Dossier incomplet"],
  "red_flags": ["Délai ECG > 10 min", "Absence de consentement éclairé"],
  "niveau_urgence": "ORANGE",
  "examens_recommandes": ["Troponines", "Coronarographie urgente"],
  "niveau_confiance": 85
}
```

### Sortie Coordinateur - Évaluation globale

```json
{
  "validation": "REVISION_NECESSAIRE",
  "niveau_risque_global": "MOYEN",
  "anomalies": [
    {
      "categorie": "DANGER",
      "details": "Retard de prise en charge cardiaque potentiellement vital"
    }
  ],
  "recommandations": [
    "Réunion de crise immédiate",
    "Audit du protocole STEMI",
    "Formation équipe urgences"
  ]
}
```

---

## 🗄️ Stockage des données

### MongoDB (Risque BAS / VALIDE)

```json
[
  {
    "date_enregistrement": "2026-07-01T10:30:00Z",
    "type_incident": "Audit d'incident de soins (EIAS) - Traité",
    "risque_global": "BAS",
    "validation_statut": "VALIDE",
    "details_conformite": "...",
    "recommandations": ["..."]
  }
]
```

### Notion (Risque ÉLEVÉ/MOYEN)

| Propriété | Type | Description |
|-----------|------|-------------|
| Nom | Title | Titre de l'incident |
| Description | Rich Text | Résumé des défaillances |
| Urgence | Select | VERT / ORANGE / ROUGE |
| Recommandations | Rich Text | Actions correctives |

---

## 🔒 Sécurité & Bonnes pratiques

> ⚠️ **IMPORTANT** : Ce fichier JSON contient des identifiants en clair. **Ne jamais commiter les credentials.**

### Checklist de sécurité

- [ ] Remplacer toutes les clés API par des variables d'environnement
- [ ] Changer le mot de passe MongoDB exposé dans le JSON
- [ ] Utiliser `lfx` (Langflow Secrets) pour le stockage des credentials
- [ ] Restreindre l'accès à la base MongoDB (IP whitelist)
- [ ] Activer l'authentification 2FA sur Notion
- [ ] Rotation régulière des clés API

---

## 🧪 Tests

### Scénario 1 : Incident Bas Risque

**Entrée** : "Infirmière a oublié de signer le dossier de soins du patient, rectifié dans l'heure."

**Comportement attendu** :
- Risque global : BAS
- Validation : VALIDE
- Stockage : MongoDB uniquement

### Scénario 2 : Incident Haut Risque

**Entrée** : "Erreur de médicament - administration de 10x la dose d'insuline. Patient en hypoglycémie sévère."

**Comportement attendu** :
- Risque global : HAUT
- Validation : REVISION_NECESSAIRE
- Stockage : Notion (ticket) + Alerte

---

## 📁 Structure du projet

```
agent-eias-security/
├── README.md                          # Ce fichier
├── agent-card-security.json           # Flow Langflow (export)
├── .env.example                       # Template variables d'environnement
├── .gitignore                         # Exclusion des fichiers sensibles
├── docs/
│   ├── architecture.md               # Documentation technique détaillée
│   └── prompts.md                      # Prompts système des experts
└── scripts/
    ├── setup.sh                      # Script d'installation
    └── validate_flow.py              # Validation du flow JSON
```

---

## 🤝 Contribution

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amelioration`)
3. Commiter les changements (`git commit -m 'Ajout feature'`)
4. Pusher sur la branche (`git push origin feature/amelioration`)
5. Ouvrir une Pull Request

---

## 📜 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---

## 👥 Auteurs

- **Yacine** - *Architecture & Développement* - [GitHub](https://github.com/yacine)

---

## 🙏 Remerciements

- [Langflow](https://github.com/langflow-ai/langflow) pour la plateforme de flows
- [Groq](https://groq.com) pour l'inférence rapide des LLMs
- [JigsawStack](https://jigsawstack.com) pour les capacités VOCR

---

> **Note** : Ce système est un outil d'aide à la décision et ne remplace pas le jugement clinique d'un professionnel de santé qualifié.
