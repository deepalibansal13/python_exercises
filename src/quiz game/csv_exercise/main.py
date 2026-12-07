import csv
from pathlib import Path
import pandas

parent_path = Path(__file__).parent

data = pandas.read_csv(parent_path/"2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20261020.csv")
fur_colors = data['Primary Fur Color']


dedup_fur = fur_colors.drop_duplicates()
final_dict = {}

for x in dedup_fur:
    print(x)
    final_dict[x]=len(data[data['Primary Fur Color'] == x])
    
print(final_dict)


print(data['Primary Fur Color'].value_counts().to_csv("fur_colors.csv"))






 