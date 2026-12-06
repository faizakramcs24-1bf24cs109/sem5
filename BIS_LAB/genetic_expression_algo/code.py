import numpy as np
import pandas as pd
import random
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

random.seed(42)
np.random.seed(42)

# 1. Generate dataset
n = 500

study = np.random.randint(1, 10, n)
attendance = np.random.randint(40, 101, n)
assignment = np.random.randint(30, 101, n)
previous = np.random.randint(20, 101, n)

marks = (
    0.15 * study * 5 +
    0.20 * attendance +
    0.25 * assignment +
    0.40 * previous +
    np.random.normal(0, 3, n)
)

marks = np.clip(marks, 0, 100)

X = np.column_stack((study, attendance, assignment, previous))
y = marks

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Normalize inputs
mean = X_train.mean(axis=0)
std = X_train.std(axis=0)

X_train = (X_train - mean) / std
X_test = (X_test - mean) / std

# Normalize target too
y_mean = y_train.mean()
y_std = y_train.std()

y_train_scaled = (y_train - y_mean) / y_std

# 4. Prediction function
def predict(ch, X):
    return (
        ch[0] * X[:, 0] +
        ch[1] * X[:, 1] +
        ch[2] * X[:, 2] +
        ch[3] * X[:, 3] +
        ch[4] * X[:, 0] * X[:, 1] +
        ch[5] * X[:, 2] * X[:, 3] +
        ch[6]
    )

# 5. Create chromosome
def create_chromosome():
    return np.random.uniform(-2, 2, 7)

# 6. Fitness function
def fitness(ch):
    pred = predict(ch, X_train)
    return np.mean((y_train_scaled - pred) ** 2)

# 7. Initialize population
population = [create_chromosome() for _ in range(150)]

history = []

# 8. Genetic algorithm
for generation in range(200):

    population.sort(key=fitness)

    best = population[0]
    history.append(fitness(best))

    # Elitism
    new_population = population[:15]

    while len(new_population) < 150:

        p1 = random.choice(population[:40])
        p2 = random.choice(population[:40])

        # Crossover
        child = p1.copy()

        mask = np.random.rand(7) < 0.5
        child[mask] = p2[mask]

        # Mutation
        if random.random() < 0.5:
            child += np.random.normal(0, 0.3, 7)

        new_population.append(child)

    population = new_population

# 9. Best chromosome
best = min(population, key=fitness)

# 10. Predictions
pred_scaled = predict(best, X_test)

# Convert predictions back to original marks scale
y_pred = pred_scaled * y_std + y_mean

y_pred = np.clip(y_pred, 0, 100)

# 11. Evaluation
print("\nMODEL PERFORMANCE")

print("MAE:", round(mean_absolute_error(y_test, y_pred), 2))
print("MSE:", round(mean_squared_error(y_test, y_pred), 2))
print("RMSE:", round(np.sqrt(mean_squared_error(y_test, y_pred)), 2))
print("R2 Score:", round(r2_score(y_test, y_pred), 4))

# 12. Results
results = pd.DataFrame({
    "Actual Marks": y_test,
    "Predicted Marks": np.round(y_pred, 2)
})

print("\nPrediction Results:")
print(results.head(15))

results.to_csv("student_results.csv", index=False)

# 13. Actual vs Predicted graph
plt.figure(figsize=(7, 5))
plt.scatter(y_test, y_pred, color="blue")
plt.plot([0, 100], [0, 100], "r--")
plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")
plt.title("Student Performance Prediction")
plt.grid()
plt.show()

# 14. Fitness graph
plt.figure(figsize=(7, 5))
plt.plot(history, color="green")
plt.xlabel("Generation")
plt.ylabel("Fitness")
