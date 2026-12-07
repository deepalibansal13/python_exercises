import pandas as pd
import numpy as np

data = [1,2,3,4,5]
series = pd.Series(data)
print(series)

data_1 = {"a" : 1 , "b":2, "c":3}
series = pd.Series(data_1)
print(series)
index = ['a','b','c','d','e']
series = pd.Series(data , index = index)
print(series)

my_dict = {
    'Name' : ['john' , 'doe' , 'harry'],
    'age' : [20,45,39],
    'city' : ['miami','new york','saint louis']
}

df = pd.DataFrame(my_dict)
print(df)

arr = np.array(df)
print(arr)

df1 = pd.read_csv("data.csv")
print(df1.head(5))
print(df1.tail(5))

print(df1['Date'])
print(df1.loc[0]['Category'])
print(df1.at[5,'Date'])
df1['salary'] = df1['Value']
print(df1)
df1.drop('salary', axis=1, inplace=True)
print(df1)
df1['Value'] = df1['Value'] + 1
print(df1)
print(df1.describe())

df1['new_value'] = df1['Value'].fillna(df1['Value'].mean())
print(df1)
print(df1.isnull().sum())
print(df1.isnull().any())
df1 = df1.rename(columns={'Date' : 'Sales Date'})
df1['new_value'] = df1['Value'].fillna(df1['Value'].mean()).apply(lambda x:x*2)
df1['new_value'] = df1['new_value'].astype(int)
print(df1)
dfx = df1.groupby(['Product','Region'])['new_value'].agg(['sum','mean','count'])
print(dfx)
df_merge = pd.merge(df1,dfx, on ='Product', how="inner")
print(df_merge)
