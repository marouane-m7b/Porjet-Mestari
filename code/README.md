# Projet TSP - Comparaison de Métaheuristiques

**Étudiants:** Mahboub Marouane & Abderahim Farahi  
**Encadrant:** Prof. MESTARI  
**Master SDIA/GESII** - ENSET Mohammedia  
**Année Universitaire 2025-2026**

---

## Structure du Projet

```
code/
├── algorithmes_metaheuristiques/    # Package des 8 algorithmes
│   ├── __init__.py
│   ├── base_metaheuristique.py      # Classe de base
│   ├── hill_climbing_best.py        # HC meilleure amélioration
│   ├── hill_climbing_first.py       # HC première amélioration
│   ├── hill_climbing_multi.py       # HC multi-départ
│   ├── recuit_simule.py             # Recuit simulé
│   ├── recherche_tabou.py           # Recherche tabou
│   ├── grasp.py                     # GRASP
│   ├── vns.py                       # VNS
│   └── ils.py                       # ILS
│
├── modele_tsp.py                    # Modèle du problème TSP
├── algorithmes.py                   # Point d'entrée des algorithmes
├── experimentation.py               # Framework expérimental
├── visualisation.py                 # Graphiques de base
├── graphiques_avances.py            # Graphiques avancés
├── graphiques_supplementaires.py    # Graphiques supplémentaires
├── analyse.py                       # Analyse des résultats
│
├── donnees/                         # Instances TSP générées
│   ├── Instance_A.tsp               # 20 villes
│   ├── Instance_B.tsp               # 50 villes
│   └── Instance_C.tsp               # 80 villes
│
└── resultats/                       # Résultats et graphiques
    ├── Instance_*_resultats.json    # Données numériques
    └── *.png                        # 15 graphiques générés
```

---

## Installation

```bash
pip install numpy matplotlib
```

---

## Exécution

### 1. Exécuter les expériences (720 exécutions)
```bash
python experimentation.py
```

### 2. Générer les visualisations
```bash
python visualisation.py
python graphiques_avances.py
python graphiques_supplementaires.py
```

### 3. Afficher l'analyse
```bash
python analyse.py
```

---

## Résultats

- **8 algorithmes** implémentés (4 requis + 4 bonus)
- **3 instances** (20, 50, 80 villes)
- **30 exécutions** par algorithme
- **Total:** 720 exécutions
- **15 graphiques** générés
- **Score potentiel:** 90+/70 points

---

## Algorithmes Implémentés

1. **HC_Best** - Hill Climbing meilleure amélioration
2. **HC_First** - Hill Climbing première amélioration
3. **HCMD** - Hill Climbing Multi-Départ
4. **RS** - Recuit Simulé
5. **Tabou** - Recherche Tabou *(bonus)*
6. **GRASP** - Greedy Randomized Adaptive Search *(bonus)*
7. **VNS** - Variable Neighborhood Search *(bonus)*
8. **ILS** - Iterated Local Search *(bonus)*

---

## Documents

- `../rapport_final.pdf` - Rapport complet (13 pages)
- `../presentation_finale.pdf` - Présentation (23 slides)

---

## Architecture

Le projet utilise une architecture modulaire professionnelle avec:
- Package Python organisé
- Classe de base commune pour tous les algorithmes
- Séparation des responsabilités
- Code réutilisable et extensible
