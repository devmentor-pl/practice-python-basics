number = 10

if number > 15:
    print("Liczba jest większa niż 15")
elif number == 10:
    print("Liczba wynosi 10")
elif number < 10:
    print("liczba jest mniejsza niż 10")

for x in range(1, 20):
    if x % 3 == 0:
        print(f"{x} jest podzielna przez 3")


def find_max_number(a, b, c):
    biggest = 0
    if a > b and a > c:
        biggest = a
    elif b > c:
        biggest = b
    else:
        biggest = c

    return biggest


print(find_max_number(120, 40, 8))
print(find_max_number(120, 400, 8))
print(find_max_number(120, 40, 800))


def analyze_list(table):

    return (len(table), min(table), max(table))


print(analyze_list([4, 7, 1, 9, 3]))  # Oczekiwany wynik: (5, 1, 9)
print(analyze_list([-2, -8, 0, 5]))
