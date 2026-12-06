
import random

# Distance matrix: 0 represents the depot
distance = [
    [0, 10, 15, 20, 12, 18],
    [10, 0, 8, 14, 10, 16],
    [15, 8, 0, 12, 9, 13],
    [20, 14, 12, 0, 11, 7],
    [12, 10, 9, 11, 0, 6],
    [18, 16, 13, 7, 6, 0]
]

# Customers to be visited
customers = [1, 2, 3, 4, 5]

# Input parameters
population_size = int(input("Enter population size: "))
crossover_rate = float(input("Enter crossover rate: "))
mutation_rate = float(input("Enter mutation rate: "))
generations = int(input("Enter number of generations: "))


# Generate a random route
def create_route():
    route = customers.copy()
    random.shuffle(route)
    return route


# Calculate total distance of a route
def calculate_distance(route):
    total = distance[0][route[0]]

    for i in range(len(route) - 1):
        total += distance[route[i]][route[i + 1]]

    total += distance[route[-1]][0]

    return total


# Calculate fitness
def fitness(route):
    return 1 / calculate_distance(route)


# Roulette wheel selection
def selection(population):
    weights = [fitness(route) for route in population]

    return random.choices(
        population, weights=weights, k=1
    )[0].copy()


# Order crossover
def crossover(parent1, parent2):

    if random.random() < crossover_rate:

        start, end = sorted(
            random.sample(range(len(parent1)), 2)
        )

        child1 = [None] * len(parent1)
        child2 = [None] * len(parent2)

        child1[start:end + 1] = parent1[start:end + 1]
        child2[start:end + 1] = parent2[start:end + 1]

        remaining1 = [
            gene for gene in parent2
            if gene not in child1
        ]

        remaining2 = [
            gene for gene in parent1
            if gene not in child2
        ]

        j = 0
        for i in range(len(child1)):
            if child1[i] is None:
                child1[i] = remaining1[j]
                j += 1

        j = 0
        for i in range(len(child2)):
            if child2[i] is None:
                child2[i] = remaining2[j]
                j += 1

        return child1, child2

    return parent1.copy(), parent2.copy()


# Swap mutation
def mutation(route):

    if random.random() < mutation_rate:

        i, j = random.sample(range(len(route)), 2)

        route[i], route[j] = route[j], route[i]

    return route


# Initialize population
population = [
    create_route() for _ in range(population_size)
]

# Find initial best route
best_route = min(population, key=calculate_distance).copy()

# Evolution process
for generation in range(generations):

    new_population = [best_route.copy()]

    while len(new_population) < population_size:

        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)

        if len(new_population) < population_size:
            new_population.append(child2)

    population = new_population

    current_best = min(population, key=calculate_distance)

    if calculate_distance(current_best) < calculate_distance(best_route):
        best_route = current_best.copy()

    print(
        "Generation", generation + 1,
        "Best Route =", best_route,
        "Distance =", calculate_distance(best_route)
    )


# Display final result
print("\n==============================")
print("BEST ROUTE")
print("==============================")

print("Route: 0 ->", end=" ")

for customer in best_route:
    print(customer, "->", end=" ")

print("0")

print("Total Distance:", calculate_distance(best_route))
print("Fitness:", round(fitness(best_route), 6))
