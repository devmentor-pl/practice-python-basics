def find_max_number(a, b, c):
    return a if a >= b and a >= c else (b if b >= c else c)
