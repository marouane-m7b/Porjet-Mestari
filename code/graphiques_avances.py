"""
Graphiques avancés pour l'analyse TSP
"""
import matplotlib.pyplot as plt
import numpy as np
import json
from modele_tsp import InstanceTSP

def graphique_convergence_comparaison(nom_instance='Instance_A'):
    """Comparer la convergence de tous les algorithmes"""
    # Note: Nécessite de sauvegarder l'historique dans experimentation.py
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.set_xlabel('Itération', fontsize=12)
    ax.set_ylabel('Coût du Tour', fontsize=12)
    ax.set_title(f'Convergence des Algorithmes - {nom_instance}', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=10)
    
    return fig

def graphique_temps_vs_qualite(instances=['Instance_A', 'Instance_B', 'Instance_C']):
    """Graphique temps vs qualité pour tous les algorithmes"""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    couleurs = {'HC_Best': 'blue', 'HC_First': 'green', 
                'HCMD': 'orange', 'RS': 'red', 'Tabou': 'purple',
                'GRASP': 'brown', 'VNS': 'pink', 'ILS': 'cyan'}
    marqueurs = {'HC_Best': 'o', 'HC_First': 's', 
                 'HCMD': '^', 'RS': 'D', 'Tabou': '*',
                 'GRASP': 'v', 'VNS': 'p', 'ILS': 'h'}
    
    for inst in instances:
        with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        for algo, res in resultats.items():
            ax.scatter(res['temps_moyen'], res['cout_moyen'], 
                      c=couleurs.get(algo, 'black'),
                      marker=marqueurs.get(algo, 'o'),
                      s=150, alpha=0.7,
                      label=f'{algo} ({inst[-1]})')
    
    ax.set_xlabel('Temps Moyen (s)', fontsize=12)
    ax.set_ylabel('Coût Moyen', fontsize=12)
    ax.set_title('Compromis Temps vs Qualité', fontsize=14, fontweight='bold')
    ax.set_xscale('log')
    ax.grid(True, alpha=0.3)
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)
    
    plt.tight_layout()
    return fig

def graphique_passage_echelle():
    """Analyser le passage à l'échelle"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    tailles = [20, 50, 80]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    algos = ['HC_Best', 'HC_First', 'HCMD', 'RS', 'Tabou', 'GRASP', 'VNS', 'ILS']
    
    # Temps vs taille
    for algo in algos:
        temps = []
        for inst in instances:
            with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
                resultats = json.load(f)
            if algo in resultats:
                temps.append(resultats[algo]['temps_moyen'])
        
        if len(temps) == len(tailles):
            ax1.plot(tailles, temps, marker='o', linewidth=2, label=algo)
    
    ax1.set_xlabel('Nombre de Villes', fontsize=12)
    ax1.set_ylabel('Temps Moyen (s)', fontsize=12)
    ax1.set_title('Passage à l\'Échelle - Temps', fontsize=13, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Qualité vs taille (normalisée)
    for algo in algos:
        couts = []
        for inst in instances:
            with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
                resultats = json.load(f)
            if algo in resultats:
                couts.append(resultats[algo]['cout_moyen'])
        
        if len(couts) == len(tailles):
            # Normaliser par la taille
            couts_norm = [c/t for c, t in zip(couts, tailles)]
            ax2.plot(tailles, couts_norm, marker='s', linewidth=2, label=algo)
    
    ax2.set_xlabel('Nombre de Villes', fontsize=12)
    ax2.set_ylabel('Coût Moyen / Nombre de Villes', fontsize=12)
    ax2.set_title('Passage à l\'Échelle - Qualité Normalisée', fontsize=13, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig

def graphique_robustesse():
    """Comparer la robustesse (écart-type) des algorithmes"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    fig, ax = plt.subplots(figsize=(14, 6))
    
    x = np.arange(len(instances))
    largeur = 0.1
    
    algos = ['HC_Best', 'HC_First', 'HCMD', 'RS', 'Tabou', 'GRASP', 'VNS', 'ILS']
    couleurs = ['#1f77b4', '#2ca02c', '#ff7f0e', '#d62728', '#9467bd', '#8c564b', '#e377c2', '#17becf']
    
    for i, algo in enumerate(algos):
        ecarts = []
        for inst in instances:
            with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
                resultats = json.load(f)
            if algo in resultats:
                ecarts.append(resultats[algo]['ecart_type_cout'])
            else:
                ecarts.append(0)
        
        ax.bar(x + i*largeur, ecarts, largeur, label=algo, color=couleurs[i])
    
    ax.set_xlabel('Instance', fontsize=12)
    ax.set_ylabel('Écart-type du Coût', fontsize=12)
    ax.set_title('Robustesse des Algorithmes', fontsize=14, fontweight='bold')
    ax.set_xticks(x + largeur * 3.5)
    ax.set_xticklabels(instances)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    return fig

