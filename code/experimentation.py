"""
Framework expérimental pour comparer les métaheuristiques TSP
"""
import numpy as np
import time
import json
from typing import Dict, List
from modele_tsp import InstanceTSP
from algorithmes import (HillClimbingBest, HillClimbingFirst, HillClimbingMultiDemarrage, 
                         RecuitSimule, RechercheTabou, GRASP, VNS, ILS)

class Experimentation:
    """Exécuter et analyser les expériences"""
    
    def __init__(self, instance: InstanceTSP):
        self.instance = instance
        self.resultats = {}
    
    def executer_algorithme(self, nom_algo: str, classe_algo, 
                           nb_executions: int = 30, max_eval: int = 10000, **kwargs):
        """Exécuter un algorithme plusieurs fois et collecter les statistiques"""
        print(f"\nExécution de {nom_algo} sur {self.instance.nom}...")
        
        couts = []
        temps = []
        evaluations = []
        meilleurs_tours = []
        
        for execution in range(nb_executions):
            temps_debut = time.time()
            
            algo = classe_algo(self.instance, **kwargs)
            tour, cout = algo.executer(max_eval=max_eval)
            
            temps_ecoule = time.time() - temps_debut
            
            couts.append(cout)
            temps.append(temps_ecoule)
            evaluations.append(algo.evaluations)
            meilleurs_tours.append(tour)
            
            if (execution + 1) % 10 == 0:
                print(f"  Exécution {execution + 1}/{nb_executions} terminée")
        
        meilleur_idx = np.argmin(couts)
        
        self.resultats[nom_algo] = {
            'couts': couts,
            'temps': temps,
            'evaluations': evaluations,
            'meilleur_cout': couts[meilleur_idx],
            'meilleur_tour': meilleurs_tours[meilleur_idx],
            'cout_moyen': np.mean(couts),
            'ecart_type_cout': np.std(couts),
            'temps_moyen': np.mean(temps),
            'ecart_type_temps': np.std(temps),
            'eval_moyen': np.mean(evaluations)
        }
        
        print(f"  Meilleur: {couts[meilleur_idx]:.2f}, Moyen: {np.mean(couts):.2f} ± {np.std(couts):.2f}")
        
        return self.resultats[nom_algo]

    
    def executer_toutes_experiences(self, nb_executions: int = 30, max_eval: int = 10000):
        """Exécuter tous les algorithmes"""
        print(f"\n{'='*60}")
        print(f"Début des expériences sur {self.instance.nom} ({self.instance.nb_villes} villes)")
        print(f"Exécutions par algorithme: {nb_executions}, Évaluations max: {max_eval}")
        print(f"{'='*60}")
        
        self.executer_algorithme(
            "HC_Best", 
            HillClimbingBest, 
            nb_executions=nb_executions, 
            max_eval=max_eval
        )
        
        self.executer_algorithme(
            "HC_First", 
            HillClimbingFirst, 
            nb_executions=nb_executions, 
            max_eval=max_eval
        )
        
        self.executer_algorithme(
            "HCMD", 
            HillClimbingMultiDemarrage, 
            nb_executions=nb_executions, 
            max_eval=max_eval
        )
        
        self.executer_algorithme(
            "RS", 
            RecuitSimule, 
            nb_executions=nb_executions, 
            max_eval=max_eval,
            T0=100.0,
            alpha=0.95,
            T_min=0.01
        )
        
        self.executer_algorithme(
            "Tabou", 
            RechercheTabou, 
            nb_executions=nb_executions, 
            max_eval=max_eval,
            tenure_tabou=10
        )
        
        self.executer_algorithme(
            "GRASP", 
            GRASP, 
            nb_executions=nb_executions, 
            max_eval=max_eval,
            alpha=0.3
        )
        
        self.executer_algorithme(
            "VNS", 
            VNS, 
            nb_executions=nb_executions, 
            max_eval=max_eval,
            k_max=3
        )
        
        self.executer_algorithme(
            "ILS", 
            ILS, 
            nb_executions=nb_executions, 
            max_eval=max_eval,
            perturbation_force=4
        )
    
    def afficher_resume(self):
        """Afficher le tableau récapitulatif"""
        print(f"\n{'='*80}")
        print(f"RÉSUMÉ DES RÉSULTATS - {self.instance.nom}")
        print(f"{'='*80}")
        print(f"{'Algorithme':<15} {'Meilleur':<12} {'Moyen ± Écart-type':<25} {'Temps (s)':<15}")
        print(f"{'-'*80}")
        
        for nom_algo, resultats in self.resultats.items():
            print(f"{nom_algo:<15} "
                  f"{resultats['meilleur_cout']:<12.2f} "
                  f"{resultats['cout_moyen']:.2f} ± {resultats['ecart_type_cout']:.2f}"
                  f"{'':<8} "
                  f"{resultats['temps_moyen']:.4f}")
        
        print(f"{'='*80}\n")
    
    def sauvegarder_resultats(self, nom_fichier: str):
        """Sauvegarder les résultats dans un fichier JSON"""
        resultats_serialisables = {}
        for nom_algo, resultats in self.resultats.items():
            resultats_serialisables[nom_algo] = {
                'meilleur_cout': float(resultats['meilleur_cout']),
                'cout_moyen': float(resultats['cout_moyen']),
                'ecart_type_cout': float(resultats['ecart_type_cout']),
                'temps_moyen': float(resultats['temps_moyen']),
                'ecart_type_temps': float(resultats['ecart_type_temps']),
                'eval_moyen': float(resultats['eval_moyen']),
                'couts': [float(c) for c in resultats['couts']],
                'temps': [float(t) for t in resultats['temps']]
            }
        
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(resultats_serialisables, f, indent=2, ensure_ascii=False)
        
        print(f"Résultats sauvegardés dans {nom_fichier}")


def main():
    """Procédure expérimentale principale"""
    import os
    os.makedirs('donnees', exist_ok=True)
    os.makedirs('resultats', exist_ok=True)
    
    instances = [
        ('Instance_A', 20, 42),
        ('Instance_B', 50, 123),
        ('Instance_C', 80, 456)
    ]
    
    for nom, nb_villes, graine in instances:
        instance = InstanceTSP(nb_villes, nom, graine)
        instance.generer_villes_aleatoires(coord_max=100.0)
        instance.sauvegarder_fichier(f'donnees/{nom}.tsp')
        
        exp = Experimentation(instance)
        exp.executer_toutes_experiences(nb_executions=30, max_eval=10000)
        exp.afficher_resume()
        exp.sauvegarder_resultats(f'resultats/{nom}_resultats.json')
    
    print("\n" + "="*80)
    print("TOUTES LES EXPÉRIENCES SONT TERMINÉES!")
    print("="*80)


if __name__ == "__main__":
    main()
