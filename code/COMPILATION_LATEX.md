# Guide de Compilation LaTeX

## Prérequis

Vous devez avoir MiKTeX installé (déjà fait selon votre système).

## Compiler le Rapport

### Option 1: Ligne de commande
```bash
cd code
pdflatex rapport_template.tex
pdflatex rapport_template.tex  # Deux fois pour les références
```

### Option 2: TeXworks (GUI)
1. Ouvrir `rapport_template.tex` dans TeXworks
2. Sélectionner "pdfLaTeX" dans le menu déroulant
3. Cliquer sur le bouton vert "Typeset"

## Compiler la Présentation

```bash
pdflatex presentation_template.tex
pdflatex presentation_template.tex
```

## Fichiers Générés

Après compilation:
- `rapport_template.pdf` - Rapport complet (8-12 pages)
- `presentation_template.pdf` - Slides de présentation

## Personnalisation

### Rapport (`rapport_template.tex`)
- Ligne 23: Remplacer "Votre Nom" par votre nom
- Sections 6-7: Les tableaux contiennent déjà vos résultats
- Les graphiques sont automatiquement inclus depuis `resultats/`

### Présentation (`presentation_template.tex`)
- Ligne 10: Remplacer "Votre Nom"
- Les slides contiennent déjà vos résultats
- Durée: 10-15 minutes

## Résolution de Problèmes

### Erreur: "File not found"
- Vérifiez que les images existent dans `resultats/`
- Exécutez d'abord: `python visualisation.py`

### Erreur: "Package not found"
- MiKTeX téléchargera automatiquement les packages manquants
- Acceptez l'installation quand demandé

### Erreur de compilation
- Compilez deux fois (pour les références croisées)
- Vérifiez les caractères spéciaux (é, à, etc.)

## Structure du Rapport

1. Page de titre
2. Table des matières
3. Introduction (1 page)
4. Modélisation (1-2 pages)
5. Métaheuristiques (2-3 pages)
6. Implémentation (1 page)
7. Protocole (1 page)
8. Résultats (2-3 pages) ← Tableaux et graphiques
9. Analyse (2 pages)
10. Conclusion (1 page)
11. Références

**Total: 8-12 pages** ✓

## Structure de la Présentation

1. Page de titre
2. Plan
3. Introduction (2 slides)
4. Métaheuristiques (4 slides)
5. Protocole (1 slide)
6. Résultats (4 slides)
7. Analyse (2 slides)
8. Conclusion (2 slides)

**Total: 15 slides pour 10-15 minutes** ✓
