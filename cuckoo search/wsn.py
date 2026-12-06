
import random

graph = {
    'S': {'A': 2, 'B': 4},
    'A': {'C': 2, 'D': 5},
    'B': {'C': 3, 'D': 1},
    'C': {'BS': 4},
    'D': {'BS': 3},
    'BS': {}
}

num_nests = 5
iterations = 50
pa = 0.25

def generate_route():
    route = ['S']
    current = 'S'

    while current != 'BS':
        current = random.choice(list(graph[current].keys()))
        route.append(current)

    return route

def fitness(route):
    energy = 0

    for i in range(len(route) - 1):
        energy += graph[route[i]][route[i + 1]]

    return energy

def levy_flight(route):
    new_route = generate_route()

    # Preserve the first part of the existing route
    if random.random() < 0.5 and len(route) > 2:
        first_node = route[1]

        new_route = ['S', first_node]
        current = first_node

        while current != 'BS':
            current = random.choice(list(graph[current].keys()))
            new_route.append(current)

    return new_route

# Initialize nests
nests = [generate_route() for _ in range(num_nests)]

best_route = min(nests, key=fitness)
best_energy = fitness(best_route)

for iteration in range(iterations):

    # Generate new solutions
    for i in range(num_nests):

        new_route = levy_flight(nests[i])

        if fitness(new_route) < fitness(nests[i]):
            nests[i] = new_route

    # Abandon worst nests
    sorted_nests = sorted(nests, key=fitness)
    abandon_count = max(1, int(pa * num_nests))

    for i in range(num_nests - abandon_count, num_nests):
        nests[nests.index(sorted_nests[i])] = generate_route()

    # Update best solution
    current_best = min(nests, key=fitness)

    if fitness(current_best) < best_energy:
        best_route = current_best[:]
        best_energy = fitness(current_best)

print("Best Route:", " -> ".join(best_route))
print("Minimum Energy:", best_energy)
