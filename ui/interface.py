from datetime import datetime


def afficher_menu():
    """Affiche le menu principal."""
    print("\n" + "=" * 70)
    print("🏛️  GESTION DE BIBLIOTHÈQUE - MENU PRINCIPAL")
    print("=" * 70)
    print("1. Ajouter un livre")
    print("2. Lister tous les livres")
    print("3. Lister les livres disponibles")
    print("4. Lister les livres empruntés")
    print("5. Emprunter un livre")
    print("6. Retourner un livre")
    print("7. Supprimer un livre")
    print("8. Sauvegarder et quitter")
    print("0. Quitter sans sauvegarder")
    print("=" * 70)


def saisir_entier(message, min_val=None, max_val=None):
    """Saisit et valide un entier."""
    while True:
        try:
            valeur = int(input(message))
            if min_val is not None and valeur < min_val:
                print(f"✗ La valeur doit être au moins {min_val}")
                continue
            if max_val is not None and valeur > max_val:
                print(f"✗ La valeur doit être au maximum {max_val}")
                continue
            return valeur
        except ValueError:
            print("✗ Veuillez entrer un nombre valide")


def afficher_titre(titre):
    """Affiche un titre de section."""
    print(f"\n--- {titre} ---")


def saisir_livre():
    """Saisit les informations d'un livre."""
    titre = input("Titre du livre: ").strip()
    if not titre:
        print("✗ Le titre ne peut pas être vide")
        return None, None, None

    auteur = input("Auteur du livre: ").strip()
    if not auteur:
        print("✗ L'auteur ne peut pas être vide")
        return None, None, None

    try:
        annee = saisir_entier("Année de publication: ", min_val=0, max_val=datetime.now().year)
        return titre, auteur, annee
    except ValueError:
        return None, None, None


def confirmer_action(message):
    """Demande une confirmation à l'utilisateur."""
    confirmation = input(f"{message} (oui/non): ").strip().lower()
    return confirmation == "oui"