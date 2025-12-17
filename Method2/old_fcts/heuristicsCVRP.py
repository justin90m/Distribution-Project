import math
from old_fcts.utils import *
import numpy as np

#heuristics for CVRP
#Takes as args the matrix of distances between each cities, the demand of each cities, and the truck capacity
#and returns a solution to the CVRP found with the greedy algo for 1 truck
def greedy(dist, demand, truck_capacity):
    nb_cities = len(demand)
    current_city = 0
    total_cost = 0
    current_capacity = truck_capacity
    i = 0
    while np.sum(demand)>0:
        distances = dist[current_city]
        #we look for the closest city we haven't visited yet
        min_dist = 10**5
        if current_capacity > 0:
            for city in range(nb_cities):
                if demand[city]!=0 and distances[city]<min_dist:
                    next_city = city
                    min_dist = distances[city]
        else:
            print("Truck Empty: We go back to the depot!")
            next_city = 0
            current_capacity = truck_capacity
    
        delivered = min(current_capacity, demand[next_city])
        demand[next_city] -= delivered
        current_capacity -= delivered

        cost=dist[current_city][next_city]
        total_cost+=cost
        print(f"Step {i}: City {current_city} -> City {next_city}\nCost: {cost}")

        current_city = next_city
        i+=1

    print(f"All cities visited, we go back to the depot\nCost: {dist[current_city][0]}")
    total_cost+=dist[current_city][0]
    return total_cost


