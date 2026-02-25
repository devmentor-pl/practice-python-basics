import numpy as np

x = np.arange(1, 20)
mask = x % 3 == 0
result = x[mask]
print(*(f"Liczba {n} jest podzielna przez 3" for n in result), sep="\n")
