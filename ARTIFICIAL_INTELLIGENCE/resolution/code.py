
# Resolution in Propositional Logic

def resolution(kb, query):

    # Add negation of query to KB
    if query.startswith("~"):
        kb.append([query[1:]])
    else:
        kb.append(["~" + query])

    while True:
        new = []

        for i in range(len(kb)):
            for j in range(i + 1, len(kb)):

                c1 = kb[i]
                c2 = kb[j]

                for x in c1:
                    opposite = x[1:] if x.startswith("~") else "~" + x

                    if opposite in c2:
                        clause = list(set(c1 + c2) - {x, opposite})

                        if not clause:
                            return True

                        if clause not in kb and clause not in new:
                            new.append(clause)

        if not new:
            return False

        kb.extend(new)


# Take input from user
n = int(input("Enter number of clauses: "))

KB = []

print("Enter clauses (use ~ for NOT, OR clauses with space):")

for i in range(n):
    clause = input("Clause " + str(i+1) + ": ").split()
    KB.append(clause)

query = input("Enter query: ")

# Check result
if resolution(KB, query):
    print("Query is proved using Resolution")
else:
    print("Query is NOT proved using Resolution")
