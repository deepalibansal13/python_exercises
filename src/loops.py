student_marks = [100,50,20,120,60,40]

print(f"Total class marks: {sum(student_marks)}")
print(f"Max class marks: {max(student_marks)}")

total_marks = 0
for marks in student_marks:
    total_marks += marks

print(total_marks)

max_marks = 0
for marks in student_marks:
    if max_marks < marks:
        max_marks=marks
    else:
        print (f"{max_marks} is greater than {marks}")

print(f" Max marks is : {max_marks}")

sum_of_range = 0
for num in range(1,101):
    sum_of_range+= num

print (f"Sum of 1 to 100 is : {sum_of_range}")