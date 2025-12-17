import os
import numpy as np
import matplotlib.pyplot as plt
base_path = "data/instances"  ## à adapter en fonction de votre path


#--------Helper functions------------

def lire_instance(nom_fichier):
    with open(nom_fichier, "r") as f:
        lignes = f.readlines()

    capacity = 0
    coords = []
    demands = []

    lecture_coords = False
    lecture_demands = False

    for ligne in lignes:
        ligne = ligne.strip()

        if ligne.startswith("DIMENSION"):
            dim = int(ligne.split(":")[1].strip())

        if ligne.startswith("CAPACITY"):
            capacity = int(ligne.split(":")[1].strip())

        elif ligne.startswith("NODE_COORD_SECTION"):
            lecture_coords = True
            lecture_demands = False
            continue

        elif ligne.startswith("DEMAND_SECTION"):
            lecture_coords = False
            lecture_demands = True
            continue

        elif lecture_coords:
            _, x, y = ligne.split()
            coords.append([float(x), float(y)])

        elif lecture_demands:
            _, d = ligne.split()
            demands.append(int(d))

    return dim,capacity, coords, demands


#dist_mat in hm(m*100)
def dist_mat(coord):
    coord = np.array(coord)
    diff = coord[:, None, :] - coord[None, :, :]
    return np.sqrt(np.sum(diff**2, axis=2))




#dist_mat in hm(m*100)
def all_data():

    base_path = "data/instances"  ## à adapter en fonction de votre path
    dimensions = []
    capacities = []
    coord_list = []
    demands_list = []
    dist_matrices = []

    for i in range(1, 13):
        filename = f"{i:02d}.txt"
        file_path = os.path.join(base_path, filename)
        dim, capacity, coords, demands = lire_instance(file_path)
        dimensions.append(dim)
        capacities.append(capacity)
        coord_list.append(coords)
        demands_list.append(demands)
        dist_matrices.append(dist_mat(coords))

    return dimensions, capacities, coord_list, demands_list, dist_matrices


#--------Heuristic functions------------

def greedy_cvrp(demands, capacity, dist_matrix):
    '''
    Greedy algo for cvrp: takes as arguments:
    -demands: list of demands of each clients, demands[0] = 0 for the depot
    -capacity: vehicle capacity
    -dist_matrix: numpy array of distances in hm
    Returns:
    -routes: list of routes, each route is a list of node indices, e.g. [0, 5, 3, 0].
    '''

    n = len(demands) - 1  # nb of clients (without depot 0)
    unserved = list(range(1, n + 1))
    routes = []

    while unserved:
        route = [0]      # start from depot
        load = 0
        current = 0

        while True:
            # clients that we still have to visit and that don't have more demand than what we have
            clients = [i for i in unserved if load + demands[i] <= capacity]

            # if no more feasible clients we go back to the depot
            if not clients:
                break

            # Find the nearest client among the remaining ones:
            nearest_client = None
            nearest_distance = float("inf")

            for j in clients:
                d = dist_matrix[current, j]
                if d < nearest_distance:
                    nearest_distance = d
                    nearest_client = j

            next_client = nearest_client

            route.append(next_client)
            unserved.remove(next_client)
            load += demands[next_client]
            current = next_client

        # return to depot
        route.append(0)
        routes.append(route)

    return routes


def ClarknWright(init_sol, dim, capacity, demand, dist_mat, nb_trucks, alpha, mu, v):
    """
    init_sol: initial solution where every client comes to the depot alone
    This should be a list of routes(the initial solution should be [[0,1], [0,2], [0,3], ... , [0,n]])

    dim: number of nodes

    capacity: vehicle capacity

    demand: list of demands of each clients, demand[0] = 0 for the depot

    dist_mat: matrix of distances in hm
    
    nb_trucks: number of trucks available
            
    Returns:
    - improved solution after applying Clark and Wright savings algorithm
    """
    # Compute savings for each pair of nodes




    return 




#Functions to evaluate the solution

