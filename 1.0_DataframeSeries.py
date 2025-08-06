import pandas as pd

# Create Series
s = pd.Series([11, 22, 33], index=['aa', 'bb', 'cb'])

# Create DataFrame
df = pd.DataFrame({
    'Name': ['Srikanth', 'Pavan', 'Vinod', 'Vara'],
    'Age': [44, 27, 33, 45],
    'City': ['HYD', 'NAR', 'KAR', 'VIJ']
})

print(df.head())
print(df.loc[0])      # by label
print(df.iloc[1])     # by position
