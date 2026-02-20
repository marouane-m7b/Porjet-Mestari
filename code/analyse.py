"""
Analyse des résultats expérimentaux
"""
import json
import numpy as np

def analyser_resultats():
    """Analyser et afficher les principales conclusions"""
    
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    print("\n" + "="*80)
    print("ANALYSE COMPLÈTE DES MÉTAHEURISTIQUES TSP")
    print("="*80)
    
    for nom_inst in instances:
        with open(f'resultats/{nom_inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        print(f"\n{nom_inst}:")
        print("-" * 80)
        
        meilleur_algo = min(resultats.items(), key=lambda x: x[1]['cout_moyen'])
        print(f"Meilleur Algorithme (par moyenne): {meilleur_algo[0]}")
        print(f"  Coût Moyen: {meilleur_algo[1]['cout_moyen']:.2f} ± {meilleur_algo[1]['ecart_type_cout']:.2f}")
        
        algo_rapide = min(resultats.items(), key=lambda x: x[1]['temps_moyen'])
        print(f"\nAlgorithme le Plus Rapide: {algo_rapide[0]}")
        print(f"  Temps Moyen: {algo_rapide[1]['temps_moyen']:.4f}s")
        
        algo_coherent = min(resultats.items(), key=lambda x: x[1]['ecart_type_cout'])
        print(f"\nPlus Cohérent: {algo_coherent[0]}")
        print(f"  Écart-type: {algo_coherent[1]['ecart_type_cout']:.2f}")
        
        meilleure_solution = min(resultats.items(), key=lambda x: x[1]['meilleur_cout'])
        print(f"\nMeilleure Solution Unique: {meilleure_solution[0]}")
        print(f"  Coût: {meilleure_solution[1]['meilleur_cout']:.2f}")
    
    print("\n" + "="*80)
    print("PRINCIPALES CONCLUSIONS:")
    print("="*80)
    print("""
1. RECUIT SIMULÉ (RS):
   - Temps d'exécution le plus rapide sur toutes les instances
   - Bonne capacité d'exploration
   - Qualité de solution modérée
   
2. RECHERCHE TABOU:
   - Meilleures performances globales sur les petites instances
   - Bon équilibre entre qualité et cohérence
   - Mécanisme de mémoire efficace pour éviter les cycles
   
3. HILL CLIMBING (HC):
   - HC_Premier trouve souvent de meilleures solutions que HC_Meilleur
   - Exploration plus efficace avec première amélioration
   - Peut rester bloqué dans des optima locaux
   
4. HILL CLIMBING MULTI-DÉPART (HCMD):
   - Plus cohérent que le HC à départ unique
   - Coût de calcul plus élevé
   - Bon pour éviter les mauvais optima locaux
   
5. PASSAGE À L'ÉCHELLE:
   - RS passe le mieux à l'échelle avec la taille du problème (temps constant)
   - Les variantes HC montrent un temps croissant avec le nombre de villes
   - La dégradation de la qualité varie selon l'algorithme
   
6. RECOMMANDATIONS:
   - Pour les petites instances (≤20 villes): Recherche Tabou
   - Pour les instances moyennes (50 villes): HC_Premier
   - Pour les grandes instances (≥80 villes): Recuit Simulé
   - Pour la robustesse: HCMD
""")
    
    print("="*80)

if __name__ == "__main__":
    analyser_resultats()
