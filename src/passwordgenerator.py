import random

letter_count = int(input(" How many letters you want in your password ? "))
number_count = int(input(" How many numbers you want? "))
special_count = int(input(" How many symbols you want? "))

special_char = ["*" ,":",";","%","$","#","@","!","(",")","{","}"]
letters_list = ["a","b","c","d","e","f","g","h","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

final_list=[]
check_count = 0

for x in letters_list:
    final_list.append(random.choice(letters_list))
    check_count += 1
    if check_count == letter_count:
        break

check_count = 0

for x in special_char:
    final_list.append(random.choice(special_char))
    check_count += 1
    if check_count == special_count:
            break
    
check_count = 0

for x in range(0,10):
    final_list.append(random.choice(range(0,10)))
    check_count += 1
    if check_count == special_count:
                break

password = ""
random.shuffle(final_list)

for e in final_list:
      password += str(e)

print(f" Password is : {password}")



