import json
from pathlib import Path


class GestionDonnees:
    """Classe pour gérer la sauvegarde et le chargement des données."""

    def __init__(self, fichier_donnees="bibliotheque.json"):
        self.fichier_donnees = fichier_donnees

    def sauvegarder(self, nom, id_counter, livres, emprunts):
        """Sauvegarde les données de la bibliothèque dans un fichier JSON."""
        try:
            donnees = {
                "nom": nom,
                "id_counter": id_counter,
                "livres": {str(k): v.to_dict() for k, v in livres.items()},
                "emprunts": {str(k): v for k, v in emprunts.items()}
            }

            with open(self.fichier_donnees, 'w', encoding='utf-8') as f:
                json.dump(donnees, f, ensure_ascii=False, indent=2)

            print(f"✓ Données sauvegardées dans '{self.fichier_donnees}'")
            return True
        except Exception as e:
            print(f"✗ Erreur lors de la sauvegarde: {e}")
            return False

    def charger(self):
        """Charge les données de la bibliothèque depuis un fichier JSON."""
        try:
            if not Path(self.fichier_donnees).exists():
                return None

            with open(self.fichier_donnees, 'r', encoding='utf-8') as f:
                donnees = json.load(f)

            print(f"✓ Données chargées depuis '{self.fichier_donnees}'")
            return donnees
        except Exception as e:
            print(f"✗ Erreur lors du chargement: {e}")
            return None