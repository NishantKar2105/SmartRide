import numpy as np
from match_engine.bipartite_matcher import hungarian_match, greedy_match

# Simulated ETA matrix: rows = riders, cols = drivers
cost_matrix = np.array([
    [4, 7, 5],   # Rider 0
    [6, 3, 2],   # Rider 1
    [5, 4, 6],   # Rider 2
])

print("Cost Matrix (ETA in mins):")
print(cost_matrix)

# Run Hungarian Algorithm (optimal)
optimal_matches = hungarian_match(cost_matrix)
print("\n🔷 Optimal Matches (Hungarian Algorithm):")
for rider, driver in optimal_matches:
    print(f"Rider {rider} ↔ Driver {driver} | ETA = {cost_matrix[rider][driver]} mins")

# Run Greedy Algorithm (fast)
greedy_matches = greedy_match(cost_matrix)
print("\n⚡ Greedy Matches:")
for rider, driver in greedy_matches:
    print(f"Rider {rider} ↔ Driver {driver} | ETA = {cost_matrix[rider][driver]} mins")
