def analyze_list(numbers):
    # Uzupełnij kod, aby zwrócić długość listy, najmniejszą i największą liczbę
    return len(numbers), min(numbers), max(numbers)

def show_result(length, minimum, maximum):
    print(f"Długość listy: {length}")
    print(f"Najmniejsza liczba: {minimum}")
    print(f"Największa liczba: {maximum}")
    

numbers = [3, 1, 4, 1, 5, 9]
print(analyze_list(numbers))

length, minimum, maximum = analyze_list(numbers)
show_result(length, minimum, maximum)


print(analyze_list([4, 7, 1, 9, 3]))
print(analyze_list([-2, -8, 0, 5]))