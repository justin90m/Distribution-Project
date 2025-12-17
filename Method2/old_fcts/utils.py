'''This file contains all the functions to build the matrix of distances, the list of all cities's coordinates from the txt files'''

import math
import numpy as np

#Returns a list [[x0,y0], [x1,y1],...,[xn,yn]] and a list [0, d1,..., dn] with xi, yi being the coordinates of city i, and di its demand 
#Takes a path to a txt file containing the data as input
def list_cities(path):
    coords = []
    demands = []
    in_coord_section = False
    in_demand_section = False

    with open(path, 'r') as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            if line.startswith("NODE_COORD_SECTION"):
                in_coord_section = True
                in_demand_section = False
                continue
            elif line.startswith("DEMAND_SECTION"):
                in_demand_section = True
                in_coord_section = False
                continue

            if in_coord_section:
                parts = line.split()
                if len(parts) >= 3:
                    _, x, y = parts
                    coords.append([float(x), float(y)])

            elif in_demand_section:
                parts = line.split()
                if len(parts) >= 2:
                    _, d = parts
                    demands.append(int(d))

    return coords, demands
                    
#test
'''path = "01.txt"
coord, demand = list_cities(path)
print(coord)
print(demand)'''


#function to compute the matrix D of the (euclidean) distances between each cities from the list of coordinates of each cities
def dist(coord):
    nb_cities = len(coord)
    D = [[math.sqrt((coord[i][0] - coord[j][0])**2 + (coord[i][1] - coord[j][1])**2) for i in range(nb_cities)]for j in range(nb_cities)]
    return D


#fast version for big nb_cities
def dist_numpy(coords):
    """
    Compute the Euclidean distance matrix between all pairs of cities.
    coords : list or np.array of shape (n, 2)
    Returns a (n x n) numpy array D where D[i, j] = distance between city i and j
    """
    coords = np.array(coords, dtype=float)
    diff = coords[:, np.newaxis, :] - coords[np.newaxis, :, :]  # shape (n, n, 2)
    D = np.sqrt(np.sum(diff**2, axis=2))
    return D
