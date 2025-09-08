import pandas as pd

def start():
    print("===TASK 4===")
    data = {
        'Name': ['Yehor', 'Daniil', 'Misha', 'Dmytro', 'Max', 'Yehor', 'Taras', 'Dmytro'],
        'Project': ["TG Bot", "3d GoDot Game", 'React.js project', 'Django Project',
                    'TG Bot', "FastAPI project", '3d GoDot Game', 'Java Spring Website'],
        'Hours': [4, 30, 15, 10, 6, 9, 23, 12]
    }

    dataframe = pd.DataFrame(data)
    print(dataframe)

    grouped_employees_by_hours = dataframe.groupby('Name')['Hours'].sum()
    print("===Total hours by employee===\n", grouped_employees_by_hours)

    print("===Total hours by project===\n", dataframe.groupby('Project')['Hours'].sum())

    top_employee_by_hours = grouped_employees_by_hours.sort_values(ascending=False).head(1)
    print("===Top employee by spent hours on projects===\n", top_employee_by_hours)

if __name__ == '__main__':
    start()
