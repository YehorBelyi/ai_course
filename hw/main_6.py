import pandas as pd


def start():
    print("===TASK 6===")

    clients = {
        "ID": [0, 1, 2, 3, 4],
        "Name": ['Yehor', 'Misha', 'Daniil', 'Artem', 'Dmytro'],
        "City": ['Mykolaiv', 'Odesa', "Kyiv", "Kherson", "Zhytomyr"]
    }

    orders = {
        "Client_ID": [0, 0, 0, 1, 2, 3, 3, 4],
        'Order': ['Lego', "AMD Ryzen 5 5600", "PS5", "Cheesecake", "Knife", 'Logitech G PRO X', 'Nvidia GeForce GTX 1060', 'Iphone 13'],
        "Price": [300, 2000, 7000, 600, 100, 5000, 2000, 20000]
    }

    first_df = pd.DataFrame(clients)
    second_df = pd.DataFrame(orders)
    print("===First DF===\n", first_df)
    print("===Second DF===\n", second_df)

    merged_df = pd.merge(first_df, second_df, left_on='ID', right_on='Client_ID', how='inner')
    total_order_price_by_clients = merged_df.groupby(['Client_ID'])['Price'].sum()
    print("===Total Order Price by Clients===\n", total_order_price_by_clients)

    print()


if __name__ == '__main__':
    start()
