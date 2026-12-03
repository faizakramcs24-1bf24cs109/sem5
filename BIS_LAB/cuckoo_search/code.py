import numpy as np
import matplotlib.pyplot as plt

traffic = [80, 60, 100, 70]

total_time = 120
min_green = 10

def fitness(green):
    return sum(
        traffic[i] / green[i]
        for i in range(4)
    )

# Generate valid nests
n = 20
nests = []

for _ in range(n):
    values = np.random.dirichlet([1, 1, 1, 1])
    green = min_green + values * (
        total_time - 4 * min_green
    )
    nests.append(green)

nests = np.array(nests)

# Cuckoo Search
for iteration in range(100):

    for i in range(n):

        new_nest = nests[i] + np.random.normal(
            0, 5, 4
        )

        new_nest = np.maximum(new_nest, min_green)

        # Keep total green time fixed
        remaining = total_time - 4 * min_green

        proportions = new_nest - min_green
        proportions /= proportions.sum()

        new_nest = min_green + proportions * remaining

        if fitness(new_nest) < fitness(nests[i]):
            nests[i] = new_nest

best = min(nests, key=fitness)

directions = ["North", "South", "East", "West"]

print("\nOptimal Green Signal Timings")

for i in range(4):
    print(directions[i], ":", round(best[i], 2), "seconds")

print("\nTotal Green Time:", round(sum(best), 2))
print("Minimum Traffic Cost:", round(fitness(best), 2))

plt.bar(directions, best, color="green")
plt.xlabel("Directions")
plt.ylabel("Green Signal Time (Seconds)")
plt.title("Optimized Traffic Signal Timing")
plt.show()
