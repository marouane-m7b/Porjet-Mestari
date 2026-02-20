"""
TSP Model and Instance Generation
"""
import numpy as np
import random
from typing import List, Tuple

class TSPInstance:
    """Represents a TSP instance with cities and distances"""
    
    def __init__(self, n_cities: int, name: str = "TSP", seed: int = None):
        self.n_cities = n_cities
        self.name = name
        self.cities = []
        self.distance_matrix = None
        
        if seed is not None:
            np.random.seed(seed)
            random.seed(seed)
    
    def generate_random_cities(self, max_coord: float = 100.0):
        """Generate random city coordinates in [0, max_coord] x [0, max_coord]"""
        self.cities = [(np.random.uniform(0, max_coord), 
                       np.random.uniform(0, max_coord)) 
                      for _ in range(self.n_cities)]
        self._compute_distance_matrix()
    
    def load_cities(self, coordinates: List[Tuple[float, float]]):
        """Load cities from given coordinates"""
        self.cities = coordinates
        self.n_cities = len(coordinates)
        self._compute_distance_matrix()
    
    def _compute_distance_matrix(self):
        """Compute Euclidean distance matrix"""
        n = self.n_cities
        self.distance_matrix = np.zeros((n, n))
        
        for i in range(n):
            for j in range(i+1, n):
                dist = self._euclidean_distance(self.cities[i], self.cities[j])
                self.distance_matrix[i][j] = dist
                self.distance_matrix[j][i] = dist
    
    def _euclidean_distance(self, city1: Tuple[float, float], 
                           city2: Tuple[float, float]) -> float:
        """Calculate Euclidean distance between two cities"""
        return np.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)
    
    def tour_length(self, tour: List[int]) -> float:
        """Calculate total length of a tour"""
        length = 0.0
        n = len(tour)
        for k in range(n):
            i = tour[k]
            j = tour[(k + 1) % n]
            length += self.distance_matrix[i][j]
        return length
    
    def random_tour(self) -> List[int]:
        """Generate a random tour (permutation)"""
        tour = list(range(self.n_cities))
        random.shuffle(tour)
        return tour
    
    def nearest_neighbor_tour(self, start: int = 0) -> List[int]:
        """Generate tour using nearest neighbor heuristic"""
        tour = [start]
        unvisited = set(range(self.n_cities))
        unvisited.remove(start)
        
        current = start
        while unvisited:
            nearest = min(unvisited, key=lambda city: self.distance_matrix[current][city])
            tour.append(nearest)
            unvisited.remove(nearest)
            current = nearest
        
        return tour
