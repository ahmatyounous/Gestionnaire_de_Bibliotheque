from datetime import datetime
from models.livre import Livre
from data.gestion_donnees import GestionDonnees


class Bibliotheque:
    """Classe représentant une bibliothèque avec gestion des livres et emprunts."""

    def __init__(self, nom="Ma Bibliothèque", fichier_donnees="bibliotheque.json"):
        """
        Initialise une bibliothèque.

        Args:
            nom (str): Nom de la bibliothèque
            fichier_donnees (str): Chemin du fichier de sauvegarde
        """
        self.nom = nom
        self.gestion_donnees = GestionDonnees(fichier_donnees)
        self.livres = {}  # Dictionnaire {id: Livre}
        self.emprunts = {}  # Dictionnaire {id_livre: {"emprunteur": str, "date": str}}
        self.id_counter = 0
        self.charger_donnees()

    def ajouter_livre(self, titre, auteur, annee):
        """
        Ajoute un nouveau livre à la bibliothèque.

        Args:
            titre (str): Titre du livre
            auteur (str): Auteur du livre
            annee (int): Année de publication

        Returns:
            int: ID du livre ajouté
        """
        try:
            livre = Livre(titre, auteur, annee)
            self.id_counter += 1
            self.livres[self.id_counter] = livre
            print(f"✓ Livre ajouté avec succès (ID: {self.id_counter})")
            return self.id_counter
        except ValueError as e:
            print(f"✗ Erreur lors de l'ajout du livre: {e}")
            return None

    def emprunter_livre(self, id_livre, emprunteur):
        """
        Emprunte un livre de la bibliothèque.

        Args:
            id_livre (int): ID du livre à emprunter
            emprunteur (str): Nom de l'emprunteur

        Returns:
            bool: True si l'emprunt est réussi, False sinon
        """
        if id_livre not in self.livres:
            print(f"✗ Livre avec l'ID {id_livre} introuvable")
            return False

        livre = self.livres[id_livre]

        if not livre.disponibilite:
            print(f"✗ Le livre '{livre.titre}' est déjà emprunté")
            return False

        if not emprunteur:
            print("✗ Le nom de l'emprunteur ne peut pas être vide")
            return False

        livre.disponibilite = False
        self.emprunts[id_livre] = {
            "emprunteur": emprunteur,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        print(f"✓ '{livre.titre}' emprunté par {emprunteur}")
        return True

    def retourner_livre(self, id_livre):
        """
        Retourne un livre emprunté à la bibliothèque.

        Args:
            id_livre (int): ID du livre à retourner

        Returns:
            bool: True si le retour est réussi, False sinon
        """
        if id_livre not in self.livres:
            print(f"✗ Livre avec l'ID {id_livre} introuvable")
            return False

        livre = self.livres[id_livre]

        if livre.disponibilite:
            print(f"✗ Le livre '{livre.titre}' n'est pas emprunté")
            return False

        livre.disponibilite = True
        info_emprunt = self.emprunts.pop(id_livre)
        print(f"✓ '{livre.titre}' retourné par {info_emprunt['emprunteur']}")
        return True

    def lister_livres(self, filtre="tous"):
        """
        Liste tous les livres de la bibliothèque.

        Args:
            filtre (str): "tous", "disponibles", ou "empruntes"
        """
        if not self.livres:
            print("La bibliothèque est vide")
            return

        print(f"\n{'=' * 70}")
        print(f"Bibliothèque: {self.nom}")
        print(f"{'=' * 70}\n")

        for id_livre, livre in self.livres.items():
            if filtre == "disponibles" and not livre.disponibilite:
                continue
            if filtre == "empruntes" and livre.disponibilite:
                continue

            print(f"ID: {id_livre} | {livre}")

            if id_livre in self.emprunts:
                info = self.emprunts[id_livre]
                print(f"  → Emprunté par: {info['emprunteur']} (le {info['date']})")

        print(f"\n{'=' * 70}\n")

    def supprimer_livre(self, id_livre):
        """Supprime un livre de la bibliothèque."""
        if id_livre not in self.livres:
            print(f"✗ Livre avec l'ID {id_livre} introuvable")
            return False

        livre = self.livres[id_livre]
        if id_livre in self.emprunts:
            print(f"✗ Impossible de supprimer: '{livre.titre}' est emprunté")
            return False

        del self.livres[id_livre]
        print(f"✓ Livre supprimé avec succès")
        return True

    def sauvegarder_donnees(self):
        """Sauvegarde les données de la bibliothèque."""
        return self.gestion_donnees.sauvegarder(
            self.nom, self.id_counter, self.livres, self.emprunts
        )

    def charger_donnees(self):
        """Charge les données de la bibliothèque."""
        donnees = self.gestion_donnees.charger()
        if donnees:
            self.nom = donnees.get("nom", self.nom)
            self.id_counter = donnees.get("id_counter", 0)

            self.livres = {
                int(k): Livre.from_dict(v)
                for k, v in donnees.get("livres", {}).items()
            }

            self.emprunts = {
                int(k): v
                for k, v in donnees.get("emprunts", {}).items()
            }