def find_max_number(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

# sprawdzenie poprawności funkcji

resault = find_max_number(53,32,43)
print(f"Najwieksza liczba to {resault}")
