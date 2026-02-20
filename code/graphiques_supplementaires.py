"""
Graphiques supplémentaires pour le rapport
"""
import matplotlib.pyplot as plt
import numpy as np
import json
from modele_tsp import InstanceTSP

def graphique_violin_plot():
    """Violin plots pour montrer la distribution complète des solutions"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    for idx, inst in enumerate(instances):
        ax = axes[idx]
        
        with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        algos = list(resultats.keys())
        donnees = [resultats[algo]['couts'] for algo in algos]
        
        # Créer le violin plot
        parts = ax.violinplot(donnees, positions=range(len(algos)), 
                              showmeans=True, showmedians=True)
        
        # Colorer les violins
        couleurs = ['lightblue', 'lightgreen', 'lightyellow', 'lightcoral', 
                   'lightpink', 'lavender', 'peachpuff', 'lightcyan']
        for pc, couleur in zip(parts['bodies'], couleurs[:len(algos)]):
            pc.set_facecolor(couleur)
            pc.set_alpha(0.7)
        
        ax.set_xticks(range(len(algos)))
        ax.set_xticklabels(algos, rotation=45, ha='right')
        ax.set_ylabel('Longueur du Tour', fontsize=11)
        ax.set_title(f'{inst} ({resultats[algos[0]]["couts"].__len__()} runs)', 
                    fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3, axis='y')
    
    plt.suptitle('Distribution des Solutions (Violin Plots)', 
                fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    return fig


def graphique_radar_chart():
    """Radar chart comparant les algorithmes sur plusieurs critères"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    # Collecter les données pour chaque algorithme
    algos_data = {}
    
    for inst in instances:
        with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        for algo, res in resultats.items():
            if algo not in algos_data:
                algos_data[algo] = {
                    'qualite': [],
                    'vitesse': [],
                    'robustesse': [],
                    'meilleur': []
                }
            
            algos_data[algo]['qualite'].append(res['cout_moyen'])
            algos_data[algo]['vitesse'].append(res['temps_moyen'])
            algos_data[algo]['robustesse'].append(res['ecart_type_cout'])
            algos_data[algo]['meilleur'].append(res['meilleur_cout'])
    
    # Calculer les moyennes
    for algo in algos_data:
        algos_data[algo]['qualite'] = np.mean(algos_data[algo]['qualite'])
        algos_data[algo]['vitesse'] = np.mean(algos_data[algo]['vitesse'])
        algos_data[algo]['robustesse'] = np.mean(algos_data[algo]['robustesse'])
        algos_data[algo]['meilleur'] = np.mean(algos_data[algo]['meilleur'])
    
    # Normaliser les valeurs (inverser pour que plus grand = meilleur)
    all_qualite = [algos_data[a]['qualite'] for a in algos_data]
    all_vitesse = [algos_data[a]['vitesse'] for a in algos_data]
    all_robustesse = [algos_data[a]['robustesse'] for a in algos_data]
    all_meilleur = [algos_data[a]['meilleur'] for a in algos_data]
    
    max_qualite = max(all_qualite)
    max_vitesse = max(all_vitesse)
    max_robustesse = max(all_robustesse)
    max_meilleur = max(all_meilleur)
    
    for algo in algos_data:
        # Inverser: meilleur = plus grand
        algos_data[algo]['qualite_norm'] = 1 - (algos_data[algo]['qualite'] / max_qualite)
        algos_data[algo]['vitesse_norm'] = 1 - (algos_data[algo]['vitesse'] / max_vitesse)
        algos_data[algo]['robustesse_norm'] = 1 - (algos_data[algo]['robustesse'] / max_robustesse)
        algos_data[algo]['meilleur_norm'] = 1 - (algos_data[algo]['meilleur'] / max_meilleur)
    
    # Créer le radar chart
    categories = ['Qualité\nMoyenne', 'Vitesse', 'Robustesse', 'Meilleure\nSolution']
    N = len(categories)
    
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]
    
    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
    
    couleurs = ['blue', 'green', 'orange', 'red', 'purple', 'brown', 'pink', 'cyan']
    
    for idx, (algo, data) in enumerate(algos_data.items()):
        values = [
            data['qualite_norm'],
            data['vitesse_norm'],
            data['robustesse_norm'],
            data['meilleur_norm']
        ]
        values += values[:1]
        
        ax.plot(angles, values, 'o-', linewidth=2, label=algo, 
               color=couleurs[idx % len(couleurs)])
        ax.fill(angles, values, alpha=0.15, color=couleurs[idx % len(couleurs)])
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=11)
    ax.set_ylim(0, 1)
    ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(['0.2', '0.4', '0.6', '0.8', '1.0'], fontsize=9)
    ax.grid(True)
    
    ax.set_title('Comparaison Multi-Critères des Algorithmes\n(1.0 = meilleur)', 
                fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=10)
    
    plt.tight_layout()
    return fig


