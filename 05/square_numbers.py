def square_numbers(numbers):
    result = map(lambda x:x**2, numbers)
    return result
lista=[1,2,3,4,5]
print(list(square_numbers(lista))) 