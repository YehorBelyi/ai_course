import matplotlib.pyplot as plt
import numpy as np

ages = np.random.randint(1, 91, 100)
average_age = np.mean(ages)

plt.hist(ages, bins=10, edgecolor='black')

plt.axvline(average_age, color="red", linestyle="dashed", linewidth=2, label=f"Середній вік: {average_age:.1f}")

plt.xlabel("Вік")
plt.ylabel("Кількість людей")
plt.legend()
plt.show()