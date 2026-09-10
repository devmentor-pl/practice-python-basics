def find_max_number(a, b, c):
    if a > b:
        if a > c:
            return a
        else:
            return c
    elif b > c:
        return b
    else:
        return c       

"""
Wykorzystałem "if" do znalezienia największej liczby, choć to raczej karkołomny, "excelowy" sposób rozwiązania
W tym konkretnym problemie nie ma znaczenia czy używam ">" czy ">="
"""

