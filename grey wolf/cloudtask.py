
import random

# Task execution times
tasks = [4, 6, 2, 8, 3]

# Number of virtual machines
num_vms = 3

# GWO parameters
num_wolves = 5
iterations = 50

# Convert continuous wolf position into VM assignments
def decode(position):
    return [
        min(num_vms - 1, max(0, round(x)))
        for x in position
    ]

# Calculate makespan
def fitness(position):
    assignment = decode(position)

    vm_loads = [0] * num_vms

    for i in range(len(tasks)):
        vm_loads[assignment[i]] += tasks[i]

    return max(vm_loads)

# Initialize wolf positions randomly
wolves = [
    [random.uniform(0, num_vms - 1) for _ in tasks]
    for _ in range(num_wolves)
]

# Store the best solution found so far
best_position = None
best_fitness = float('inf')

for iteration in range(iterations):

    # Sort wolves according to fitness
    sorted_wolves = sorted(wolves, key=fitness)

    # Select alpha, beta and delta
    alpha = sorted_wolves[0][:]
    beta = sorted_wolves[1][:]
    delta = sorted_wolves[2][:]

    # Update global best
    if fitness(alpha) < best_fitness:
        best_fitness = fitness(alpha)
        best_position = alpha[:]

    # Decrease a from 2 to 0
    a = 2 - 2 * iteration / iterations

    new_wolves = []

    for wolf in wolves:
        new_position = []

        for j in range(len(tasks)):

            # Alpha update
            r1 = random.random()
            r2 = random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha[j] - wolf[j])
            X1 = alpha[j] - A1 * D_alpha

            # Beta update
            r1 = random.random()
            r2 = random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta[j] - wolf[j])
            X2 = beta[j] - A2 * D_beta

            # Delta update
            r1 = random.random()
            r2 = random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta[j] - wolf[j])
            X3 = delta[j] - A3 * D_delta

            # Calculate new position
            new_value = (X1 + X2 + X3) / 3

            # Keep position within valid VM range
            new_value = max(0, min(num_vms - 1, new_value))

            new_position.append(new_value)

        new_wolves.append(new_position)

    wolves = new_wolves

# Decode the best solution
final_assignment = decode(best_position)

# Calculate final VM loads
vm_loads = [0] * num_vms

for i in range(len(tasks)):
    vm_loads[final_assignment[i]] += tasks[i]

# Display results
print("Task Execution Times:", tasks)
print("\nBest Task Assignment:")

for i in range(len(tasks)):
    print("Task", i + 1, "-> VM", final_assignment[i] + 1)

print("\nVM Loads:", vm_loads)
print("Minimum Makespan:", best_fitness)
