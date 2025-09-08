import pandas as pd

def start():
    print("===TASK 5===")

    data = {
        'Movies':
            ['Drive', 'Fast & Furious', 'F1', "Ford Vs Ferrari", "Kingsman", "Fight Club", "Harry Potter", 'Lord Of Rings', 'Harry Potter', 'Shrek',
             'Dragon Slayer', 'Drive', 'Spider-man: No way home', 'Rocky', 'F1', 'Fight Club', 'It', "Lord Of Rings", "Avengers", 'Thor'],
        'City': ['Washington', 'Rome', 'Paris', 'Berlin', 'Berlin', 'Kyiv', 'Toronto', 'Kyiv', 'Tokyo', 'Dubai', 'Rome', 'Madrid',
                 'London', 'London', 'Kyiv', 'Mykolaiv', 'Odesa', 'Brazilia', 'Copenhagen', 'Frankfurt'],
        'Tickets': [5000, 5000, 6500, 1500, 2000, 8000, 8000, 9000, 6700, 3000,
                    11000, 9700, 15000, 13000, 11000, 2000, 4000, 5000, 17000, 20000],
    }
    dataframe = pd.DataFrame(data)
    print(dataframe)

    movies_grouped_by_names = dataframe.groupby('Movies')['Tickets'].sum()
    print('===Total tickets by movie===\n', movies_grouped_by_names)

    print('===Total tickets by city===\n', dataframe.groupby('City')['Tickets'].sum())

    most_successful_movie = movies_grouped_by_names.sort_values(ascending=False).head(1)
    print("===The most successful movie===\n", most_successful_movie)

    print()

if __name__ == '__main__':
    start()