def total_distance(routes, dist_matrix):
    """
    Compute the total distance of all routes in hm.

    routes: list of routes, each route is a list of node indices.
    dist_matrix: matrix of distances in hm.

    Returns:
    - total length of all routes(in hm).
    """
    total = 0
    for r in routes:
        for i in range(len(r) - 1):
            total += dist_matrix[r[i], r[i + 1]]
    return total


def total_co2(routes, demands, dist_matrix, truck_capacity, emission_per_ton_km=311.0):
    """
    Compute the total CO2 emissions (in g) for a solution.

    We assume:
    - demands are in kilograms,
    - the truck emits `emission_per_ton_km` grams of CO2 per ton-km,
    - either the truck carries the remaining load of the route on each arc(so when a truck goes on a tour he only takes what he'll need for this tour),
      or it always goes on a tour with its full capacity(truck_capacity). We can modify it in the code (*).

    routes: list of routes, for example: [ [0, 5, 3, 0], ... ]
    demands: list of demands, demands[0] = 0 (depot)
    dist_matrix: matrix of distances in hm
    truck_capacity: maximum capacity of a truck
    emission_per_ton_km: grams of CO2 per ton per km (by default = to 311)
    

    Returns:
    - total_grams: total grams of CO2 emitted.
    """
    total_grams = 0

    for r in routes:
        # customers in the route (without the depot)
        customers = [i for i in r if i != 0]
        if not customers:
            continue


        # (*) two options for the initial load of the truck:

        # initial load in kg = sum of demands of all customers in the route
        # load_kg = sum(demands[i] for i in customers)

        # or it can be by default the capacity of the truck
        load_kg = truck_capacity


        for i in range(len(r) - 1):
            u, v = r[i], r[i + 1]
            load_tons = load_kg / 1000.0
            d = dist_matrix[u, v]/10    #since dist_matrix is in hm, we convert to km
            total_grams += d * load_tons * emission_per_ton_km

            # when arriving at a customer, we deliver its demand and reduce the load
            if v != 0:
                load_kg -= demands[v]

    return total_grams


def save_figure_sol(routes, coords, out_name):
    """
    Plot CVRP routes and save the figure to a file.

    Parameters
    ----------
    routes : list of lists
        Each route is a list of client indices (including depot if you want).
    coords : dict or list
        coords[i] = (x, y) coordinates of client i.
    filename : str
        Path where the figure will be saved.
    """

    plt.figure(figsize=(8, 8))

    for r in routes:
        # Extract x and y coordinates for the route
        x = [coords[i][0] for i in r]
        y = [coords[i][1] for i in r]

        # Plot the route
        plt.plot(x, y, marker='o')

    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("CVRP Solution Routes")
    plt.grid(True)

    # Save the figure to a file
    plt.savefig(f"{out_name}", dpi=300, bbox_inches="tight")
    plt.close()



#Functions to improve te solution we got from our greedy algo


if __name__ == "__main__":
    nb_tests = 12    #number of instances to test(<=12)
    dimensions, capacities, coord_list, demands_list, dist_matrices = all_data()
    for i in range(nb_tests):
        print(f"-------Instance {i+1}--------")
        dim = dimensions[i]
        truck_capacity = capacities[i]
        coords = coord_list[i]
        demands = demands_list[i]
        dist_matrix = dist_matrices[i]

        routes = greedy_cvrp(demands, truck_capacity, dist_matrix)

        #write the results in a file (we don''t do it for the last 2 instaces because it's too big)
        if i < 10:
            out_name = f"solutions/solution_greedy_instance_{i+1}.png"
            save_figure_sol(routes, coords, out_name)

        #print results
        nb_tours = len(routes)
        total_dist = total_distance(routes, dist_matrix)
        total_dist_km = total_dist//10
        total_grams = total_co2(routes, demands, dist_matrix, truck_capacity)
        print(f"nb of tours: {nb_tours}")
        print(f"Total distance: {total_dist_km}km")
        print(f"Total CO2 emissions: {total_grams//1000}kg\n")