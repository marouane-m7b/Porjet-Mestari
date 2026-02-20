"""
Script pour tester tous les fichiers Python
"""
import sys

def tester_imports():
    """Tester tous les imports"""
    print("="*60)
    print("TEST DES IMPORTS")
    print("="*60)
    
    try:
        import modele_tsp
        print("✅ modele_tsp.py")
    except Exception as e:
        print(f"❌ modele_tsp.py: {e}")
        return False
    
    try:
        import algorithmes
        print("✅ algorithmes.py")
    except Exception as e:
        print(f"❌ algorithmes.py: {e}")
        return False
    
    try:
        import experimentation
        print("✅ experimentation.py")
    except Exception as e:
        print(f"❌ experimentation.py: {e}")
        return False
    
    try:
        import visualisation
        print("✅ visualisation.py")
    except Exception as e:
        print(f"❌ visualisation.py: {e}")
        return False
    
    try:
        import analyse
        print("✅ analyse.py")
    except Exception as e:
        print(f"❌ analyse.py: {e}")
        return False
    
    try:
        import graphiques_avances
        print("✅ graphiques_avances.py")
    except Exception as e:
        print(f"❌ graphiques_avances.py: {e}")
        return False
    
    try:
        import tout_generer
        print("✅ tout_generer.py")
    except Exception as e:
        print(f"❌ tout_generer.py: {e}")
        return False
    
    return True

def tester_fonctionnalites():
    """Tester les fonctionnalités de base"""
    print("\n" + "="*60)
    print("TEST DES FONCTIONNALITÉS")
    print("="*60)
    
    try:
        from modele_tsp import InstanceTSP
        inst = InstanceTSP(10, 'Test', 42)
        inst.generer_villes_aleatoires()
        print(f"✅ Génération d'instance: {len(inst.villes)} villes")
    except Exception as e:
        print(f"❌ Génération d'instance: {e}")
        return False
    
    try:
        from algorithmes import HillClimbingBest
        hc = HillClimbingBest(inst)
        tour, cout = hc.executer(max_eval=50)
        print(f"✅ Hill Climbing Best: cout={cout:.2f}, evals={hc.evaluations}")
    except Exception as e:
        print(f"❌ Hill Climbing Best: {e}")
        return False
    
    try:
        from algorithmes import RecuitSimule
        rs = RecuitSimule(inst)
        tour, cout = rs.executer(max_eval=50)
        print(f"✅ Recuit Simulé: cout={cout:.2f}, evals={rs.evaluations}")
    except Exception as e:
        print(f"❌ Recuit Simulé: {e}")
        return False
    
    try:
        from algorithmes import RechercheTabou
        tabou = RechercheTabou(inst)
        tour, cout = tabou.executer(max_eval=50)
        print(f"✅ Recherche Tabou: cout={cout:.2f}, evals={tabou.evaluations}")
    except Exception as e:
        print(f"❌ Recherche Tabou: {e}")
        return False
    
    try:
        from experimentation import Experimentation
        exp = Experimentation(inst)
        print("✅ Framework expérimental")
    except Exception as e:
        print(f"❌ Framework expérimental: {e}")
        return False
    
    return True

def main():
    """Exécuter tous les tests"""
    print("\n" + "╔" + "="*58 + "╗")
    print("║" + " "*15 + "TEST COMPLET DU PROJET" + " "*21 + "║")
    print("╚" + "="*58 + "╝\n")
    
    if not tester_imports():
        print("\n❌ ÉCHEC: Problème avec les imports")
        sys.exit(1)
    
    if not tester_fonctionnalites():
        print("\n❌ ÉCHEC: Problème avec les fonctionnalités")
        sys.exit(1)
    
    print("\n" + "="*60)
    print("✅ TOUS LES TESTS SONT PASSÉS!")
    print("="*60)
    print("\n📝 Fichiers Python vérifiés:")
    print("   ✅ modele_tsp.py")
    print("   ✅ algorithmes.py (8 métaheuristiques)")
    print("   ✅ experimentation.py")
    print("   ✅ visualisation.py")
    print("   ✅ analyse.py")
    print("   ✅ graphiques_avances.py")
    print("   ✅ tout_generer.py")
    print("\n🚀 Vous pouvez maintenant exécuter:")
    print("   python tout_generer.py")
    print("\n")

if __name__ == "__main__":
    main()
