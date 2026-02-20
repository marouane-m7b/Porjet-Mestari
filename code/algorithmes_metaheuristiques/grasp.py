"""
GRASP (Greedy Randomized Adaptive Search Procedure) pour le TSP
Construction gloutonne randomisée + Hill Climbing
"""
import random
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
from .hill_climbing import HillClimbing
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class GRASP(MetaheuristiqueBase):
    """GRASP pour le TSP"""
    
    def __init__(self, instance: InstanceTSP, alpha: float = 0.3):
        super().__init__(instance)
        self.alpha = alpha  # Paramètre de randomisation (0 = glouton pur, 1 = aléatoire pur)
    
    def construction_gloutonne_randomisee(self) -> List[int]:
        """Construire une solution avec une heuristique gloutonne randomisée"""
        n = self.instance.nb_villes
        non_visites = list(range(n))
        
        # Commencer par une ville aléatoire
        ville_courante = random.choice(non_visites)
        tour = [ville_courante]
        non_visites.remove(ville_courante)
        
        while non_visites:
            # Calculer les distances vers toutes les villes non visitées
            distances = []
            for ville in non_visites:
                dist = self.instance.matrice_distances[ville_courante][ville]
                distances.append((ville, dist))
            
            # Trier par distance croissante
            distances.sort(key=lambda x: x[1])
            
            # Créer une liste restreinte de candidats (RCL)
            d_min = distances[0][1]
            d_max = distances[-1][1]
            seuil = d_min + self.alpha * (d_max - d_min)
            
            rcl = [ville for ville, dist in distances if dist <= seuil]
            
            # Choisir aléatoirement dans la RCL
            ville_suivante = random.choice(rcl)
            tour.append(ville_suivante)
            non_visites.remove(ville_suivante)
            ville_courante = ville_suivante
        
        return tour
    
    def executer(self, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter GRASP"""
        self.reinitialiser_stats()
        
        nb_iterations = 10
        max_eval_par_iteration = max_eval // nb_iterations
        
        for iteration in range(nb_iterations):
            if self.evaluations >= max_eval:
                break
            
            # Phase de construction
            tour_initial = self.construction_gloutonne_randomisee()
            cout_initial = self.evaluer(tour_initial)
            
            # Phase de recherche locale (Hill Climbing)
            hc = HillClimbing(self.instance, type_amelioration='meilleur')
            tour_ameliore, cout_ameliore = hc.executer(
                tour_initial=tour_initial,
                max_eval=max_eval_par_iteration - 1
            )
            
            self.evaluations += hc.evaluations
            
            # Mettre à jour la meilleure solution
            if cout_ameliore < self.meilleur_cout:
                self.meilleur_cout = cout_ameliore
                self.meilleur_tour = tour_ameliore.copy()
            
            self.historique.append(cout_ameliore)
        
        return self.meilleur_tour, self.meilleur_cout
