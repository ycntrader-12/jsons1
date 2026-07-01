#!/bin/bash
# ============================================
# Script d'installation - Agent EIAS
# ============================================

echo "🏥 Installation de l'Agent EIAS"
echo "================================"

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 n'est pas installé"
    exit 1
fi

echo "✅ Python3 détecté"

# Créer l'environnement virtuel
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel..."
    python3 -m venv venv
fi

# Activer l'environnement
source venv/bin/activate

# Installer les dépendances
echo "📦 Installation des dépendances..."
pip install --upgrade pip
pip install pymongo requests

# Vérifier le fichier .env
if [ ! -f ".env" ]; then
    echo "⚠️  Fichier .env non trouvé"
    echo "📝 Création à partir de .env.example..."
    cp .env.example .env
    echo "⚠️  Veuillez éditer le fichier .env avec vos credentials"
fi

# Valider le flow
echo "🔍 Validation du flow..."
python3 validate_flow.py agent-card-security.json

echo ""
echo "✅ Installation terminée!"
echo ""
echo "Prochaines étapes:"
echo "1. Éditer le fichier .env avec vos credentials"
echo "2. Importer agent-card-security.json dans Langflow"
echo "3. Configurer les variables globales dans Langflow"
echo "4. Tester avec un incident exemple"
