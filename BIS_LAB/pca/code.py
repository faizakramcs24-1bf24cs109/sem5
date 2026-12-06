

import numpy as np

# Create 5 x 5 population
grid = np.zeros((5, 5), dtype=int)

# Initially infect the center person
grid[2, 2] = 1

days = 5

print("Initial Population:")
print(grid)

for day in range(days):

    new_grid = grid.copy()

    for i in range(5):
        for j in range(5):

            if grid[i, j] == 0:

                # Von Neumann neighbors
                neighbors = [
                    (i-1, j),  # Top
                    (i+1, j),  # Bottom
                    (i, j-1),  # Left
                    (i, j+1)   # Right
                ]

                for x, y in neighbors:

                    if 0 <= x < 5 and 0 <= y < 5:

                        if grid[x, y] == 1:
                            new_grid[i, j] = 1
                            break

    # Update all cells simultaneously
    grid = new_grid

    print("\nDay", day + 1)
    print(grid)

    print("Total infected:", np.sum(grid))

plt.title("Genetic Algorithm Optimization")
plt.grid()
plt.show()

----------])
