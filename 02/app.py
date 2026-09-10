def divisible_by_3(number):
    if number % 3 == 0:
        return True

for i in range(1,21):
    if divisible_by_3(i) == True:
        print(f"Liczba {i} jest podzielna przez 3")

"""
- nie dawałem "elif" oraz "else" bo nas w ogóle nie interesują przypadki inne niż podzielne przez 3
- mogłem to wszystko zapisać wewnątrz pętli for, ale chyba lepiej jest wyciągąć elementy kodu na zewnątrz, gdyż jest bardziej zrozumiały, mniej gęsty
- jakbym miał regułę zapisać wewnątrz pętli for, to wykorzystałbym funkcję lambda
"""

