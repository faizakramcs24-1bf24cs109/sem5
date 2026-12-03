import numpy as np
import matplotlib.pyplot as plt

# Arm segment lengths
L1 = 5
L2 = 5

# Target position
target = np.array([6, 5])

# Calculate robotic arm position
def position(angles):
    t1, t2 = np.radians(angles)

    x1 = L1 * np.cos(t1)
    y1 = L1 * np.sin(t1)

    x2 = x1 + L2 * np.cos(t1 + t2)
    y2 = y1 + L2 * np.sin(t1 + t2)

    return [0, x1, x2], [0, y1, y2]

# Fitness function
def fitness(angles):
    x, y = position(angles)
    return np.linalg.norm([x[2] - target[0],
                           y[2] - target[1]])

# GWO parameters
n = 20
iterations = 100

# Initialize wolves (joint angles)
wolves = np.column_stack((
    np.random.uniform(0, 180, n),
    np.random.uniform(-180, 180, n)
))

# Store initial arm position
initial = [45, 45]

# Grey Wolf Optimization
for t in range(iterations):

    scores = np.array([fitness(w) for w in wolves])
    idx = np.argsort(scores)

    alpha = wolves[idx[0]].copy()
    beta = wolves[idx[1]].copy()
    delta = wolves[idx[2]].copy()

    a = 2 - 2 * t / iterations

    new_wolves = wolves.copy()

    for i in range(n):
        new = []

        for leader in [alpha, beta, delta]:

            A = 2 * a * np.random.rand(2) - a
            C = 2 * np.random.rand(2)

            D = abs(C * leader - wolves[i])
            new.append(leader - A * D)

        new_wolves[i] = np.mean(new, axis=0)

    wolves = np.column_stack((
        np.clip(new_wolves[:, 0], 0, 180),
        np.clip(new_wolves[:, 1], -180, 180)
    ))

# Find best solution
best = wolves[np.argmin([fitness(w) for w in wolves])]

# Display results
print("Best Joint Angles:", best)
print("Target Position:", target)
print("Robot End Position:", position(best))
print("Distance Error:", fitness(best))

# Plot robotic arm
plt.figure(figsize=(7, 7))

# Initial position
x, y = position(initial)
plt.plot(x, y, 'o--', linewidth=2,
         label="Initial Position")

# Optimized position
x, y = position(best)
plt.plot(x, y, 'o-', linewidth=2,
         label="Optimized Position")

# Target point
plt.scatter(target[0], target[1],
            color='red', marker='*',
            s=200, label="Target")

plt.xlim(-11, 11)
plt.ylim(-11, 11)

plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.title("GWO Robotic Arm Movement Optimization")

plt.grid()
plt.legend()
plt.axis('equal')
plt.show()
