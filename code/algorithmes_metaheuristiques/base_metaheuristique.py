"""
Classe de base pour les métaheuristiques
"""
from typing import List
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class MetaheuristiqueBase:
    """Classe de base pour les métaheuristiques"""
    
    def __init__(self, instance: InstanceTSP):
        self.instance = instance
        self.evaluations = 0
        self.meilleur_tour = None
        self.meilleur_cout = float('inf')
        self.historique = []
    
    def evaluer(self, tour: List[int]) -> float:
        """Évaluer le tour et incrémenter le compteur"""
        self.evaluations += 1
        return self.instance.longueur_tour(tour)
    
    def reinitialiser_stats(self):
        """Réinitialiser les statistiques"""
        self.evaluations = 0
        self.meilleur_tour = None
        self.meilleur_cout = float('inf')
        self.historique = []
