import random

def check_guess(input_number, generated_number):
    diff1 = int(input_number) - int(generated_number)
    diff2 = int(generated_number) - int(input_number)

    if int(input_number) == int(generated_number):
        return "you guessed the number right!!"
    if ((int(input_number) > int(generated_number)) and (diff1 > 10)) or ((int(generated_number) > int(input_number)) and (diff2 > 10)):
        return "Too High!!"
    if ((int(input_number) > int(generated_number)) and (diff1 < 10)) or ((int(generated_number) > int(input_number)) and (diff2 < 10)):
        return "you are close"
    


print(" Welcome to Number Guessing game!! ")
level = input(" Choose a difficulty level : easy, hard ")
generated_number = random.randrange(1,101)

if level.upper() == "HARD":
    chances = 5
if level.upper() == "EASY":
    chances = 10

while chances > 0:
    print(f"You have {chances} chances ")
    input_number = input(" Guess a number between 1 to 100 ")
    #print(check_guess(input_number,generated_number))
    if check_guess(input_number,generated_number) == "you guessed the number right!!":
        chances = -1
    else:
        print(check_guess(input_number,generated_number))
        chances -= 1

print(f" The Number was : {generated_number}")