
import random

# Network connections and their energy costs
graph = {
    'S': {'A': 2, 'B': 4},
    'A': {'C': 2, 'D': 5},
    'B': {'C': 3, 'D': 1},
    'C': {'BS': 4},
    'D': {'BS': 3},
    'BS': {}
}

# Cuckoo Search parameters
num_nests = 5
iterations = 50
pa = 0.25

# Generate a random valid route
def generate_route():
    route = ['S']
    current = 'S'

    while current != 'BS':
        next_nodes = list(graph[current].keys())
        current = random.choice(next_nodes)
        route.append(current)

    return route

# Calculate route energy
def fitness(route):
    energy = 0

    for i in range(len(route) - 1):
        energy += graph[route[i]][route[i + 1]]

    return energy

# Generate a new route using discrete Levy-flight adaptation
def levy_flight(route):
    new_route = generate_route()

    # Occasionally retain part of the old route
    if len(route) > 2 and random.random() < 0.5:
        first = route[:2]

        if first[1] in graph['S']:
            new_route = first + generate_route_from(first[1])

    return new_route

# Generate a valid route from a given node
def generate_route_from(start):
    route = [start]
    current = start

    while current != 'BS':
        current = random.choice(list(graph[current].keys()))
        route.append(current)

    return route

# Initialize nests
nests = [generate_route() for _ in range(num_nests)]

# Find best nest
best_route = min(nests, key=fitness)
best_energy = fitness(best_route)

for iteration in range(iterations):

    # Generate new cuckoo routes
    for i in range(num_nests):

        new_route = levy_flight(nests[i])

        # Replace nest if new route is better
        if fitness(new_route) < fitness(nests[i]):
            nests[i] = new_route

    # Abandon a fraction of poor nests
    sorted_nests = sorted(nests, key=fitness)

    abandon_count = max(1, int(pa * num_nests))

    for i in range(num_nests - abandon_count, num_nests):
        nests[i] = generate_route()

    # Update best solution
    current_best = min(nests, key=fitness)

    if fitness(current_best) < best_energy:
        best_route = current_best[:]
        best_energy = fitness(current_best)

# Display result
print("Best Route:", " -> ".join(best_route))
print("Minimum Energy:", best_energy)
