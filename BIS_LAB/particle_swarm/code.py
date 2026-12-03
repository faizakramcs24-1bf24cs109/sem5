import numpy as np
import matplotlib.pyplot as plt

# Parameters
subjects = 3
hours_total = 10
particles = 20
epochs = 50

marks = np.array([30, 25, 32])

# Initialize particles
pos = np.random.dirichlet(np.ones(subjects), particles) * hours_total
vel = np.zeros((particles, subjects))

pbest = pos.copy()
pbest_score = np.array([np.sum(marks + 5*x) for x in pos])
gbest = pbest[np.argmax(pbest_score)].copy()

# PSO parameters
w, c1, c2 = 0.7, 1.5, 1.5

# Store best score for each epoch
best_history = []

# Run PSO
for epoch in range(epochs):
    for i in range(particles):
        r1, r2 = np.random.rand(), np.random.rand()

        vel[i] = (w * vel[i]
                  + c1 * r1 * (pbest[i] - pos[i])
                  + c2 * r2 * (gbest - pos[i]))

        pos[i] += vel[i]
        pos[i] = np.maximum(pos[i], 0)

        if pos[i].sum() == 0:
            pos[i] = np.ones(subjects) * hours_total / subjects
        else:
            pos[i] = pos[i] / pos[i].sum() * hours_total

        score = np.sum(marks + 5 * pos[i])

        if score > pbest_score[i]:
            pbest[i] = pos[i].copy()
            pbest_score[i] = score

    gbest = pbest[np.argmax(pbest_score)].copy()

    # Save best marks for plotting
    best_history.append(np.sum(marks + 5 * gbest))

# Results
final_marks = marks + 5 * gbest

for i in range(subjects):
    print(f"Subject {i+1}: {gbest[i]:.2f} hours, "
          f"Final marks: {final_marks[i]:.2f}")

print("Total hours:", round(gbest.sum(), 2))
print("Total marks:", round(final_marks.sum(), 2))

# Graph 2: Study hour allocation
plt.figure(figsize=(7, 4))
plt.bar(["Subject 1", "Subject 2", "Subject 3"], gbest)
plt.ylabel("Study Hours")
plt.title("Optimal Study Hour Allocation")
plt.show()
