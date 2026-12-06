
import random

# Distance between cities
distance = [
    [0, 2, 4, 5],
    [2, 0, 3, 4],
    [4, 3, 0, 2],
    [5, 4, 2, 0]
]

num_cities = 4
num_ants = 5
iterations = 50

alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone
pheromone = [
    [1 for j in range(num_cities)]
    for i in range(num_cities)
]

# Heuristic information
heuristic = [
    [
        0 if distance[i][j] == 0
        else 1 / distance[i][j]
        for j in range(num_cities)
    ]
    for i in range(num_cities)
]

best_route = None
best_distance = float('inf')

for iteration in range(iterations):

    all_routes = []
    all_distances = []

    # Each ant constructs a route
    for ant in range(num_ants):

        route = [random.randint(0, num_cities - 1)]

        while len(route) < num_cities:

            current = route[-1]

            unvisited = [
                city for city in range(num_cities)
                if city not in route
            ]

            probabilities = []

            for city in unvisited:
                value = (
                    pheromone[current][city] ** alpha
                    * heuristic[current][city] ** beta
                )
                probabilities.append(value)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            route.append(next_city)

        # Return to starting city
        route.append(route[0])

        # Calculate total distance
        total_distance = 0

        for i in range(len(route) - 1):
            total_distance += distance[route[i]][route[i + 1]]

        all_routes.append(route)
        all_distances.append(total_distance)

        if total_distance < best_distance:
            best_distance = total_distance
            best_route = route[:]

    # Pheromone evaporation
    for i in range(num_cities):
        for j in range(num_cities):
            pheromone[i][j] *= (1 - rho)

    # Pheromone deposit
    for ant in range(num_ants):

        deposit = Q / all_distances[ant]
        route = all_routes[ant]

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

    print("Iteration", iteration + 1,
          "Best Distance =", best_distance)

# Display final result
city_names = ['A', 'B', 'C', 'D']

print("\nBest Route:")
print(" -> ".join(city_names[i] for i in best_route))

print("Minimum Distance:", best_distance)
