def calculator(a,b,operation):
    if operation == '+':
        return a + b
    if operation == '*':
        return a * b
    if operation == '/':
        return a / b
    if operation == '-':
        return a - b
 

print(" Welcome to the calculator App !!")

tracker = 0

first_num = int(input("What's the first number? "))

while tracker == 0:    
    operation = input("Pick an operation + , - ,* . / ")
    second_num = int(input("What's the second number? "))
    output_value = calculator(first_num,second_num,operation)  

    print(f"{first_num} {operation} {second_num} = {output_value}")
    user_inp = input(f" Input y if you want to continue with {output_value} or type n to start new calculation")
    if user_inp.upper() == 'Y':
       first_num = output_value
    if user_inp.upper() == 'N':
       tracker = 1