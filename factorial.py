def fact(n):
    assert n >= 0,"factorial not defined for negative values."
    if n<2:
        return 1
    return n * fact(n-1)
print(fact(6))