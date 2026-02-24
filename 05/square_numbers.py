def square_numbers(numbers):
    x = lambda lista: [x**2 for x in lista]
    result = x(numbers)
    return result


print(square_numbers([1, 2, 3, 4]))
