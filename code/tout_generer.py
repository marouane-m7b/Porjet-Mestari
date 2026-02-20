"""
Script pour tout générer d'un coup
"""
import os
import sys
import subprocess

def executer_commande(description, script):
    """Exécuter une commande et afficher le statut"""
    print(f"\n{'='*60}")
    print(f"📌 {description}")
    print(f"{'='*60}")
    
    # Obtenir le répertoire du script actuel
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = os.path.join(script_dir, script)
    
    try:
        resultat = subprocess.run([sys.executable, script_path], 
                                 cwd=script_dir,
                                 check=True,
                                 capture_output=False)
        print(f"✅ {description} - TERMINÉ")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ {description} - ERREUR")
        return False
    except Exception as e:
        print(f"❌ {description} - ERREUR: {e}")
        return False

def main():
    print("""
╔══════════════════════════════════════════════════════════╗
║     GÉNÉRATION COMPLÈTE DU PROJET TSP MÉTAHEURISTIQUES   ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    # Étape 1: Expériences
    if not executer_commande(
        "Étape 1/5: Exécution des expériences (30 runs × 8 algos × 3 instances)",
        "experimentation.py"
    ):
        print("\n⚠️  Erreur lors des expériences. Arrêt.")
        return
    
    # Étape 2: Visualisations de base
    if not executer_commande(
        "Étape 2/5: Génération des visualisations de base",
        "visualisation.py"
    ):
        print("\n⚠️  Erreur lors des visualisations. Arrêt.")
        return
    
    # Étape 3: Graphiques avancés
    if not executer_commande(
        "Étape 3/5: Génération des graphiques avancés",
        "graphiques_avances.py"
    ):
        print("\n⚠️  Erreur lors des graphiques avancés. Arrêt.")
        return
    
    # Étape 4: Graphiques supplémentaires
    if not executer_commande(
        "Étape 4/5: Génération des graphiques supplémentaires",
        "graphiques_supplementaires.py"
    ):
        print("\n⚠️  Erreur lors des graphiques supplémentaires. Arrêt.")
        return
    
    # Étape 5: Analyse
    if not executer_commande(
        "Étape 5/5: Analyse des résultats",
        "analyse.py"
    ):
        print("\n⚠️  Erreur lors de l'analyse. Arrêt.")
        return
    
    # Résumé final
    print(f"\n{'='*60}")
    print("🎉 GÉNÉRATION COMPLÈTE TERMINÉE!")
    print(f"{'='*60}")
    print("""
📁 Fichiers générés:
   ├── donnees/
   │   ├── Instance_A.tsp
   │   ├── Instance_B.tsp
   │   └── Instance_C.tsp
   │
   └── resultats/
       ├── Instance_*_resultats.json (3 fichiers)
       ├── Instance_*_comparaison.png (3 fichiers)
       ├── Instance_*_resume.png (3 fichiers)
       ├── temps_vs_qualite.png
       ├── passage_echelle.png
       ├── robustesse.png
       ├── heatmap_performances.png
       ├── violin_plot.png
       ├── radar_chart.png
       ├── taux_succes.png
       ├── efficacite.png
       └── pareto_front.png
       
   Total: 15 graphiques PNG

📝 Prochaines étapes:
   1. Compiler le rapport: pdflatex rapport_template.tex
   2. Compiler la présentation: pdflatex presentation_template.tex
   3. Vérifier CHECKLIST_FINALE.md

🏆 Score potentiel: 90+/70 points (avec 4 algorithmes bonus)
    """)

if __name__ == "__main__":
    main()
