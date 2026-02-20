"""
Recuit Simulé pour le TSP
"""
import random
import numpy as np
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class RecuitSimule(MetaheuristiqueBase):
    """Recuit Simulé pour le TSP"""
    
    def __init__(self, instance: InstanceTSP, T0: float = 100.0, 
                 alpha: float = 0.95, T_min: float = 0.01):
        super().__init__(instance)
        self.T0 = T0
        self.alpha = alpha
        self.T_min = T_min
    
    def voisin_swap(self, tour: List[int]) -> List[int]:
        """Générer un voisin aléatoire par swap"""
        voisin = tour.copy()
        n = len(tour)
        i, j = random.sample(range(n), 2)
        voisin[i], voisin[j] = voisin[j], voisin[i]
        return voisin
    
    def executer(self, tour_initial: List[int] = None, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter le recuit simulé"""
        self.reinitialiser_stats()
        
        if tour_initial is None:
            tour_courant = self.instance.tour_aleatoire()
        else:
            tour_courant = tour_initial.copy()
        
        cout_courant = self.evaluer(tour_courant)
        self.meilleur_tour = tour_courant.copy()
        self.meilleur_cout = cout_courant
        
        T = self.T0
        
        while T > self.T_min and self.evaluations < max_eval:
            # Générer un voisin
            voisin = self.voisin_swap(tour_courant)
            cout_voisin = self.evaluer(voisin)
            
            delta = cout_voisin - cout_courant
            
            # Critère d'acceptation
            if delta <= 0:
                # Amélioration: toujours accepter
                tour_courant = voisin
                cout_courant = cout_voisin
                
                if cout_courant < self.meilleur_cout:
                    self.meilleur_tour = tour_courant.copy()
                    self.meilleur_cout = cout_courant
            else:
                # Dégradation: accepter avec probabilité
                prob = np.exp(-delta / T)
                if random.random() < prob:
                    tour_courant = voisin
                    cout_courant = cout_voisin
            
            self.historique.append(cout_courant)
            
            # Refroidissement
            T *= self.alpha
        
        return self.meilleur_tour, self.meilleur_cout
