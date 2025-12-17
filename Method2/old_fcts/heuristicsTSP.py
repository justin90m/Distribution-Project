import math
from old_fcts.utils import *
import numpy as np

#Heuristics for TSP

#Takes as input the matrix D of distances between each cities(D[i][j] = distance to go from city i to city j), and returns the cost of the path found by the greedy algo to visit each city 
#This version doesn't take into account the demand
def greedy_algo(D):
    nb_cities = len(D)  #nb of cities we have to visit(we count the starting point but we will start from there so we won't visit it)
    city_visited = [0]   #List of the visited cities(if =[0,1,2] then we visited cities 1 and 20)
    current_city = 0
    total_cost = 0    #The cost is the total distance traveled
    i=0
    while len(city_visited)<nb_cities:
        distances = D[current_city] #List of distances from current city to all other cities

        #we look for the closest city we haven't visited yet:
        min_dist = 10**5
        for city in range(nb_cities):
            if city not in city_visited and distances[city]<min_dist:
                next_city = city
                min_dist = distances[city]
        
        city_visited += [next_city]
        cost=D[current_city][next_city]
        total_cost+=cost
        print(f"Step {i}: City {current_city} -> City {next_city}\nCost: {cost}")
        current_city = next_city
        i+=1
    
    print(f"All cities visited, we go back to the depot\nCost: {D[current_city][0]}")
    total_cost+=D[current_city][0]
    return total_cost



#tests
D1 = [
    [0, 2, 9],
    [1, 0, 6],
    [15, 7, 0]
]
print("Total cost:", greedy_algo(D1))



n = 6
D_hex = [[0]*n for _ in range(n)]
for i in range(n):
    for j in range(n):
        D_hex[i][j] = round(2 * math.sin(abs(i-j) * math.pi / n), 2)

print("\n\nHexagonal network:")
print("Total cost:", greedy_algo(D_hex))
 




D_star = [
    [0, 4, 5, 6, 7, 8],
    [4, 0, 2, 9, 10, 11],
    [5, 2, 0, 8, 9, 12],
    [6, 9, 8, 0, 3, 4],
    [7, 10, 9, 3, 0, 2],
    [8, 11, 12, 4, 2, 0]
]
print("\n\nStar-shaped network:")
print("Total cost:", greedy_algo(D_star))



