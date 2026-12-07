
input_str="bbbb"
print(input_str)
current_offset=-1
for x in input_str:
    current_offset+=1
    y=input_str[0:current_offset]
    #print(x)
    print(y)
    if x in y:
        print(f"value of substr is :{y}")
        break