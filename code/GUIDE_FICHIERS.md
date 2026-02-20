# Guide des Fichiers Python du Projet TSP

## 📁 Structure Générale

```
code/
├── Fichiers Principaux
│   ├── modele_tsp.py
│   ├── algorithmes.py
│   ├── experimentation.py
│   ├── visualisation.py
│   ├── analyse.py
│   └── graphiques_avances.py
│
├── Scripts d'Exécution
│   ├── tout_generer.py
│   ├── tester_tout.py
│   └── tester_nouveaux_algos.py
│
└── Package des Algorithmes
    └── algorithmes_metaheuristiques/
        ├── __init__.py
        ├── base_metaheuristique.py
        ├── hill_climbing_best.py
        ├── hill_climbing_first.py
        ├── hill_climbing_multi.py
        ├── recuit_simule.py
        ├── recherche_tabou.py
        ├── grasp.py
        ├── vns.py
        └── ils.py
```

---

## 🎯 Fichiers Principaux

### 1. `modele_tsp.py`
**Rôle:** Modèle de base du problème TSP

**Contenu:**
- Classe `InstanceTSP`: représente une instance du problème
- Gestion des villes (coordonnées x, y)
- Calcul de la matrice des distances euclidiennes
- Calcul de la longueur d'un tour
- Génération de tours aléatoires
- Sauvegarde/chargement de fichiers .tsp

**Fonctions principales:**
```python
generer_villes_aleatoires()  # Créer des villes aléatoires
calculer_matrice_distances()  # Calculer toutes les distances
longueur_tour(tour)           # Calculer le coût d'un tour
tour_aleatoire()              # Générer un tour aléatoire
sauvegarder_fichier()         # Sauver en format .tsp
charger_fichier()             # Charger depuis .tsp
```

**Utilisation:**
```python
instance = InstanceTSP(20, 'Instance_A', 42)
instance.generer_villes_aleatoires(coord_max=100.0)
instance.sauvegarder_fichier('donnees/Instance_A.tsp')
```

---

### 2. `algorithmes.py`
**Rôle:** Point d'entrée pour importer tous les algorithmes

**Contenu:**
- Importe les 8 classes d'algorithmes depuis le package
- Permet d'utiliser les algorithmes facilement

**Classes exportées:**
- `HillClimbingBest`
- `HillClimbingFirst`
- `HillClimbingMultiDemarrage`
- `RecuitSimule`
- `RechercheTabou`
- `GRASP`
- `VNS`
- `ILS`

**Utilisation:**
```python
from algorithmes import HillClimbingBest, RecuitSimule

algo = HillClimbingBest(instance)
tour, cout = algo.executer(max_eval=10000)
```

---

### 3. `experimentation.py`
**Rôle:** Framework pour exécuter les expériences

**Contenu:**
- Classe `Experimentation`: gère l'exécution des algorithmes
- Exécute chaque algorithme 30 fois
- Collecte les statistiques (coût, temps, évaluations)
- Sauvegarde les résultats en JSON

**Fonctions principales:**
```python
executer_algorithme()           # Exécuter 1 algo 30 fois
executer_toutes_experiences()   # Exécuter les 8 algos
afficher_resume()               # Afficher tableau récapitulatif
sauvegarder_resultats()         # Sauver en JSON
```

**Ce qu'il fait:**
1. Charge une instance TSP
2. Exécute chaque algorithme 30 fois avec max_eval=10000
3. Calcule: meilleur, moyen, écart-type, temps
4. Sauvegarde dans `resultats/Instance_X_resultats.json`

**Utilisation:**
```python
exp = Experimentation(instance)
exp.executer_toutes_experiences(nb_executions=30, max_eval=10000)
exp.afficher_resume()
exp.sauvegarder_resultats('resultats/Instance_A_resultats.json')
```

---

### 4. `visualisation.py`
**Rôle:** Génération des graphiques de base

**Contenu:**
- Fonction `tracer_tour_tsp()`: dessiner un tour TSP
- Fonction `tracer_boites_comparaison()`: boxplots des algorithmes
- Fonction `creer_tableau_resume()`: tableau récapitulatif
- Fonction `generer_tous_graphiques()`: générer tous les graphiques

