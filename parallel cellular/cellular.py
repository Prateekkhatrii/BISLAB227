
import random

# Number of geographical cells
num_cells = 7

# Available frequencies
frequencies = [1, 2, 3]

# Neighborhood relationships
neighbors = {
    0: [1, 2, 3, 4, 5, 6],
    1: [0],
    2: [0],
    3: [0],
    4: [0],
    5: [0],
    6: [0]
}

# PCA parameters
iterations = 20

# Initialize random frequency assignments
cells = [
    random.choice(frequencies)
    for _ in range(num_cells)
]

# Calculate total interference
def fitness(solution):
    conflicts = 0

    for cell in range(num_cells):
        for neighbor in neighbors[cell]:
            if cell < neighbor:
                if solution[cell] == solution[neighbor]:
                    conflicts += 1

    return conflicts

# Display initial assignment
print("Initial Frequency Assignment:", cells)
print("Initial Interference:", fitness(cells))

# Parallel Cellular Algorithm
best_solution = cells[:]
best_fitness = fitness(cells)

for iteration in range(iterations):

    new_cells = cells[:]

    # Every cell examines its neighbors
    for cell in range(num_cells):

        frequency_cost = {}

        for freq in frequencies:
            conflicts = 0

            for neighbor in neighbors[cell]:
                if cells[neighbor] == freq:
                    conflicts += 1

            frequency_cost[freq] = conflicts

        # Find frequencies with minimum interference
        min_cost = min(frequency_cost.values())

        best_frequencies = [
            freq for freq in frequencies
            if frequency_cost[freq] == min_cost
        ]

        # Choose the current frequency if it is equally good
        if cells[cell] in best_frequencies:
            new_cells[cell] = cells[cell]
        else:
            new_cells[cell] = random.choice(best_frequencies)

    # Update all cells simultaneously
    cells = new_cells

    current_fitness = fitness(cells)

    # Preserve best solution
    if current_fitness < best_fitness:
        best_fitness = current_fitness
        best_solution = cells[:]

    print("\nIteration", iteration + 1)
    print("Frequency Assignment:", cells)
    print("Interference:", current_fitness)

    if best_fitness == 0:
        break

# Final result
print("\nBest Frequency Assignment:")

for i in range(num_cells):
    print("Cell", i + 1, "-> Frequency F" + str(best_solution[i]))

print("Minimum Interference:", best_fitness)
