import matplotlib.pyplot as plt
import numpy as np

days = np.array(['Нд', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб'])
temperature = np.array([20, 18, 17, 23, 20, 15, 16])
humidity = np.array([5, 6, 11, 8, 7, 9, 4])

plt.plot(days, temperature, marker="o", color="red", label="Температура")
plt.plot(days, humidity, color="black", marker="x", label="Вологість")

plt.xlabel("Дні тижня")
plt.ylabel("Температура")
plt.title("Температура та вологість протягом тижня")
plt.xticks(rotation=20)
plt.legend()
plt.show()