def graphique_heatmap_performances():
    """Heatmap des performances relatives"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    # Charger les résultats pour déterminer les algorithmes disponibles
    with open(f'resultats/{instances[0]}_resultats.json', 'r', encoding='utf-8') as f:
        resultats_test = json.load(f)
    algos = list(resultats_test.keys())
    
    # Matrice des coûts moyens
    matrice = []
    for algo in algos:
        ligne = []
        for inst in instances:
            with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
                resultats = json.load(f)
            if algo in resultats:
                ligne.append(resultats[algo]['cout_moyen'])
            else:
                ligne.append(np.nan)
        matrice.append(ligne)
    
    matrice = np.array(matrice)
    
    # Normaliser par colonne (instance)
    matrice_norm = matrice / np.nanmin(matrice, axis=0)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(matrice_norm, cmap='RdYlGn_r', aspect='auto')
    
    ax.set_xticks(np.arange(len(instances)))
    ax.set_yticks(np.arange(len(algos)))
    ax.set_xticklabels(instances)
    ax.set_yticklabels(algos)
    
    # Ajouter les valeurs
    for i in range(len(algos)):
        for j in range(len(instances)):
            if not np.isnan(matrice_norm[i, j]):
                text = ax.text(j, i, f'{matrice_norm[i, j]:.2f}',
                              ha="center", va="center", color="black", fontsize=9)
    
    ax.set_title('Performance Relative (1.0 = meilleur)', fontsize=14, fontweight='bold')
    fig.colorbar(im, ax=ax, label='Ratio par rapport au meilleur')
    
    plt.tight_layout()
    return fig

def generer_tous_graphiques_avances():
    """Générer tous les graphiques avancés"""
    import os
    os.makedirs('resultats', exist_ok=True)
    
    print("Génération des graphiques avancés...")
    
    # Temps vs Qualité
    fig = graphique_temps_vs_qualite()
    fig.savefig('resultats/temps_vs_qualite.png', dpi=150, bbox_inches='tight')
    plt.close(fig)
    print("✓ Temps vs Qualité")
    
    # Passage à l'échelle
    fig = graphique_passage_echelle()
    fig.savefig('resultats/passage_echelle.png', dpi=150, bbox_inches='tight')
    plt.close(fig)
    print("✓ Passage à l'échelle")
    
    # Robustesse
    fig = graphique_robustesse()
    fig.savefig('resultats/robustesse.png', dpi=150, bbox_inches='tight')
    plt.close(fig)
    print("✓ Robustesse")
    
    # Heatmap
    fig = graphique_heatmap_performances()
    fig.savefig('resultats/heatmap_performances.png', dpi=150, bbox_inches='tight')
    plt.close(fig)
    print("✓ Heatmap des performances")
    
    print("\nTous les graphiques avancés ont été générés!")

if __name__ == "__main__":
    generer_tous_graphiques_avances()
