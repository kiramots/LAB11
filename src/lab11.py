import pandas as pd

df = pd.read_csv('data/sales_data.csv', parse_dates=['date'])

print("Перші 5 рядків:")
print(df.head())
print("\nЗагальна інформація:")
df.info()
print("\nСтатистичні характеристики:")
print(df.describe())

weekend_df = df[df['date'].dt.dayofweek >= 5]
print("\nРядки, де дата припадає на вихідні:")
print(weekend_df)

sorted_df = df.sort_values(by=['product_id', 'quantity'], ascending=[True, False])
print("\nВідсортовані дані:")
print(sorted_df)

daily_quantity = df.groupby('date')['quantity'].sum().reset_index()
print("\nЗагальна кількість проданих товарів за кожен день:")
print(daily_quantity)

df['revenue'] = df['quantity'] * df['price']
print("\nДані зі стовпцем revenue:")
print(df)

print("\nКількість дублікатів до видалення:", df.duplicated().sum())
df = df.drop_duplicates(keep='first')
print("Кількість рядків після видалення дублікатів:", len(df))

most_common_store = df['store_id'].mode()[0]
df['store_id'] = df['store_id'].fillna(most_common_store)
print("\nНайчастіший store_id:", most_common_store)
print("Пропусків у store_id:", df['store_id'].isna().sum())

pivot_table = df.pivot_table(values='price', index='product_id', columns='store_id', aggfunc='max')
print("\nЗведена таблиця:")
print(pivot_table)