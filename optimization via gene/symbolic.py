
import random

# Input dataset
x_values = [1, 2, 3, 4, 5]
y_values = [3, 5, 7, 9, 11]

# Available genes
constants = [1, 2, 3, 4, 5]
operators = ['+', '-', '*']

# Input parameters
population_size = int(input("Enter population size: "))
crossover_rate = float(input("Enter crossover rate: "))
mutation_rate = float(input("Enter mutation rate: "))
generations = int(input("Enter number of generations: "))


# Create a random genetic sequence
# Chromosome structure: [a, x, op1, b, op2]
def create_chromosome():
    return [
        random.choice(constants),
        'x',
        random.choice(operators),
        random.choice(constants),
        random.choice(operators)
    ]


# Gene expression: Convert chromosome into an equation
def express(chromosome, x):
    a = chromosome[0]
    op1 = chromosome[2]
    b = chromosome[3]
    op2 = chromosome[4]

    if op1 == '+':
        result = a + x
    elif op1 == '-':
        result = a - x
    else:
        result = a * x

    if op2 == '+':
        result = result + b
    elif op2 == '-':
        result = result - b
    else:
        result = result * b

    return result


# Calculate fitness using squared error
def fitness(chromosome):
    error = 0

    for i in range(len(x_values)):
        predicted = express(chromosome, x_values[i])
        actual = y_values[i]

        error += (predicted - actual) ** 2

    return 1 / (1 + error)


# Roulette wheel selection
def selection(population):
    weights = [fitness(chromosome) for chromosome in population]

    return random.choices(
        population, weights=weights, k=1
    )[0].copy()


# Single-point crossover
def crossover(parent1, parent2):

    if random.random() < crossover_rate:

        point = random.randint(1, len(parent1) - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

        return child1, child2

    return parent1.copy(), parent2.copy()


# Mutation
def mutation(chromosome):

    for i in range(len(chromosome)):

        if random.random() < mutation_rate:

            if i == 1:
                continue

            elif i == 0 or i == 3:
                chromosome[i] = random.choice(constants)

            else:
                chromosome[i] = random.choice(operators)

    return chromosome


# Initialize population
population = [
    create_chromosome() for _ in range(population_size)
]

# Track the best solution
best = max(population, key=fitness).copy()


# Evolution process
for generation in range(generations):

    new_population = [best.copy()]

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

    current_best = max(population, key=fitness)

    if fitness(current_best) > fitness(best):
        best = current_best.copy()

    print(
        "Generation", generation + 1,
        "Best =", best,
        "Fitness =", round(fitness(best), 6)
    )


# Display final result
a = best[0]
op1 = best[2]
b = best[3]
op2 = best[4]

print("\n==============================")
print("BEST SOLUTION")
print("==============================")

print("Best Genetic Sequence:", best)

print("Expression:")
print("(", a, op1, "x", op2, b, ")")

print("\nPredictions:")

for i in range(len(x_values)):
    predicted = express(best, x_values[i])

    print(
        "x =", x_values[i],
        "Predicted =", predicted,
        "Actual =", y_values[i]
    )

print("\nFitness:", round(fitness(best), 6))
