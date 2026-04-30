import pandas as pd
data = {
    'Id': [1, 2, 3, 4],
    'Name': ['Pankaj', 'Meghna', 'David', 'Lisa'],
    'Role': ['CEO', None, None, None],
    'Salary': [100, 200, None, None]
}
df = pd.DataFrame(data)
print(df.head(2))
print(df.tail(2))
print(df.isnull().sum().sum())
df.info()
df_rows = df.dropna()
print(df_rows)
df_cols = df.dropna(axis=1)
print(df_cols)
df['Salary'] = df['Salary'].fillna(300)
print(df)
df['Role'] = df['Role'].fillna('CEO')
print(df)
