"""
ILS (Iterated Local Search) pour le TSP
Recherche locale itérée avec perturbations
"""
import random
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
from .hill_climbing import HillClimbing
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class ILS(MetaheuristiqueBase):
    """ILS pour le TSP"""
    
    def __init__(self, instance: InstanceTSP, perturbation_force: int = 4):
        super().__init__(instance)
        self.perturbation_force = perturbation_force  # Nombre de swaps pour perturber
    
    def perturbation(self, tour: List[int]) -> List[int]:
        """Perturber une solution en effectuant plusieurs swaps aléatoires"""
        tour_perturbe = tour.copy()
        n = len(tour)
        
        for _ in range(self.perturbation_force):
            i, j = random.sample(range(n), 2)
            tour_perturbe[i], tour_perturbe[j] = tour_perturbe[j], tour_perturbe[i]
        
        return tour_perturbe
    
    def critere_acceptation(self, cout_nouveau: float, cout_courant: float, 
                           cout_meilleur: float) -> bool:
        """Critère d'acceptation de la nouvelle solution"""
        # Accepter si meilleur que la solution courante
        # ou si meilleur que la meilleure solution globale
        return cout_nouveau < cout_courant or cout_nouveau < cout_meilleur
    
    def executer(self, tour_initial: List[int] = None, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter ILS"""
        self.reinitialiser_stats()
        
        # Solution initiale
        if tour_initial is None:
            tour_initial = self.instance.tour_aleatoire()
        
        # Recherche locale initiale
        hc = HillClimbing(self.instance, type_amelioration='meilleur')
        tour_courant, cout_courant = hc.executer(tour_initial=tour_initial, max_eval=2000)
        self.evaluations += hc.evaluations
        
        self.meilleur_tour = tour_courant.copy()
        self.meilleur_cout = cout_courant
        self.historique.append(cout_courant)
        
        nb_iterations = 0
        max_iterations = 20
        
        while self.evaluations < max_eval and nb_iterations < max_iterations:
            # Perturbation
            tour_perturbe = self.perturbation(tour_courant)
            
            # Recherche locale sur la solution perturbée
            max_eval_local = min(2000, max_eval - self.evaluations)
            hc = HillClimbing(self.instance, type_amelioration='meilleur')
            tour_local, cout_local = hc.executer(
                tour_initial=tour_perturbe,
                max_eval=max_eval_local
            )
            self.evaluations += hc.evaluations
            
            # Critère d'acceptation
            if self.critere_acceptation(cout_local, cout_courant, self.meilleur_cout):
                tour_courant = tour_local
                cout_courant = cout_local
                
                # Mettre à jour la meilleure solution
                if cout_courant < self.meilleur_cout:
                    self.meilleur_tour = tour_courant.copy()
                    self.meilleur_cout = cout_courant
            
            self.historique.append(cout_courant)
            nb_iterations += 1
        
        return self.meilleur_tour, self.meilleur_cout
