import matplotlib.pyplot as plt
import numpy as np

students = [
    [12, 9, 8, 7],
    [5, 6, 3, 1],
    [6, 6, 7, 8]
]

plt.boxplot(students)
plt.xticks([1, 2, 3], ["Група 1", "Група 2", "Група 3"])
plt.ylabel("Оцінки")
plt.title("Розкид оцінок між групами")
plt.show()