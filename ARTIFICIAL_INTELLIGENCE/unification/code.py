
# Unification in First Order Logic

def is_variable(x):
    return x[0].islower()

def unify(x, y, subs):
    if x == y:
        return subs

    if is_variable(x):
        subs[x] = y
        return subs

    if is_variable(y):
        subs[y] = x
        return subs

    if len(x) != len(y):
        return None

    for a, b in zip(x, y):
        if a != b:
            if is_variable(a):
                subs[a] = b
            elif is_variable(b):
                subs[b] = a
            else:
                return None

    return subs


# User input
x = input("Enter first expression: ")
y = input("Enter second expression: ")

result = unify(x, y, {})

if result is None:
    print("Unification is not possible")
elif result:
    print("Unification is possible")
    print("Substitution:", result)
else:
    print("Expressions are already identical")
