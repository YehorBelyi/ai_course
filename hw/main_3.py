import pandas as pd

def start():
    print("===TASK 3===")

    data = {
        'Product':
            ['Apple', "Cheesecake", 'Napoleon Cake', 'Cheese', 'Sausages',
             'Cucumbers', 'File Minion', 'Carbonara', 'Borsch', 'Banana'],
        'Category': ['Fruits', "Sweets", "Sweets", "Milk", 'Meat', "Vegetables", 'Meat', 'Main Dish', "Main Dish", "Fruits"],
        'Calories': [50, 500, 650, 150, 200, 80, 800, 900, 670, 30],
        'Protein': [4, 15, 20, 10, 30, 2, 40, 25, 30, 9]
    }
    dataframe = pd.DataFrame(data)
    print(dataframe)

    print('===Products which have more than 300 calories===\n', dataframe[dataframe['Calories'] > 300])

    print("===Mean protein by category===\n", dataframe.groupby('Category')['Protein'].mean())

    print("===Sorted by Calories===\n", dataframe.sort_values(by='Calories', ascending=False))
    print()

if __name__ == '__main__':
    start()