def graphique_taux_succes():
    """Graphique du taux de succès (% de solutions < seuil)"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    
    for idx, inst in enumerate(instances):
        ax = axes[idx]
        
        with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        algos = list(resultats.keys())
        
        # Calculer le seuil (110% du meilleur coût moyen)
        meilleur_cout_moyen = min([resultats[a]['cout_moyen'] for a in algos])
        seuil = meilleur_cout_moyen * 1.1
        
        taux_succes = []
        for algo in algos:
            couts = resultats[algo]['couts']
            nb_succes = sum(1 for c in couts if c < seuil)
            taux = (nb_succes / len(couts)) * 100
            taux_succes.append(taux)
        
        # Créer le graphique en barres
        couleurs = ['lightblue', 'lightgreen', 'lightyellow', 'lightcoral', 
                   'lightpink', 'lavender', 'peachpuff', 'lightcyan']
        bars = ax.bar(range(len(algos)), taux_succes, 
                     color=couleurs[:len(algos)], edgecolor='black', linewidth=1)
        
        # Ajouter les valeurs sur les barres
        for i, (bar, taux) in enumerate(zip(bars, taux_succes)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{taux:.0f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        ax.set_xticks(range(len(algos)))
        ax.set_xticklabels(algos, rotation=45, ha='right')
        ax.set_ylabel('Taux de Succès (%)', fontsize=11)
        ax.set_title(f'{inst}\n(Seuil: {seuil:.1f})', fontsize=11, fontweight='bold')
        ax.set_ylim(0, 105)
        ax.grid(True, alpha=0.3, axis='y')
        ax.axhline(y=50, color='red', linestyle='--', alpha=0.5, linewidth=1)
    
    plt.suptitle('Taux de Succès des Algorithmes\n(% de solutions < 110% du meilleur coût moyen)', 
                fontsize=13, fontweight='bold', y=1.02)
    plt.tight_layout()
    return fig


def graphique_efficacite():
    """Efficacité: qualité obtenue par évaluation utilisée"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    x = np.arange(len(instances))
    largeur = 0.1
    
    # Collecter les données
    with open(f'resultats/{instances[0]}_resultats.json', 'r', encoding='utf-8') as f:
        resultats_test = json.load(f)
    algos = list(resultats_test.keys())
    
    couleurs = ['#1f77b4', '#2ca02c', '#ff7f0e', '#d62728', '#9467bd', 
               '#8c564b', '#e377c2', '#17becf']
    
    for i, algo in enumerate(algos):
        efficacites = []
        for inst in instances:
            with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
                resultats = json.load(f)
            
            if algo in resultats:
                # Efficacité = 1 / (cout_moyen / eval_moyen)
                # Plus c'est élevé, mieux c'est
                cout_moyen = resultats[algo]['cout_moyen']
                eval_moyen = resultats[algo]['eval_moyen']
                efficacite = eval_moyen / cout_moyen  # Inversé pour que plus grand = meilleur
                efficacites.append(efficacite)
            else:
                efficacites.append(0)
        
        ax.bar(x + i*largeur, efficacites, largeur, label=algo, color=couleurs[i])
    
    ax.set_xlabel('Instance', fontsize=12)
    ax.set_ylabel('Efficacité (Évaluations / Coût)', fontsize=12)
    ax.set_title('Efficacité des Algorithmes\n(Plus élevé = meilleur)', 
                fontsize=14, fontweight='bold')
    ax.set_xticks(x + largeur * 3.5)
    ax.set_xticklabels(instances)
    ax.legend(fontsize=9, ncol=2)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    return fig


