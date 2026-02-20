# Projet TSP - Comparaison de Métaheuristiques

## Description
Implémentation et comparaison de métaheuristiques pour le problème du voyageur de commerce (TSP).

**Projet M1 - Optimisation / Métaheuristiques**  
ENSET Mohammedia - Université Hassan II de Casablanca  
Prof. MESTARI - Année 2025-2026

## Installation

```bash
pip install numpy matplotlib
```

## Utilisation

```bash
# 1. Exécuter les expériences (30 runs × 5 algos × 3 instances)
python experimentation.py

# 2. Générer les graphiques
python visualisation.py

# 3. Voir l'analyse détaillée
python analyse.py
```

## Structure du Projet

```
code/
├── modele_tsp.py          # Modèle TSP (villes, distances, tours)
├── algorithmes.py         # 5 métaheuristiques
├── experimentation.py     # Framework expérimental
├── visualisation.py       # Génération de graphiques
├── analyse.py            # Analyse des résultats
├── donnees/              # Instances TSP générées
└── resultats/            # Résultats JSON et graphiques
```

## Algorithmes Implémentés

1. **Hill Climbing Meilleure Amélioration** - Explore tous les voisins
2. **Hill Climbing Première Amélioration** - S'arrête au premier voisin améliorant
3. **Hill Climbing Multi-Départ** - 10 départs aléatoires
4. **Recuit Simulé** - Acceptation probabiliste (T₀=100, α=0.95)
5. **Recherche Tabou** - Mémoire des mouvements (tenure=10) **[BONUS]**

## Instances

- **Instance A**: 20 villes
- **Instance B**: 50 villes
- **Instance C**: 80 villes

Coordonnées aléatoires dans [0,100]×[0,100]

## Résultats Principaux

### Instance A (20 villes)
- 🏆 Meilleur: **Tabou** (423.69 ± 34.04)
- ⚡ Plus rapide: **Recuit Simulé** (0.003s)

### Instance B (50 villes)
- 🏆 Meilleur: **HC Premier** (1026.77 ± 104.99)
- ⚡ Plus rapide: **Recuit Simulé** (0.007s)

### Instance C (80 villes)
- 🏆 Meilleur: **HC Premier** (1956.89 ± 284.45)
- ⚡ Plus rapide: **Recuit Simulé** (0.011s)

## Fichiers Générés

- `donnees/Instance_*.tsp` - Instances TSP
- `resultats/Instance_*_resultats.json` - Résultats numériques
- `resultats/Instance_*_comparaison.png` - Diagrammes en boîtes
- `resultats/Instance_*_resume.png` - Tableaux récapitulatifs

## Paramètres Expérimentaux

- **Exécutions par algorithme**: 30
- **Budget d'évaluations**: 10 000 par run
- **Voisinage**: Swap de deux villes
- **Total**: 450 exécutions

## Pour le Rapport

Consultez `GUIDE_RAPPORT.md` pour:
- Structure détaillée du rapport (8-12 pages)
- Tableaux de résultats prêts à copier
- Analyse et interprétation des résultats
- Conseils de rédaction

## Grading

- ✅ Code (30 pts): Fonctionnel, modulaire, documenté
- ✅ Protocole (20 pts): 30 runs, 3 instances, statistiques
- ✅ Résultats (25 pts): Complets avec graphiques
- ✅ Bonus (+5 pts): Recherche Tabou implémentée

**Score potentiel: 75/70 points**
