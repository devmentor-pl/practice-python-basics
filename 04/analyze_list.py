def analyze_list(numbers):    
    return (len(numbers), min(numbers), max(numbers))

print(analyze_list([4, 7, 1, 9, 3]))
print(analyze_list([-2, -8, 0, 5]))
print(analyze_list([100, -1000]))
