def square_numbers(numbers):
    result = map(lambda x:x**x, numbers)
    result_list = list(result)
    return result_list

print(square_numbers([1, 2, 3, 4])) 


"""
Tutaj funkcja w sumie była gotowa. 
Jedyne co musiałem zrobić to dodać linijkę 3: result_list = list(result), 
żeby funkcja zwracała listę zamiast obiekatu map
"""