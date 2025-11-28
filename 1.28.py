# === ЛОГИЧЕСКИЕ ОПЕРАЦИИ ===

def logical_and(a, b):
    return a and b

def logical_or(a, b):
    return a or b

def logical_not(a):
    return not a

def logical_implies(a, b):
    # Импликация: A → B = (not A) or B
    return (not a) or b

def logical_equiv(a, b):
    return a == b


if __name__ == "__main__":
    print("Тестирование логических операций:")

    values = [True, False]

    for a in values:
        for b in values:
            print(f"\nA = {a}, B = {b}")
            print("A AND B =", logical_and(a, b))
            print("A OR B =", logical_or(a, b))
            print("A → B =", logical_implies(a, b))
            print("A ≡ B =", logical_equiv(a, b))

    print("\nNOT True =", logical_not(True))
    print("NOT False =", logical_not(False))
