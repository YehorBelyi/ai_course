import pandas as pd

def start():
    print("===TASK 1===")
    data = {
        'Name': ['Alice in Wonderland', '1984', 'It', 'Romeo and Juliet', 'Harry Poter', 'The Witcher'],
        'Author': ['Author 1','Author 2','Author 3','Author 4','Author 5','Author 6'],
        'Year released': [2020, 2019, 2016, 2001, 2007, 1997],
        'Price': [200, 300, 400, 150, 250, 350]
    }

    dataframe = pd.DataFrame(data)
    print(dataframe)

    price_mean = dataframe.get('Price').mean()
    print(f"Price mean: {price_mean}")

    print('==Dataframe, filtered by year column==\n', dataframe[dataframe['Year released'] > 2015])

    print('==Dataframe, sorted by price==\n', dataframe.sort_values(by=['Price']))
    print()

if __name__ == '__main__':
    start()