def graphique_pareto_front():
    """Front de Pareto: algorithmes non-dominés (temps vs qualité)"""
    instances = ['Instance_A', 'Instance_B', 'Instance_C']
    
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    
    couleurs = {'HC_Best': 'blue', 'HC_First': 'green', 
                'HCMD': 'orange', 'RS': 'red', 'Tabou': 'purple',
                'GRASP': 'brown', 'VNS': 'pink', 'ILS': 'cyan'}
    
    for idx, inst in enumerate(instances):
        ax = axes[idx]
        
        with open(f'resultats/{inst}_resultats.json', 'r', encoding='utf-8') as f:
            resultats = json.load(f)
        
        # Extraire temps et qualité
        points = []
        for algo, res in resultats.items():
            points.append({
                'algo': algo,
                'temps': res['temps_moyen'],
                'cout': res['cout_moyen']
            })
        
        # Identifier le front de Pareto
        pareto = []
        for p in points:
            domine = False
            for q in points:
                if q['temps'] < p['temps'] and q['cout'] < p['cout']:
                    domine = True
                    break
            if not domine:
                pareto.append(p)
        
        # Tracer tous les points
        for p in points:
            est_pareto = p in pareto
            marker = 's' if est_pareto else 'o'
            size = 200 if est_pareto else 100
            alpha = 1.0 if est_pareto else 0.4
            
            ax.scatter(p['temps'], p['cout'], 
                      c=couleurs.get(p['algo'], 'black'),
                      marker=marker, s=size, alpha=alpha,
                      edgecolors='black' if est_pareto else 'none',
                      linewidths=2 if est_pareto else 0,
                      label=p['algo'] if est_pareto else '')
        
        # Tracer le front de Pareto
        if len(pareto) > 1:
            pareto_sorted = sorted(pareto, key=lambda x: x['temps'])
            temps_pareto = [p['temps'] for p in pareto_sorted]
            cout_pareto = [p['cout'] for p in pareto_sorted]
            ax.plot(temps_pareto, cout_pareto, 'k--', alpha=0.5, linewidth=2)
        
        ax.set_xlabel('Temps Moyen (s)', fontsize=11)
        ax.set_ylabel('Coût Moyen', fontsize=11)
        ax.set_title(f'{inst}\n(Carrés = Front de Pareto)', fontsize=11, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        if idx == 2:
            ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
    
    plt.suptitle('Front de Pareto: Algorithmes Non-Dominés', 
                fontsize=13, fontweight='bold', y=1.02)
    plt.tight_layout()
    return fig


def generer_tous_graphiques_supplementaires():
    """Générer tous les graphiques supplémentaires"""
    import os
    os.makedirs('resultats', exist_ok=True)
    
    print("\nGénération des graphiques supplémentaires...")
    
    # Violin Plot
    try:
        fig = graphique_violin_plot()
        fig.savefig('resultats/violin_plot.png', dpi=150, bbox_inches='tight')
        plt.close(fig)
        print("✓ Violin Plot")
    except Exception as e:
        print(f"✗ Violin Plot: {e}")
    
    # Radar Chart
    try:
        fig = graphique_radar_chart()
        fig.savefig('resultats/radar_chart.png', dpi=150, bbox_inches='tight')
        plt.close(fig)
        print("✓ Radar Chart")
    except Exception as e:
        print(f"✗ Radar Chart: {e}")
    
    # Taux de Succès
    try:
        fig = graphique_taux_succes()
        fig.savefig('resultats/taux_succes.png', dpi=150, bbox_inches='tight')
        plt.close(fig)
        print("✓ Taux de Succès")
    except Exception as e:
        print(f"✗ Taux de Succès: {e}")
    
    # Efficacité
    try:
        fig = graphique_efficacite()
        fig.savefig('resultats/efficacite.png', dpi=150, bbox_inches='tight')
        plt.close(fig)
        print("✓ Efficacité")
    except Exception as e:
        print(f"✗ Efficacité: {e}")
    
    # Pareto Front
    try:
        fig = graphique_pareto_front()
        fig.savefig('resultats/pareto_front.png', dpi=150, bbox_inches='tight')
        plt.close(fig)
        print("✓ Front de Pareto")
    except Exception as e:
        print(f"✗ Front de Pareto: {e}")
    
    print("\nTous les graphiques supplémentaires ont été générés!")
    print("\nFichiers créés:")
    print("  - resultats/violin_plot.png")
    print("  - resultats/radar_chart.png")
    print("  - resultats/taux_succes.png")
    print("  - resultats/efficacite.png")
    print("  - resultats/pareto_front.png")


if __name__ == "__main__":
    generer_tous_graphiques_supplementaires()
