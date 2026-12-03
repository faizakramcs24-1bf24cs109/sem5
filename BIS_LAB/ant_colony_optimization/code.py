import numpy as np

# Distance matrix between 4 cities
distance = np.array([
    [0,  2,  3,  4],
    [2,  0,  5,  3],
    [3,  5,  0,  2],
    [4,  3,  2,  0]
])

n = len(distance)

# Parameters
ants = 4
iterations = 50
alpha = 1       # Pheromone importance
beta = 2        # Distance importance
evaporation = 0.5
Q = 100

# Initialize pheromone
pheromone = np.ones((n, n))

best_path = None
best_distance = float('inf')

# ACO algorithm
for iteration in range(iterations):

    all_paths = []
    all_distances = []

    for ant in range(ants):

        path = [np.random.randint(n)]

        # Visit all cities
        while len(path) < n:

            current = path[-1]
            unvisited = [i for i in range(n) if i not in path]

            probabilities = []

            for city in unvisited:
                p = (pheromone[current][city] ** alpha) * \
                    ((1 / distance[current][city]) ** beta)
                probabilities.append(p)

            probabilities = np.array(probabilities)
            probabilities = probabilities / probabilities.sum()

            next_city = np.random.choice(
                unvisited, p=probabilities
            )

            path.append(next_city)

        # Calculate total path distance (including return)
        total_distance = sum(
            distance[path[i]][path[i+1]]
            for i in range(n-1)
        )
        total_distance += distance[path[-1]][path[0]]

        all_paths.append(path)
        all_distances.append(total_distance)

        # Update best path
        if total_distance < best_distance:
            best_distance = total_distance
            best_path = path.copy()

    # Pheromone evaporation
    pheromone *= (1 - evaporation)

    # Pheromone deposit
    for path, dist in zip(all_paths, all_distances):
        for i in range(n):
            a = path[i]
            b = path[(i + 1) % n]
            pheromone[a][b] += Q / dist
            pheromone[b][a] += Q / dist

# Display result
print("Best Path:", best_path)
print("Shortest Distance:", best_distance)
