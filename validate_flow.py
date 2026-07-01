#!/usr/bin/env python3
"""
Script de validation du flow Langflow EIAS
Vérifie la structure JSON et la présence des composants critiques.
"""

import json
import sys
from pathlib import Path


def validate_flow(filepath: str) -> dict:
    """Valide le fichier de flow Langflow."""
    results = {
        "valid": False,
        "errors": [],
        "warnings": [],
        "components": {},
    }

    # 1. Vérifier l'existence du fichier
    path = Path(filepath)
    if not path.exists():
        results["errors"].append(f"Fichier non trouvé: {filepath}")
        return results

    # 2. Parser le JSON
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        results["errors"].append(f"JSON invalide: {e}")
        return results

    # 3. Vérifier la structure de base
    if "data" not in data:
        results["errors"].append("Clé 'data' manquante")
        return results

    flow_data = data["data"]

    # 4. Vérifier les nœuds et edges
    nodes = flow_data.get("nodes", [])
    edges = flow_data.get("edges", [])

    if not nodes:
        results["errors"].append("Aucun nœud trouvé dans le flow")
    if not edges:
        results["errors"].append("Aucune connexion (edge) trouvée")

    results["components"]["total_nodes"] = len(nodes)
    results["components"]["total_edges"] = len(edges)

    # 5. Vérifier les composants critiques
    required_types = {
        "ChatInput": "Entrée utilisateur",
        "ChatOutput": "Sortie utilisateur",
        "GroqModel": "Modèle Groq (LLM)",
        "SmartRouter": "Routeur intelligent",
        "MongoDBQuery": "Base de données MongoDB",
        "NotionPageCreator": "Intégration Notion",
    }

    found_types = {}
    for node in nodes:
        node_type = node.get("type", "")
        if node_type in required_types:
            found_types[node_type] = found_types.get(node_type, 0) + 1

    for req_type, description in required_types.items():
        if req_type not in found_types:
            results["errors"].append(f"Composant critique manquant: {req_type} ({description})")
        else:
            results["components"][req_type] = found_types[req_type]

    # 6. Vérifier les credentials exposés (warning)
    json_str = json.dumps(data)
    sensitive_patterns = [
        ("mongodb+srv://", "URI MongoDB exposée"),
        ("api.groq.com", "Endpoint Groq présent"),
    ]

    for pattern, message in sensitive_patterns:
        if pattern in json_str:
            results["warnings"].append(f"⚠️  {message} dans le fichier JSON")

    # 7. Vérifier les connexions entre composants critiques
    # (simplifié - une vérification complète nécessiterait un graphe)

    results["valid"] = len(results["errors"]) == 0
    return results


def print_results(results: dict):
    """Affiche les résultats de validation."""
    print("=" * 60)
    print("🔍 VALIDATION DU FLOW LANGFLOW EIAS")
    print("=" * 60)

    if results["valid"]:
        print("\n✅ Flow VALIDE")
    else:
        print("\n❌ Flow INVALIDE")

    if results["errors"]:
        print("\n📛 Erreurs:")
        for error in results["errors"]:
            print(f"   • {error}")

    if results["warnings"]:
        print("\n⚠️  Avertissements:")
        for warning in results["warnings"]:
            print(f"   • {warning}")

    print("\n📊 Composants trouvés:")
    for comp, count in results["components"].items():
        if comp not in ["total_nodes", "total_edges"]:
            print(f"   • {comp}: {count} instance(s)")

    print(f"\n📈 Total: {results['components'].get('total_nodes', 0)} nœuds, "
          f"{results['components'].get('total_edges', 0)} connexions")
    print("=" * 60)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_flow.py <chemin_du_fichier.json>")
        sys.exit(1)

    filepath = sys.argv[1]
    results = validate_flow(filepath)
    print_results(results)

    sys.exit(0 if results["valid"] else 1)
