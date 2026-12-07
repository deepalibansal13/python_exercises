import pandas as pd
from matplotlib import pyplot as pt
import numpy as np


df = pd.read_csv('data.csv')

df['new_sales'] = df['Sales'].fillna(df['Sales'].mean())

print(df)

#df1 = df.groupby(['Product','Region'])['new_sales'].sum().astype(int).reset_index()
df1 = df.groupby(['Product','Region'])['new_sales'].sum().astype(int).unstack(fill_value=0)

df1.plot(kind='line', color=['teal','blue','green','yellow','red'])
pt.title('Total Sales by Product and Region')
pt.xlabel('Product')
pt.ylabel('Total Sales')
pt.legend(title='Region')
pt.tight_layout()
pt.show()

df2=df.groupby(['Product'])['new_sales'].sum().astype(int)
df2.plot(kind='bar',color='teal')
pt.show()

df3 =  df.groupby('Date')['new_sales'].sum().astype(int).reset_index()
print(df3)
pt.plot(df3['Date'],df3['new_sales'],color='blue')
pt.show()