**Graphiques générés:**
- `Instance_X_comparaison.png`: boxplots comparant les 8 algorithmes
- `Instance_X_resume.png`: tableau avec statistiques

**Utilisation:**
```python
generer_tous_graphiques(instance, resultats, 'resultats')
```

---

### 5. `graphiques_avances.py`
**Rôle:** Génération des graphiques d'analyse avancée

**Contenu:**
- `graphique_temps_vs_qualite()`: compromis temps/qualité
- `graphique_passage_echelle()`: évolution avec la taille
- `graphique_robustesse()`: comparaison des écarts-types
- `graphique_heatmap_performances()`: heatmap des performances

**Graphiques générés:**
- `temps_vs_qualite.png`: scatter plot temps vs coût
- `passage_echelle.png`: 2 graphiques (temps et qualité vs taille)
- `robustesse.png`: barres comparant les écarts-types
- `heatmap_performances.png`: heatmap des performances relatives

**Utilisation:**
```python
generer_tous_graphiques_avances()
```

---

### 6. `analyse.py`
**Rôle:** Analyse textuelle des résultats

**Contenu:**
- Fonction `analyser_resultats()`: analyse complète
- Identifie le meilleur algorithme par instance
- Identifie l'algorithme le plus rapide
- Identifie l'algorithme le plus cohérent
- Affiche des conclusions et recommandations

**Ce qu'il affiche:**
- Meilleur algorithme (par coût moyen)
- Algorithme le plus rapide
- Algorithme le plus cohérent (écart-type minimal)
- Meilleure solution unique trouvée
- Conclusions détaillées pour chaque algorithme
- Recommandations par taille d'instance

**Utilisation:**
```python
analyser_resultats()
```

---

## 🚀 Scripts d'Exécution

### 7. `tout_generer.py`
**Rôle:** Script maître qui exécute tout le pipeline

**Ce qu'il fait:**
1. Exécute `experimentation.py` (720 exécutions)
2. Exécute `visualisation.py` (graphiques de base)
3. Exécute `graphiques_avances.py` (graphiques avancés)
4. Exécute `analyse.py` (analyse textuelle)

**Avantages:**
- Un seul script pour tout générer
- Gestion des erreurs à chaque étape
- Affiche un résumé final

**Utilisation:**
```bash
python tout_generer.py
```

---

### 8. `tester_tout.py`
**Rôle:** Script de test pour vérifier que tout fonctionne

**Ce qu'il teste:**
1. Imports de tous les modules
2. Création d'une instance TSP
3. Exécution rapide de chaque algorithme (50 évaluations)
4. Framework expérimental

**Utilisation:**
```bash
python tester_tout.py
```

---

### 9. `tester_nouveaux_algos.py`
**Rôle:** Script pour tester les 3 nouveaux algorithmes (GRASP, VNS, ILS)

**Ce qu'il fait:**
- Crée une petite instance de test (15 villes)
- Teste GRASP, VNS, ILS avec 1000 évaluations
- Affiche les résultats

**Utilisation:**
```bash
python tester_nouveaux_algos.py
```

---

## 📦 Package des Algorithmes

### 10. `algorithmes_metaheuristiques/__init__.py`
**Rôle:** Initialisation du package

**Contenu:**
- Importe toutes les classes d'algorithmes
- Définit `__all__` pour les exports

---

### 11. `base_metaheuristique.py`
**Rôle:** Classe de base pour tous les algorithmes

**Contenu:**
- Classe `MetaheuristiqueBase`: classe abstraite
- Attributs communs: instance, meilleur_tour, meilleur_cout, evaluations
- Méthode `evaluer()`: évaluer un tour
- Méthode `reinitialiser_stats()`: réinitialiser les compteurs
- Méthode abstraite `executer()`: à implémenter par les sous-classes

**Héritage:**
```
MetaheuristiqueBase
├── HillClimbingBest
├── HillClimbingFirst
├── HillClimbingMultiDemarrage
├── RecuitSimule
├── RechercheTabou
├── GRASP
├── VNS
└── ILS
```

---

### 12. `hill_climbing_best.py`
**Rôle:** Hill Climbing avec meilleure amélioration

**Algorithme:**
1. Partir d'un tour aléatoire
2. Explorer TOUS les voisins (swap de 2 villes)
3. Choisir le MEILLEUR voisin améliorant
4. Répéter jusqu'à optimum local

