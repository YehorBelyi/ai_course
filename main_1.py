import matplotlib.pyplot as plt
import numpy as np

months = ["Січ", "Лют", "Бер", "Кві", "Тра", "Чер", "Лип", "Сер", "Вер", "Жов", "Лис", "Гру"]
plan = np.random.randint(10, 110, 12)
fact = np.random.randint(10, 110, 12)

plt.plot(months, plan, label="План", color="red")
plt.plot(months, fact, label="Факт", color='black')
plt.xlabel("Місяці")
plt.ylabel("Продажі, тис. грн")
plt.title("План vs Факт продажів за місяцями")
plt.legend()
plt.show()