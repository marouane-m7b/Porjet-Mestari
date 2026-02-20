"""
Outils de visualisation pour les résultats TSP
"""
import matplotlib.pyplot as plt
import numpy as np
import json
from typing import Dict, List
from modele_tsp import InstanceTSP

def tracer_tour_tsp(instance: InstanceTSP, tour: List[int], titre: str = "Tour TSP"):
    """Tracer un tour TSP"""
    fig, ax = plt.subplots(figsize=(10, 8))
    
    x = [instance.villes[i][0] for i in tour]
    y = [instance.villes[i][1] for i in tour]
    
    x.append(x[0])
    y.append(y[0])
    
    ax.scatter([c[0] for c in instance.villes], 
              [c[1] for c in instance.villes], 
              c='red', s=100, zorder=3, label='Villes')
    
    ax.plot(x, y, 'b-', linewidth=1.5, alpha=0.7, label='Tour')
    
    ax.scatter(instance.villes[tour[0]][0], 
              instance.villes[tour[0]][1], 
              c='green', s=200, marker='*', zorder=4, label='Départ')
    
    ax.set_xlabel('Coordonnée X')
    ax.set_ylabel('Coordonnée Y')
    ax.set_title(f"{titre}\nLongueur: {instance.longueur_tour(tour):.2f}")
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    return fig

def tracer_boites_comparaison(resultats: Dict, nom_instance: str):
    """Créer un diagramme en boîtes comparant les performances des algorithmes"""
    fig, ax = plt.subplots(figsize=(14, 6))
    
    algorithmes = list(resultats.keys())
    donnees_couts = [resultats[algo]['couts'] for algo in algorithmes]
    
    bp = ax.boxplot(donnees_couts, tick_labels=algorithmes, patch_artist=True)
    
    couleurs = ['lightblue', 'lightgreen', 'lightyellow', 'lightcoral', 'lightpink', 
                'lavender', 'peachpuff', 'lightcyan']
    for patch, couleur in zip(bp['boxes'], couleurs):
        patch.set_facecolor(couleur)
    
    ax.set_xlabel('Algorithme')
    ax.set_ylabel('Longueur du Tour')
    ax.set_title(f'Comparaison des Algorithmes - {nom_instance}')
    ax.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=45, ha='right')
    
    return fig

def creer_tableau_resume(resultats: Dict, nom_instance: str):
    """Créer une figure de tableau récapitulatif"""
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.axis('tight')
    ax.axis('off')
    
    algorithmes = list(resultats.keys())
    donnees_tableau = []
    
    for algo in algorithmes:
        r = resultats[algo]
        donnees_tableau.append([
            algo,
            f"{r['meilleur_cout']:.2f}",
            f"{r['cout_moyen']:.2f}",
            f"{r['ecart_type_cout']:.2f}",
            f"{r['temps_moyen']:.4f}"
        ])
    
    tableau = ax.table(cellText=donnees_tableau,
                      colLabels=['Algorithme', 'Meilleur', 'Moyen', 'Écart-type', 'Temps (s)'],
                      cellLoc='center',
                      loc='center',
                      colWidths=[0.2, 0.2, 0.2, 0.2, 0.2])
    
    tableau.auto_set_font_size(False)
    tableau.set_fontsize(9)
    tableau.scale(1, 1.8)
    
    for i in range(5):
        tableau[(0, i)].set_facecolor('#4CAF50')
        tableau[(0, i)].set_text_props(weight='bold', color='white')
    
    ax.set_title(f'Résumé des Résultats - {nom_instance}', 
                fontsize=14, fontweight='bold', pad=20)
    
    return fig

def generer_tous_graphiques(instance: InstanceTSP, resultats: Dict, repertoire_sortie: str = 'resultats'):
    """Générer tous les graphiques de visualisation"""
    import os
    os.makedirs(repertoire_sortie, exist_ok=True)
    
    fig = tracer_boites_comparaison(resultats, instance.nom)
    fig.savefig(f'{repertoire_sortie}/{instance.nom}_comparaison.png', 
               dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    fig = creer_tableau_resume(resultats, instance.nom)
    fig.savefig(f'{repertoire_sortie}/{instance.nom}_resume.png', 
               dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    print(f"Graphiques sauvegardés dans {repertoire_sortie}/")


if __name__ == "__main__":
    import os
    
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    for nom_inst in instances:
        instance = InstanceTSP(0, nom_inst)
        instance.charger_fichier(f'donnees/{nom_inst}.tsp')
        
        with open(f'resultats/{nom_inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        generer_tous_graphiques(instance, resultats)
    
    print("Toutes les visualisations ont été générées!")
