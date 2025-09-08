import pandas as pd

def start():
    print("===TASK 2===")
    dataframe = pd.read_csv('clients.csv', sep=';')
    print(dataframe)

    print('===First 10 records===\n', dataframe.head(10))

    print('===Amount of orders for each client===\n', dataframe['Client'].value_counts())

    print('Max order price -> ', dataframe['Price'].max())
    print('Min order price -> ', dataframe['Price'].min())
    print('Overall sum of prices -> ', dataframe['Price'].sum())
    print()

if __name__ == '__main__':
    start()
