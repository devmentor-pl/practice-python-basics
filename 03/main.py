def find_max_number(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else: 
        return c


print(find_max_number(50, 20, 25))
print (find_max_number(10, 30, 20))
print(find_max_number(5, 5, 10))