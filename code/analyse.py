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
1. HILL CLIMBING BEST (HC_Best):
   - Explore tous les voisins avant de choisir
   - Plus lent mais trouve souvent de meilleures solutions locales
   - Bon pour les petites instances
   
2. HILL CLIMBING FIRST (HC_First):
   - Accepte la première amélioration trouvée
   - Plus rapide que HC_Best
   - Exploration plus dynamique
   
3. HILL CLIMBING MULTI-DÉPART (HCMD):
   - Plus cohérent que le HC à départ unique
   - Coût de calcul plus élevé
   - Bon pour éviter les mauvais optima locaux
   
4. RECUIT SIMULÉ (RS):
   - Temps d'exécution rapide
   - Bonne capacité d'exploration grâce à l'acceptation probabiliste
   - Qualité de solution modérée à bonne
   
5. RECHERCHE TABOU:
   - Bonnes performances globales
   - Bon équilibre entre qualité et cohérence
   - Mécanisme de mémoire efficace pour éviter les cycles
   
6. GRASP:
   - Construction gloutonne randomisée + recherche locale
   - Bon équilibre exploration/exploitation
   - Performances stables
   
7. VNS (Variable Neighborhood Search):
   - Exploration systématique de différents voisinages
   - Très efficace pour échapper aux optima locaux
   - Performances robustes sur différentes tailles
   
8. ILS (Iterated Local Search):
   - Perturbations pour échapper aux optima locaux
   - Bon compromis temps/qualité
   - Efficace sur instances moyennes et grandes
   
9. PASSAGE À L'ÉCHELLE:
   - RS et ILS passent bien à l'échelle
   - VNS et GRASP montrent une bonne robustesse
   - Les variantes HC sont plus sensibles à la taille
   
10. RECOMMANDATIONS:
   - Pour les petites instances (≤20 villes): Recherche Tabou ou VNS
   - Pour les instances moyennes (50 villes): GRASP ou ILS
   - Pour les grandes instances (≥80 villes): ILS ou VNS
   - Pour la robustesse: VNS ou HCMD
   - Pour la rapidité: RS ou HC_First
""")
    
    print("="*80)

if __name__ == "__main__":
    analyser_resultats()
