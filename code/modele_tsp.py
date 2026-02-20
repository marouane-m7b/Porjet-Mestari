"""
Modèle TSP - Représentation du problème du voyageur de commerce
"""
import numpy as np
import random
from typing import List, Tuple

class InstanceTSP:
    """Représente une instance TSP avec des villes et des distances"""
    
    def __init__(self, nb_villes: int, nom: str = "TSP", graine: int = None):
        self.nb_villes = nb_villes
        self.nom = nom
        self.villes = []
        self.matrice_distances = None
        
        if graine is not None:
            np.random.seed(graine)
            random.seed(graine)
    
    def generer_villes_aleatoires(self, coord_max: float = 100.0):
        """Générer des coordonnées de villes aléatoires dans [0, coord_max] x [0, coord_max]"""
        self.villes = [(np.random.uniform(0, coord_max), 
                       np.random.uniform(0, coord_max)) 
                      for _ in range(self.nb_villes)]
        self._calculer_matrice_distances()
    
    def charger_villes(self, villes: List[Tuple[float, float]]):
        """Charger les villes à partir d'une liste de coordonnées"""
        self.villes = villes
        self.nb_villes = len(villes)
        self._calculer_matrice_distances()
    
    def _calculer_matrice_distances(self):
        """Calculer la matrice des distances euclidiennes"""
        n = self.nb_villes
        self.matrice_distances = np.zeros((n, n))
        
        for i in range(n):
            for j in range(i+1, n):
                dist = self._distance_euclidienne(self.villes[i], self.villes[j])
                self.matrice_distances[i][j] = dist
                self.matrice_distances[j][i] = dist
    
    @staticmethod
    def _distance_euclidienne(ville1: Tuple[float, float], 
                             ville2: Tuple[float, float]) -> float:
        """Calculer la distance euclidienne entre deux villes"""
        return np.sqrt((ville1[0] - ville2[0])**2 + (ville1[1] - ville2[1])**2)
    
    def longueur_tour(self, tour: List[int]) -> float:
        """Calculer la longueur totale d'un tour"""
        longueur = 0.0
        n = len(tour)
        for k in range(n):
            ville_depart = tour[k]
            ville_arrivee = tour[(k + 1) % n]
            longueur += self.matrice_distances[ville_depart][ville_arrivee]
        return longueur
    
    def tour_aleatoire(self) -> List[int]:
        """Générer un tour aléatoire (permutation)"""
        tour = list(range(self.nb_villes))
        random.shuffle(tour)
        return tour
    
    def sauvegarder_fichier(self, nom_fichier: str):
        """Sauvegarder l'instance dans un fichier"""
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            f.write(f"{self.nom}\n")
            f.write(f"{self.nb_villes}\n")
            for i, (x, y) in enumerate(self.villes):
                f.write(f"{i} {x:.6f} {y:.6f}\n")
    
    def charger_fichier(self, nom_fichier: str):
        """Charger l'instance depuis un fichier"""
        with open(nom_fichier, 'r', encoding='utf-8') as f:
            self.nom = f.readline().strip()
            self.nb_villes = int(f.readline().strip())
            self.villes = []
            for ligne in f:
                parties = ligne.strip().split()
                if len(parties) >= 3:
                    x, y = float(parties[1]), float(parties[2])
                    self.villes.append((x, y))
        self._calculer_matrice_distances()
