def find_max_number(a, b, c):

    if a > b:
        biggest_number = a
    else:
        biggest_number = b
        
    if biggest_number < c:
        biggest_number = c
        
    return biggest_number

print(find_max_number(15,14,13))
print(find_max_number(15,13,14))
print(find_max_number(15,16,13))
print(find_max_number(13,16,15))
print(find_max_number(15,16,17))
print(find_max_number(16,15,17))