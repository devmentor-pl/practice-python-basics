def analyze_list(numbers):
    dlugosc_listy = len(numbers)
    najmnijesza_liczba = min(numbers)
    najwieksza_liczba = max(numbers)

    return dlugosc_listy, najmnijesza_liczba, najwieksza_liczba

# sprawdzenie funckji

lista = [1241,23124,223,122,111,23,4,6664,243,234,555,2,5656,3]
print(analyze_list(lista))
