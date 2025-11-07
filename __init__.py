"""
Package principal pour le système de gestion de bibliothèque.
"""

__version__ = "1.0.0"
__author__ = "Votre Nom"

from core.bibliotheque import Bibliotheque
from models.livre import Livre

__all__ = ['Bibliotheque', 'Livre']