def square_numbers(numbers):
    result = map(lambda x:x**2, numbers)
    return list(result)

print(square_numbers([1, 2, 3, 4]))
print(square_numbers([-3, 0, 5]))

