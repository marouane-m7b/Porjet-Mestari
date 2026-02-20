"""
Implémentations des métaheuristiques pour le TSP
"""
import random
import numpy as np
from typing import List, Tuple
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
            
            hc = HillClimbing(self.instance, self.type_amelioration)
            tour, cout = hc.executer(max_eval=max_eval_par_depart)
            
            self.evaluations += hc.evaluations
            
            if cout < self.meilleur_cout:
                self.meilleur_cout = cout
                self.meilleur_tour = tour.copy()
            
            self.historique.append(cout)
        
        return self.meilleur_tour, self.meilleur_cout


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
            voisin = self.voisin_swap(tour_courant)
            cout_voisin = self.evaluer(voisin)
            
            delta = cout_voisin - cout_courant
            
            if delta <= 0:
                tour_courant = voisin
                cout_courant = cout_voisin
                
                if cout_courant < self.meilleur_cout:
                    self.meilleur_tour = tour_courant.copy()
                    self.meilleur_cout = cout_courant
            else:
                prob = np.exp(-delta / T)
                if random.random() < prob:
                    tour_courant = voisin
                    cout_courant = cout_voisin
            
            self.historique.append(cout_courant)
            T *= self.alpha
        
        return self.meilleur_tour, self.meilleur_cout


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
            
            for voisin, mouvement in voisins:
                if self.evaluations >= max_eval:
                    break
                
                cout_voisin = self.evaluer(voisin)
                
                if mouvement not in liste_tabou or cout_voisin < self.meilleur_cout:
                    if cout_voisin < cout_meilleur_voisin:
                        meilleur_voisin = voisin
                        cout_meilleur_voisin = cout_voisin
                        meilleur_mouvement = mouvement
            
            if meilleur_voisin is None:
                break
            
            tour_courant = meilleur_voisin
            cout_courant = cout_meilleur_voisin
            
            if cout_courant < self.meilleur_cout:
                self.meilleur_tour = tour_courant.copy()
                self.meilleur_cout = cout_courant
            
            liste_tabou.append(meilleur_mouvement)
            if len(liste_tabou) > self.tenure_tabou:
                liste_tabou.pop(0)
            
            self.historique.append(cout_courant)
        
        return self.meilleur_tour, self.meilleur_cout
