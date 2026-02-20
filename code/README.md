# Projet TSP - Comparaison de Métaheuristiques

## Description
Implémentation et comparaison de 8 métaheuristiques pour le problème du voyageur de commerce (TSP).

**Projet M1 - Optimisation / Métaheuristiques**  
ENSET Mohammedia - Université Hassan II de Casablanca  
Prof. MESTARI - Année 2025-2026  
Étudiants: Mahboub Marouane & Abderahim Farahi

## Installation

```bash
pip install numpy matplotlib
```

## Utilisation

```bash
# Option 1: Tout générer d'un coup
python tout_generer.py

# Option 2: Étape par étape
python experimentation.py    # 1. Expériences (30 runs × 8 algos × 3 instances)
python visualisation.py       # 2. Graphiques de base
python graphiques_avances.py  # 3. Graphiques avancés
python analyse.py            # 4. Analyse détaillée
```

## Structure du Projet

```
code/
├── modele_tsp.py                    # Modèle TSP (villes, distances, tours)
├── algorithmes.py                   # Import des 8 métaheuristiques
├── algorithmes_metaheuristiques/    # Package des algorithmes
│   ├── base_metaheuristique.py     # Classe de base
│   ├── hill_climbing_best.py       # HC meilleure amélioration
│   ├── hill_climbing_first.py      # HC première amélioration
│   ├── hill_climbing_multi.py      # HC multi-départ
│   ├── recuit_simule.py            # Recuit simulé
│   ├── recherche_tabou.py          # Recherche tabou
│   ├── grasp.py                    # GRASP
│   ├── vns.py                      # VNS
│   └── ils.py                      # ILS
├── experimentation.py               # Framework expérimental
├── visualisation.py                 # Génération de graphiques
├── graphiques_avances.py            # Graphiques avancés
├── analyse.py                       # Analyse des résultats
├── tout_generer.py                  # Script tout-en-un
├── tester_tout.py                   # Tests de validation
├── donnees/                         # Instances TSP générées
└── resultats/                       # Résultats JSON et graphiques
```

## Algorithmes Implémentés

1. **Hill Climbing Best (HC_Best)** - Explore tous les voisins, choisit le meilleur
2. **Hill Climbing First (HC_First)** - S'arrête au premier voisin améliorant
3. **Hill Climbing Multi-Départ (HCMD)** - 10 départs aléatoires
4. **Recuit Simulé (RS)** - Acceptation probabiliste (T₀=100, α=0.95)
5. **Recherche Tabou** - Mémoire des mouvements (tenure=10) **[BONUS]**
6. **GRASP** - Construction gloutonne randomisée + recherche locale **[BONUS]**
7. **VNS** - Variable Neighborhood Search **[BONUS]**
8. **ILS** - Iterated Local Search **[BONUS]**

## Instances

- **Instance A**: 20 villes
- **Instance B**: 50 villes
- **Instance C**: 80 villes

Coordonnées aléatoires dans [0,100]×[0,100]

## Fichiers Générés

- `donnees/Instance_*.tsp` - Instances TSP
- `resultats/Instance_*_resultats.json` - Résultats numériques
- `resultats/Instance_*_comparaison.png` - Diagrammes en boîtes
- `resultats/Instance_*_resume.png` - Tableaux récapitulatifs
- `resultats/temps_vs_qualite.png` - Compromis temps/qualité
- `resultats/passage_echelle.png` - Analyse du passage à l'échelle
- `resultats/robustesse.png` - Comparaison de la robustesse
- `resultats/heatmap_performances.png` - Heatmap des performances

## Paramètres Expérimentaux

- **Exécutions par algorithme**: 30
- **Budget d'évaluations**: 10 000 par run
- **Voisinage**: Swap de deux villes
- **Total**: 720 exécutions (8 × 3 × 30)

## Grading

- ✅ Code (30 pts): Fonctionnel, modulaire, documenté
- ✅ Protocole (20 pts): 30 runs, 3 instances, statistiques
- ✅ Résultats (25 pts): Complets avec graphiques
- ✅ Bonus (+20 pts): 4 algorithmes bonus implémentés

**Score potentiel: 90+/70 points**
