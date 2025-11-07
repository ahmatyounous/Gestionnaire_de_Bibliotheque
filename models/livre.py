class Livre:
    """Classe représentant un livre avec ses attributs."""

    def __init__(self, titre, auteur, annee, disponibilite=True):
        """
        Initialise un livre.

        Args:
            titre (str): Titre du livre
            auteur (str): Auteur du livre
            annee (int): Année de publication
            disponibilite (bool): Disponibilité du livre (défaut: True)
        """
        if not titre or not auteur:
            raise ValueError("Le titre et l'auteur ne peuvent pas être vides")
        if annee < 0:
            raise ValueError("L'année doit être positive")

        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self.disponibilite = disponibilite

    def __str__(self):
        """Représentation textuelle du livre."""
        statut = "Disponible" if self.disponibilite else "Emprunté"
        return f"'{self.titre}' par {self.auteur} ({self.annee}) - {statut}"

    def to_dict(self):
        """Convertit le livre en dictionnaire pour la sérialisation JSON."""
        return {
            "titre": self.titre,
            "auteur": self.auteur,
            "annee": self.annee,
            "disponibilite": self.disponibilite
        }

    @classmethod
    def from_dict(cls, data):
        """Crée un livre à partir d'un dictionnaire."""
        return cls(data["titre"], data["auteur"], data["annee"], data["disponibilite"])