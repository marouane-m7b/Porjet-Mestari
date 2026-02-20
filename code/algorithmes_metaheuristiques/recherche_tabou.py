"""
Recherche Tabou pour le TSP (Bonus)
"""
from typing import List, Tuple
from .base_metaheuristique import MetaheuristiqueBase
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modele_tsp import InstanceTSP


class RechercheTabou(MetaheuristiqueBase):
    """Recherche Tabou pour le TSP (Bonus)"""
    
    def __init__(self, instance: InstanceTSP, tenure_tabou: int = 10):
        super().__init__(instance)
        self.tenure_tabou = tenure_tabou
    
    def voisins_swap(self, tour: List[int]) -> List[Tuple[List[int], Tuple[int, int]]]:
        """Générer tous les voisins par swap avec information du mouvement"""
        voisins = []
        n = len(tour)
        for i in range(n):
            for j in range(i+1, n):
                voisin = tour.copy()
                voisin[i], voisin[j] = voisin[j], voisin[i]
                voisins.append((voisin, (i, j)))
        return voisins
    
    def executer(self, tour_initial: List[int] = None, max_eval: int = 10000) -> Tuple[List[int], float]:
        """Exécuter la recherche tabou"""
        self.reinitialiser_stats()
        
        if tour_initial is None:
            tour_courant = self.instance.tour_aleatoire()
        else:
            tour_courant = tour_initial.copy()
        
        cout_courant = self.evaluer(tour_courant)
        self.meilleur_tour = tour_courant.copy()
        self.meilleur_cout = cout_courant
        
        liste_tabou = []
        
        while self.evaluations < max_eval:
            voisins = self.voisins_swap(tour_courant)
            
            meilleur_voisin = None
            cout_meilleur_voisin = float('inf')
            meilleur_mouvement = None
            
            # Chercher le meilleur voisin non-tabou
            for voisin, mouvement in voisins:
                if self.evaluations >= max_eval:
                    break
                
                cout_voisin = self.evaluer(voisin)
                
                # Accepter si non-tabou ou si critère d'aspiration
                if mouvement not in liste_tabou or cout_voisin < self.meilleur_cout:
                    if cout_voisin < cout_meilleur_voisin:
                        meilleur_voisin = voisin
                        cout_meilleur_voisin = cout_voisin
                        meilleur_mouvement = mouvement
            
            if meilleur_voisin is None:
                break
            
            # Mettre à jour la solution courante
            tour_courant = meilleur_voisin
            cout_courant = cout_meilleur_voisin
            
            # Mettre à jour la meilleure solution
            if cout_courant < self.meilleur_cout:
                self.meilleur_tour = tour_courant.copy()
                self.meilleur_cout = cout_courant
            
            # Mettre à jour la liste tabou
            liste_tabou.append(meilleur_mouvement)
            if len(liste_tabou) > self.tenure_tabou:
                liste_tabou.pop(0)
            
            self.historique.append(cout_courant)
        
        return self.meilleur_tour, self.meilleur_cout
