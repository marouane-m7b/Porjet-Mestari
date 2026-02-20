"""
Hill Climbing Multi-Départ pour le TSP
"""
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
from .hill_climbing import HillClimbing
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class HillClimbingMultiDemarrage(MetaheuristiqueBase):
    """Hill Climbing Multi-départ"""
    
    def __init__(self, instance: InstanceTSP, type_amelioration: str = 'meilleur'):
        super().__init__(instance)
        self.type_amelioration = type_amelioration
    
    def executer(self, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter le hill climbing multi-départ"""
        self.reinitialiser_stats()
        
        nb_departs = 10
        max_eval_par_depart = max_eval // nb_departs
        
        for depart in range(nb_departs):
            if self.evaluations >= max_eval:
                break
            
            # Créer une nouvelle instance de Hill Climbing
            hc = HillClimbing(self.instance, self.type_amelioration)
            tour, cout = hc.executer(max_eval=max_eval_par_depart)
            
            # Mettre à jour les statistiques
            self.evaluations += hc.evaluations
            
            if cout < self.meilleur_cout:
                self.meilleur_cout = cout
                self.meilleur_tour = tour.copy()
            
            self.historique.append(cout)
        
        return self.meilleur_tour, self.meilleur_cout
