"""
VNS (Variable Neighborhood Search) pour le TSP
Recherche à voisinages variables
"""
import random
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class VNS(MetaheuristiqueBase):
    """VNS pour le TSP"""
    
    def __init__(self, instance: InstanceTSP, k_max: int = 5):
        super().__init__(instance)
        self.k_max = k_max  # Nombre de structures de voisinage
    
    def voisin_swap_k(self, tour: List[int], k: int) -> List[int]:
        """Générer un voisin en effectuant k swaps aléatoires"""
        voisin = tour.copy()
        n = len(tour)
        for _ in range(k):
            i, j = random.sample(range(n), 2)
            voisin[i], voisin[j] = voisin[j], voisin[i]
        return voisin
    
    def recherche_locale_best(self, tour: List[int], max_eval_local: int) -> Tuple[List[int], float]:
        """Recherche locale avec best improvement"""
        tour_courant = tour.copy()
        cout_courant = self.evaluer(tour_courant)
        evals_locales = 1
        
        ameliore = True
        while ameliore and evals_locales < max_eval_local:
            ameliore = False
            n = len(tour_courant)
            
            meilleur_voisin = None
            cout_meilleur_voisin = cout_courant
            
            # Explorer le voisinage swap
            for i in range(n):
                for j in range(i+1, n):
                    if evals_locales >= max_eval_local:
                        break
                    
                    voisin = tour_courant.copy()
                    voisin[i], voisin[j] = voisin[j], voisin[i]
                    cout_voisin = self.evaluer(voisin)
                    evals_locales += 1
                    
                    if cout_voisin < cout_meilleur_voisin:
                        meilleur_voisin = voisin
                        cout_meilleur_voisin = cout_voisin
                        ameliore = True
                
                if evals_locales >= max_eval_local:
                    break
            
            if ameliore:
                tour_courant = meilleur_voisin
                cout_courant = cout_meilleur_voisin
        
        return tour_courant, cout_courant
    
    def executer(self, tour_initial: List[int] = None, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter VNS"""
        self.reinitialiser_stats()
        
        if tour_initial is None:
            tour_courant = self.instance.tour_aleatoire()
        else:
            tour_courant = tour_initial.copy()
        
        cout_courant = self.evaluer(tour_courant)
        self.meilleur_tour = tour_courant.copy()
        self.meilleur_cout = cout_courant
        
        while self.evaluations < max_eval:
            k = 1
            
            while k <= self.k_max and self.evaluations < max_eval:
                # Shaking: générer un voisin dans le k-ième voisinage
                tour_voisin = self.voisin_swap_k(tour_courant, k)
                
                # Recherche locale
                max_eval_local = min(1000, max_eval - self.evaluations)
                tour_local, cout_local = self.recherche_locale_best(tour_voisin, max_eval_local)
                
                # Move or not
                if cout_local < cout_courant:
                    tour_courant = tour_local
                    cout_courant = cout_local
                    k = 1  # Recommencer avec le premier voisinage
                    
                    if cout_courant < self.meilleur_cout:
                        self.meilleur_tour = tour_courant.copy()
                        self.meilleur_cout = cout_courant
                else:
                    k += 1  # Passer au voisinage suivant
                
                self.historique.append(cout_courant)
        
        return self.meilleur_tour, self.meilleur_cout
