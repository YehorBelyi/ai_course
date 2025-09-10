import matplotlib.pyplot as plt
import numpy as np

hours = np.arange(24)
usage = np.array([20, 19, 18, 30, 32, 25, 40, 20, 9, 9,
                  40, 45, 48, 48, 40, 70, 80, 100, 93, 42,
                  5, 53, 2, 10])

plt.plot(hours, usage, color="red", marker="o")

plt.fill_between(hours, usage, color="red", alpha=0.2)

plt.grid(True)
plt.xlabel("Година")
plt.ylabel("Навантаження")
plt.title("Навантаження сервера за добу")

plt.show()