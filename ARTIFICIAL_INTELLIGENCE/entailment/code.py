
from itertools import product

# Knowledge Base
# P = It is raining
# Q = Roads are wet
# R = It is cloudy

# Rules:
# P -> Q
# R -> P
# R is true

kb = [
    lambda P, Q, R: (not P) or Q,  # P -> Q
    lambda P, Q, R: (not R) or P,  # R -> P
    lambda P, Q, R: R              # R is true
]

# Query: Roads are wet (Q)
query = lambda P, Q, R: Q

# Check entailment
entailed = True

for P, Q, R in product([True, False], repeat=3):

    # Check if all KB statements are true
    if all(rule(P, Q, R) for rule in kb):

        # Check whether query is true
        if not query(P, Q, R):
            entailed = False
            break

if entailed:
    print("KB entails the query")
else:
    print("KB does not entail the query")
