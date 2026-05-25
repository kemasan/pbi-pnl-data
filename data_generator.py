import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import configparser
import os

config = configparser.ConfigParser()
config.read('config.ini')

# Собираем строку подключения
db_config = config['DATABASE']
db_url = f"postgresql://{db_config['USER']}:{db_config['PASSWORD']}@{db_config['HOST']}/{db_config['DATABASE']}"

engine = create_engine(db_url)


def generate_data():
    # 1. Заполняем справочник (if_exists='replace', чтобы не дублировать при перезапуске)
    pnl_structure = [
        (1, 'Revenue', 'Core Revenue', 'Online Sales', 1),
        (2, 'Revenue', 'Core Revenue', 'Retail Sales', 2),
        (3, 'Expense', 'COGS', 'Cost of Goods', 3),
        (4, 'Expense', 'OPEX', 'Payroll', 4),
        (5, 'Expense', 'OPEX', 'Marketing', 5)
    ]
    df_struct = pd.DataFrame(pnl_structure, columns=['article_id', 'l1_class', 'l2_group', 'l3_article', 'report_order'])
    df_struct.to_sql('dim_pnl_structure', engine, if_exists='replace', index=False)
    
    years = [2024, 2025, 2026]
    budget_data = []
    actual_data = []

    # 2. Генерируем данные за 3 года
    for year in years:
        # План (на весь год)
        dates = pd.date_range(start=f'{year}-01-01', end=f'{year}-12-01', freq='MS')
        for d in dates:
            for art in [1, 2, 3, 4, 5]:
                val = np.random.randint(10000, 50000) if art <= 2 else np.random.randint(5000, 20000)
                budget_data.append([d, art, val])
        
        # Факт (для 2026 — до мая, для остальных — весь год)
        end_date = f'{year}-05-21' if year == 2026 else f'{year}-12-31'
        for d in pd.date_range(start=f'{year}-01-01', end=end_date, freq='D'):
            for art in [1, 2, 3, 4, 5]:
                base = 1000 if art <= 2 else 500
                val = base * np.random.uniform(0.8, 1.2)
                actual_data.append([d, art, val, 'Generated transaction'])

    # 3. Загрузка в БД
    df_budget = pd.DataFrame(budget_data, columns=['date', 'article_id', 'budget_value'])
    df_budget.to_sql('fact_budget', engine, if_exists='replace', index=False)
    
    df_actual = pd.DataFrame(actual_data, columns=['date', 'article_id', 'actual_value', 'description'])
    df_actual.to_sql('fact_actual', engine, if_exists='replace', index=False)
    
    print("Данные за 2024-2026 успешно залиты в PostgreSQL!")

if __name__ == "__main__":
    generate_data()