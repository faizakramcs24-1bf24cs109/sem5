
from itertools import permutations

def n_queens(n):

    # Generate all possible column arrangements
    for arrangement in permutations(range(n)):

        valid = True

        # Check diagonal conflicts
        for i in range(n):
            for j in range(i + 1, n):

                # Same diagonal condition
                if abs(arrangement[i] - arrangement[j]) == abs(i - j):
                    valid = False
                    break

            if not valid:
                break

        # If no conflicts, print the solution
        if valid:
            print("Solution:")
            for i in range(n):
                for j in range(n):
                    if arrangement[i] == j:
                        print("Q", end=" ")
                    else:
                        print(".", end=" ")
                print()
            print()


n = int(input("Enter N: "))
n_queens(n)

