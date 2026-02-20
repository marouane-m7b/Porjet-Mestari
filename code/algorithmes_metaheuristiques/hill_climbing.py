"""
Hill Climbing pour le TSP
"""
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class HillClimbing(MetaheuristiqueBase):
    """Hill Climbing avec voisinage swap"""
    
    def __init__(self, instance: InstanceTSP, type_amelioration: str = 'meilleur'):
        super().__init__(instance)
        self.type_amelioration = type_amelioration
    
    def voisins_swap(self, tour: List[int]) -> List[List[int]]:
        """Générer tous les voisins par swap"""
        voisins = []
        n = len(tour)
        for i in range(n):
            for j in range(i+1, n):
                voisin = tour.copy()
                voisin[i], voisin[j] = voisin[j], voisin[i]
                voisins.append(voisin)
        return voisins
    
    def executer(self, tour_initial: List[int] = None, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter le hill climbing"""
        self.reinitialiser_stats()
        
        if tour_initial is None:
            tour_courant = self.instance.tour_aleatoire()
        else:
            tour_courant = tour_initial.copy()
        
        cout_courant = self.evaluer(tour_courant)
        self.meilleur_tour = tour_courant.copy()
        self.meilleur_cout = cout_courant
        self.historique.append(cout_courant)
        
        ameliore = True
        while ameliore and self.evaluations < max_eval:
            ameliore = False
            voisins = self.voisins_swap(tour_courant)
            
            if self.type_amelioration == 'meilleur':
                # Meilleure amélioration
                meilleur_voisin = None
                cout_meilleur_voisin = cout_courant
                
                for voisin in voisins:
                    if self.evaluations >= max_eval:
                        break
                    cout_voisin = self.evaluer(voisin)
                    if cout_voisin < cout_meilleur_voisin:
                        meilleur_voisin = voisin
                        cout_meilleur_voisin = cout_voisin
                        ameliore = True
                
                if ameliore:
                    tour_courant = meilleur_voisin
                    cout_courant = cout_meilleur_voisin
                    self.meilleur_tour = tour_courant.copy()
                    self.meilleur_cout = cout_courant
                    self.historique.append(cout_courant)
            
            else:
                # Première amélioration
                for voisin in voisins:
                    if self.evaluations >= max_eval:
                        break
                    cout_voisin = self.evaluer(voisin)
                    if cout_voisin < cout_courant:
                        tour_courant = voisin
                        cout_courant = cout_voisin
                        self.meilleur_tour = tour_courant.copy()
                        self.meilleur_cout = cout_courant
                        self.historique.append(cout_courant)
                        ameliore = True
                        break
        
        return self.meilleur_tour, self.meilleur_cout
