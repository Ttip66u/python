import pandas as pd

df = pd.read_csv('anime-dataset-2023.csv')

df = df[df['Score'] != 'UNKNOWN']
df['Score'] = df['Score'].astype(float)

df['Genres'] = df['Genres'].str.split(', ')
df = df.explode('Genres')
df = df[df['Genres'] != 'UNKNOWN']

res = df.groupby('Genres')['Score'].mean()
print(res)
