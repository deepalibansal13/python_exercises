import pandas as pd
from io import StringIO
import pickle

Data = '{"employee_name": "James", "email": "james@gmail.com", "job_profile": [{"title1":"Team Lead", "title2":"Sr. Developer"}]}'
df = pd.read_json(StringIO(Data))
print(df)

print(df.to_json(orient='records'))

df1 = pd.read_csv("https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data", header=None)
print(df1)
df1.to_csv("wine.csv")

df1.to_pickle('pickle_file')

print(pd.read_pickle('pickle_file'))

url="https://www.fdic.gov/resources/resolutions/bank-failures/failed-bank-list/"
print(pd.read_html(url))


