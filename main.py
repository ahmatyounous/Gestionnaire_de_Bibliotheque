#!/usr/bin/env python3
"""
Point d'entrée principal de l'application de gestion de bibliothèque.
"""

import sys
import os

# Ajouter le répertoire parent au chemin Python pour les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.bibliotheque import Bibliotheque
from ui.interface import (
    afficher_menu,
    saisir_entier,
    afficher_titre,
    saisir_livre,
    confirmer_action
)


def initialiser_bibliotheque():
    """Initialise la bibliothèque avec les paramètres utilisateur."""
    print("\n🏛️  BIENVENUE DANS LE GESTIONNAIRE DE BIBLIOTHÈQUE\n")

    nom_bibli = input("Entrez le nom de la bibliothèque (défaut: Ma Bibliothèque): ").strip()
    if not nom_bibli:
        nom_bibli = "Ma Bibliothèque"

    return Bibliotheque(nom_bibli)


def gerer_ajout_livre(bibli):
    """Gère l'ajout d'un livre."""
    afficher_titre("AJOUTER UN LIVRE")
    titre, auteur, annee = saisir_livre()
    if titre and auteur and annee:
        bibli.ajouter_livre(titre, auteur, annee)


def gerer_emprunt_livre(bibli):
    """Gère l'emprunt d'un livre."""
    afficher_titre("EMPRUNTER UN LIVRE")
    bibli.lister_livres("disponibles")
    id_livre = saisir_entier("ID du livre à emprunter: ")
    emprunteur = input("Nom de l'emprunteur: ").strip()
    if not emprunteur:
        print("✗ Le nom de l'emprunteur ne peut pas être vide")
        return
    bibli.emprunter_livre(id_livre, emprunteur)


def gerer_retour_livre(bibli):
    """Gère le retour d'un livre."""
    afficher_titre("RETOURNER UN LIVRE")
    bibli.lister_livres("empruntes")
    id_livre = saisir_entier("ID du livre à retourner: ")
    bibli.retourner_livre(id_livre)


def gerer_suppression_livre(bibli):
    """Gère la suppression d'un livre."""
    afficher_titre("SUPPRIMER UN LIVRE")
    bibli.lister_livres("tous")
    id_livre = saisir_entier("ID du livre à supprimer: ")
    if confirmer_action("Êtes-vous sûr?"):
        bibli.supprimer_livre(id_livre)
    else:
        print("Suppression annulée")


def main():
    """Fonction principale avec boucle interactive."""
    bibli = initialiser_bibliotheque()

    while True:
        afficher_menu()
        choix = input("\nChoisissez une option: ").strip()

        try:
            if choix == "1":
                gerer_ajout_livre(bibli)

            elif choix == "2":
                bibli.lister_livres("tous")

            elif choix == "3":
                bibli.lister_livres("disponibles")

            elif choix == "4":
                bibli.lister_livres("empruntes")

            elif choix == "5":
                gerer_emprunt_livre(bibli)

            elif choix == "6":
                gerer_retour_livre(bibli)

            elif choix == "7":
                gerer_suppression_livre(bibli)

            elif choix == "8":
                # Sauvegarder et quitter
                bibli.sauvegarder_donnees()
                print("\n✓ Au revoir!")
                break

            elif choix == "0":
                # Quitter sans sauvegarder
                if confirmer_action("Quitter sans sauvegarder?"):
                    print("\n✓ Au revoir!")
                    break

            else:
                print("✗ Option invalide. Veuillez choisir entre 0 et 8")

        except KeyboardInterrupt:
            print("\n\n✗ Programme interrompu par l'utilisateur")
            break
        except Exception as e:
            print(f"✗ Erreur: {e}")


if __name__ == "__main__":
    main()