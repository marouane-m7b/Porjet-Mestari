# Projet de Comparaison de Métaheuristiques pour le TSP

## Structure du Projet

```
code/
├── modele_tsp.py          # Représentation de l'instance TSP
├── algorithmes.py         # Implémentations des métaheuristiques
├── experimentation.py     # Framework expérimental
├── visualisation.py       # Graphiques et visualisation
├── requirements.txt       # Dépendances Python
├── LISEZMOI.md           # Ce fichier
├── donnees/              # Instances TSP (générées)
└── resultats/            # Résultats expérimentaux et graphiques
```

## Installation

1. Installer Python 3.8 ou supérieur
2. Installer les dépendances:
```bash
pip install -r requirements.txt
```

## Utilisation

### Exécuter Toutes les Expériences
```bash
python experimentation.py
```

Cela va:
- Générer 3 instances TSP (20, 50, 80 villes)
- Exécuter tous les algorithmes (HC Meilleur, HC Premier, HCMD, RS, Tabou) 30 fois chacun
- Sauvegarder les résultats dans le répertoire `resultats/`

### Générer les Visualisations
```bash
python visualisation.py
```

Cela crée des graphiques pour la visualisation des tours et la comparaison des algorithmes.

## Algorithmes Implémentés

1. **Hill Climbing (HC)** - Meilleure et Première Amélioration
2. **Hill Climbing Multi-Départ (HCMD)**
3. **Recuit Simulé (RS)**
4. **Recherche Tabou** (Bonus)

## Paramètres

- **Évaluations maximales**: 10 000 par exécution
- **Exécutions par algorithme**: 30
- **Instances**: 20, 50, 80 villes

## Résultats

Les résultats sont sauvegardés dans:
- `resultats/Instance_*_resultats.json` - Données numériques
- `resultats/Instance_*_comparaison.png` - Graphiques de comparaison
- `resultats/Instance_*_resume.png` - Tableaux récapitulatifs

## Pour le Rapport

Utilisez les fichiers générés pour:
1. Analyser les performances des algorithmes
2. Créer des tableaux et graphiques
3. Discuter des résultats obtenus
4. Comparer les métaheuristiques

## Auteur

Projet M1 - Optimisation / Métaheuristiques
Université Hassan II de Casablanca - ENSET Mohammedia
