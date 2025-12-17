from old_fcts.heuristicsCVRP import *
from old_fcts.utils import *
#tests

# Distance matrix (symmetric)
dist = np.array([
    [0, 2, 9, 10],
    [2, 0, 6, 4],
    [9, 6, 0, 8],
    [10, 4, 8, 0]
])

# Demand for each city (0 is depot)
demand = np.array([0, 2, 3, 4], dtype=int)

truck_capacity = 5

cost = greedy(dist.copy(), demand.copy(), truck_capacity)
print("\nTotal route cost:", cost)



# Distance matrix (6x6): depot = city 0
dist = np.array([
    [0, 4, 8, 7, 3, 9],
    [4, 0, 5, 6, 7, 8],
    [8, 5, 0, 3, 4, 6],
    [7, 6, 3, 0, 5, 7],
    [3, 7, 4, 5, 0, 6],
    [9, 8, 6, 7, 6, 0]
])

# Demand of each city (index 0 is depot)
demand = np.array([0, 3, 4, 2, 5, 3], dtype=int)

# Truck capacity
truck_capacity = 7

cost = greedy(dist.copy(), demand.copy(), truck_capacity)
print("\nTotal route cost:", cost)



#test on given data 01.txt
print(f"\n\nTest for 01.txt:\n")
truck_capacity = 10000
coord, demand = list_cities("01.txt")
distance = dist_numpy(coord)
cost = greedy(distance, demand, truck_capacity)
print("\nTotal route cost:", cost)



    