**Paramètres:**
- `max_eval`: budget d'évaluations (défaut: 10000)

**Caractéristiques:**
- Plus lent (explore tout le voisinage)
- Trouve souvent de meilleures solutions locales
- Bon pour petites instances

---

### 13. `hill_climbing_first.py`
**Rôle:** Hill Climbing avec première amélioration

**Algorithme:**
1. Partir d'un tour aléatoire
2. Explorer les voisins un par un
3. Accepter le PREMIER voisin améliorant trouvé
4. Répéter jusqu'à optimum local

**Paramètres:**
- `max_eval`: budget d'évaluations (défaut: 10000)

**Caractéristiques:**
- Plus rapide (s'arrête au premier voisin améliorant)
- Exploration plus dynamique
- Bon compromis vitesse/qualité

---

### 14. `hill_climbing_multi.py`
**Rôle:** Hill Climbing Multi-Départ

**Algorithme:**
1. Effectuer 10 départs aléatoires
2. Pour chaque départ, exécuter Hill Climbing Best
3. Garder la meilleure solution trouvée

**Paramètres:**
- `max_eval`: budget total (divisé par 10 pour chaque départ)

**Caractéristiques:**
- Plus robuste (évite les mauvais optima locaux)
- Coût de calcul plus élevé
- Écart-type plus faible

---

### 15. `recuit_simule.py`
**Rôle:** Recuit Simulé (Simulated Annealing)

**Algorithme:**
1. Partir d'un tour aléatoire
2. Générer un voisin aléatoire
3. Accepter si meilleur OU avec probabilité exp(-Δ/T)
4. Diminuer la température: T = T × alpha
5. Répéter jusqu'à T_min

**Paramètres:**
- `T0`: température initiale (défaut: 100.0)
- `alpha`: facteur de refroidissement (défaut: 0.95)
- `T_min`: température minimale (défaut: 0.01)

**Caractéristiques:**
- Très rapide
- Bonne exploration (accepte des solutions pires)
- Qualité modérée à bonne

---

### 16. `recherche_tabou.py`
**Rôle:** Recherche Tabou (Tabu Search)

**Algorithme:**
1. Partir d'un tour aléatoire
2. Explorer le voisinage
3. Choisir le meilleur voisin NON TABOU
4. Ajouter le mouvement à la liste tabou
5. Répéter

**Paramètres:**
- `tenure_tabou`: taille de la liste tabou (défaut: 10)

**Caractéristiques:**
- Mémoire des mouvements récents
- Évite les cycles
- Bonnes performances globales

---

### 17. `grasp.py`
**Rôle:** GRASP (Greedy Randomized Adaptive Search Procedure)

**Algorithme:**
1. Construction gloutonne randomisée:
   - Partir d'une ville aléatoire
   - Créer une liste restreinte de candidats (RCL)
   - Choisir aléatoirement dans la RCL
2. Recherche locale (Hill Climbing Best)
3. Répéter 10 fois, garder la meilleure

**Paramètres:**
- `alpha`: paramètre de randomisation (défaut: 0.3)
  - 0 = glouton pur
  - 1 = aléatoire pur

**Caractéristiques:**
- Bon équilibre exploration/exploitation
- Construction intelligente + amélioration locale
- Performances stables

---

### 18. `vns.py`
**Rôle:** VNS (Variable Neighborhood Search)

**Algorithme:**
1. Partir d'un tour aléatoire
2. Pour k = 1 à k_max:
   - Shaking: perturber avec k swaps
   - Recherche locale (best improvement)
   - Si amélioration: k = 1, sinon: k++
3. Répéter

**Paramètres:**
- `k_max`: nombre de voisinages (défaut: 3)

**Caractéristiques:**
- Exploration systématique de différents voisinages
- Très efficace pour échapper aux optima locaux
- Performances robustes

---

### 19. `ils.py`
**Rôle:** ILS (Iterated Local Search)

**Algorithme:**
1. Recherche locale initiale
2. Boucle (max 20 itérations):
   - Perturbation (4 swaps aléatoires)
   - Recherche locale
   - Critère d'acceptation
3. Garder la meilleure solution

**Paramètres:**
- `perturbation_force`: nombre de swaps (défaut: 4)

**Caractéristiques:**
- Perturbations pour échapper aux optima locaux
- Bon compromis temps/qualité
- Efficace sur instances moyennes et grandes

---

## 🔄 Flux d'Exécution Typique

### Scénario 1: Génération Complète
```bash
python tout_generer.py
```
1. Génère 3 instances TSP (20, 50, 80 villes)
2. Exécute 8 algorithmes × 3 instances × 30 runs = 720 exécutions
3. Génère 12 graphiques
4. Affiche l'analyse complète

### Scénario 2: Étape par Étape
```bash
python experimentation.py      # Expériences
python visualisation.py         # Graphiques de base
python graphiques_avances.py    # Graphiques avancés
python analyse.py              # Analyse
```

### Scénario 3: Test Rapide
```bash
python tester_tout.py          # Vérifier que tout fonctionne
```

---

## 📊 Données Générées

### Fichiers JSON (resultats/)
```json
{
  "HC_Best": {
    "meilleur_cout": 386.43,
    "cout_moyen": 463.89,
    "ecart_type_cout": 47.83,
    "temps_moyen": 0.0234,
    "couts": [386.43, 421.56, ...],
    "temps": [0.023, 0.024, ...]
  },
  ...
}
```

### Fichiers PNG (resultats/)
- Boxplots de comparaison
- Tableaux récapitulatifs
- Graphiques d'analyse avancée

---

## 🎓 Pour Comprendre le Code

### Ordre de Lecture Recommandé:
1. `modele_tsp.py` - Comprendre le problème
2. `base_metaheuristique.py` - Comprendre la structure
3. `hill_climbing_best.py` - Algorithme simple
4. `recuit_simule.py` - Algorithme avec probabilité
5. `recherche_tabou.py` - Algorithme avec mémoire
6. `grasp.py`, `vns.py`, `ils.py` - Algorithmes avancés
7. `experimentation.py` - Framework expérimental
8. `visualisation.py` - Génération de graphiques

### Concepts Clés:
- **Tour**: liste d'indices de villes [0, 3, 1, 2, ...]
- **Coût**: longueur totale du tour
- **Voisin**: tour obtenu en swappant 2 villes
- **Évaluation**: calcul du coût d'un tour
- **Budget**: nombre max d'évaluations autorisées

---

## 💡 Conseils

### Pour Modifier un Algorithme:
1. Ouvrir le fichier dans `algorithmes_metaheuristiques/`
2. Modifier la méthode `executer()`
3. Tester avec `tester_tout.py`
4. Régénérer les résultats avec `tout_generer.py`

### Pour Ajouter un Nouvel Algorithme:
1. Créer `nouvel_algo.py` dans `algorithmes_metaheuristiques/`
2. Hériter de `MetaheuristiqueBase`
3. Implémenter `executer()`
4. Ajouter dans `__init__.py`
5. Ajouter dans `algorithmes.py`
6. Ajouter dans `experimentation.py`

### Pour Changer les Paramètres:
- Modifier dans `experimentation.py` la fonction `executer_toutes_experiences()`
- Exemple: changer `T0=100.0` à `T0=200.0` pour le recuit simulé

---

## 📝 Résumé

| Fichier | Rôle | Entrée | Sortie |
|---------|------|--------|--------|
| `modele_tsp.py` | Modèle TSP | Nb villes | Instance TSP |
| `algorithmes.py` | Imports | - | Classes d'algos |
| `experimentation.py` | Expériences | Instance | JSON résultats |
| `visualisation.py` | Graphiques base | JSON | PNG |
| `graphiques_avances.py` | Graphiques avancés | JSON | PNG |
| `analyse.py` | Analyse | JSON | Texte |
| `tout_generer.py` | Pipeline complet | - | Tout |
| `tester_tout.py` | Tests | - | Validation |
| `hill_climbing_*.py` | Algorithmes HC | Instance | Tour + coût |
| `recuit_simule.py` | Recuit simulé | Instance | Tour + coût |
| `recherche_tabou.py` | Recherche tabou | Instance | Tour + coût |
| `grasp.py` | GRASP | Instance | Tour + coût |
| `vns.py` | VNS | Instance | Tour + coût |
| `ils.py` | ILS | Instance | Tour + coût |
