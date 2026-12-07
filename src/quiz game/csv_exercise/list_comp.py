import random
import pandas

new_list = [x*2 for x in range(1,5) if x %2 ==0 ]

print(new_list)

name = "Angela"
new_list = [l for l in name]
print(new_list)

students = ["Ana" , "Henna" , "Bailey"]
new_dict = {x:random.randint(20,70) for x in students}
print(new_dict)
 
df = pandas.DataFrame(list(new_dict.items()), columns=["Student","Score"])
print(df)
for (index,row) in df.iterrows():
    print(row)
    print(index)
    print(row.Student)



