import matplotlib.pyplot as plt
import numpy as np

time = np.arange(1, 11)

conversion = np.array([1, 4, 3, 2, 5, 3, 2, 1, 4, 5])
retention = np.array([20, 30, 11, 44, 54, 63, 90, 22, 65, 34])
mean_ticket = np.array([111, 432, 932, 123, 563, 234, 444, 124, 345, 222])
orders = np.array([50, 30, 34, 32, 77, 39, 45, 44, 63, 12])

fig, axs = plt.subplots(2, 2)

axs[0, 0].plot(time, conversion, color="red")
axs[0, 0].set_title("Конверсія")

axs[0, 1].plot(time, retention, color="yellow")
axs[0, 1].set_title("Утримання")

axs[1, 0].plot(time, mean_ticket, color="green")
axs[1, 0].set_title("Середній чек")

axs[1, 1].plot(time, orders, color='blue')
axs[1, 1].set_title("Кількість замовлень")
fig.suptitle("Метрики продуктів")

plt.tight_layout(rect=[0, 0, 1, 1])
plt.show()