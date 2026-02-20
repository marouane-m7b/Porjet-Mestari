"""Test simple des imports"""
import sys
print("Testing imports...")

try:
    from modele_tsp import InstanceTSP
    print("✅ modele_tsp")
except Exception as e:
    print(f"❌ modele_tsp: {e}")
    sys.exit(1)

try:
    from algorithmes import (HillClimbingBest, HillClimbingFirst, 
                             HillClimbingMultiDemarrage, RecuitSimule, 
                             RechercheTabou, GRASP, VNS, ILS)
    print("✅ algorithmes (8 classes)")
except Exception as e:
    print(f"❌ algorithmes: {e}")
    sys.exit(1)

# Test rapide
inst = InstanceTSP(10, 'Test', 42)
inst.generer_villes_aleatoires()
print(f"✅ Instance créée: {len(inst.villes)} villes")

hc = HillClimbingBest(inst)
tour, cout = hc.executer(max_eval=50)
print(f"✅ HC_Best: cout={cout:.2f}")

print("\n✅ TOUS LES IMPORTS FONCTIONNENT!")
