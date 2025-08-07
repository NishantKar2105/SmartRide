import numpy as np
from scipy.optimize import linear_sum_assignment


def hungarian_match(cost_matrix):

    cost_matrix = np.array(cost_matrix)
    rider_indices, driver_indices = linear_sum_assignment(cost_matrix)
    return list(zip(rider_indices, driver_indices))


def greedy_match(cost_matrix):
    
    n_riders, n_drivers = len(cost_matrix), len(cost_matrix[0])
    matched_riders = set()
    matched_drivers = set()
    matches = []

    # Flatten the matrix into (cost, rider, driver) tuples
    triplets = [
        (cost_matrix[r][d], r, d)
        for r in range(n_riders)
        for d in range(n_drivers)
    ]

    # Sort by cost (lowest first)
    triplets.sort()

    for cost, r, d in triplets:
        if r not in matched_riders and d not in matched_drivers:
            matches.append((r, d))
            matched_riders.add(r)
            matched_drivers.add(d)

    return matches
