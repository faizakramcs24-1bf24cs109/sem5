import random

# Room size
SIZE = 5

# Dirty cells in the room
DIRTY = {(0, 1), (1, 3), (2, 2), (3, 4)}

# Genetic Algorithm settings
POPULATION = 50
GENERATIONS = 100
PATH_LENGTH = 20
MUTATION_RATE = 0.1

MOVES = {
    0: (0, 1),   # Right
    1: (0, -1),  # Left
    2: (1, 0),   # Down
    3: (-1, 0)   # Up
}

def fitness(path):
    x, y = 0, 0
    cleaned = set()
    steps = 0

    for move in path:
        dx, dy = MOVES[move]
        nx, ny = x + dx, y + dy

        # Stay inside the room
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            x, y = nx, ny
            steps += 1

        if (x, y) in DIRTY:
            cleaned.add((x, y))

    # Reward cleaning, penalize movement
    return len(cleaned) * 10 - steps * 0.1

def create_path():
    return [random.randint(0, 3)
            for _ in range(PATH_LENGTH)]

def crossover(parent1, parent2):
    point = random.randint(1, PATH_LENGTH - 1)
    return parent1[:point] + parent2[point:]

def mutate(path):
    path = path[:]
    for i in range(PATH_LENGTH):
        if random.random() < MUTATION_RATE:
            path[i] = random.randint(0, 3)
    return path

# Initial population
population = [create_path() for _ in range(POPULATION)]

# Evolution
for generation in range(GENERATIONS):
    population.sort(key=fitness, reverse=True)

    # Keep the best solutions
    new_population = population[:5]

    while len(new_population) < POPULATION:
        parent1, parent2 = random.choices(
            population[:20], k=2
        )
        child = crossover(parent1, parent2)
        child = mutate(child)
        new_population.append(child)

    population = new_population

# Best path found
best_path = max(population, key=fitness)

print("Best fitness:", fitness(best_path))
print("Best movement sequence:")

names = ["Right", "Left", "Down", "Up"]
print([names[m] for m in best_path])

# Simulate the robot
x, y = 0, 0
cleaned = set()

for move in best_path:
    dx, dy = MOVES[move]
    nx, ny = x + dx, y + dy

    if 0 <= nx < SIZE and 0 <= ny < SIZE:
        x, y = nx, ny

    if (x, y) in DIRTY:
        cleaned.add((x, y))

print("Dirty cells:", len(DIRTY))
print("Cells cleaned:", len(cleaned))
print("Coverage:", round(100 * len(cleaned) / len(DIRTY), 1), "%")
