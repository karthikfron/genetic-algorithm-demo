import numpy as np

# Our goal: evolve a number that gets as close as possible to 42
TARGET = 42

def fitness(x):
    return 1 / (1 + abs(TARGET - x))

population_size = 10
generations = 15

# Step 1 — create population randomly
population = np.random.randint(0, 100, size=population_size)

for gen in range(generations):
    # Step 2 — calculate fitness for each individual
    scores = np.array([fitness(x) for x in population])

    # Step 3 — select best half of population
    sorted_idx = np.argsort(scores)[::-1]
    population = population[sorted_idx[: population_size // 2]]

    # Step 4 — crossover: make children from parents
    new_pop = []
    while len(new_pop) < population_size:
        parents = np.random.choice(population, size=2)
        child = (parents[0] + parents[1]) // 2  # simple average
        new_pop.append(child)

    # Step 5 — mutation
    new_pop = np.array(new_pop)
    mutation_mask = np.random.rand(population_size) < 0.1  # 10% mutate
    new_pop[mutation_mask] += np.random.randint(-5, 6)

    population = new_pop

    # Step 6 — log progress
    best = population[np.argmax([fitness(x) for x in population])]
    print(f"Gen {gen+1}: Best = {best}")

print("\n🎉 Final Best:", best)
