import pandas as pd

counter = 0
football_df = pd.DataFrame()
for chunk in pd.read_csv('events.csv',chunksize=50000):
    football_df = pd.concat([football_df, chunk])
    counter += 1
    if counter == 5 :
        break
print(football_df)

'''
# print(football_df)
print(football_df.shape)
print('--------------------------------')
print(football_df.columns)
print('--------------------------------')
print(football_df.dtypes)
print('--------------------------------------------------')
print(football_df.info())
print('--------------------------------------------------')
print(football_df.head(10))
print('--------------------------------------------------')
print(football_df.tail(10))
print('--------------------------------------------------')
print(pd.options.display.max_info_columns)
print('--------------------------------------------------')
print(football_df.describe())
print('--------------------------------------------------')
print(football_df.describe(include=['object']))
print('--------------------------------------------------')


print(pd.options.display.max_info_columns)
print('--------------------------------------------------')
print(pd.options.display.max_columns)


print(football_df.shape)
#print(football_df.nunique())
'''
